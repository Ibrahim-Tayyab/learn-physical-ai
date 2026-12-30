"""PREP NOT GRADED - synthetic virtual sensor/robot simulation (Dec 30, 2026).

Pure-Python rehearsal of the Physical AI safety shape: readings you can trust,
actuator limits, board-local rules, a latched stop no agent can undo, a command
gate (expiry/revision/tenant/approval), a simulated robot line, gateway
store-and-forward, and signed-update rollback. NO hardware is claimed, touched
or simulated at pin level; every value is invented. Real graded work is Rust
rules crate + TypeScript worker in each step folder, done by Carlo.
"""
from dataclasses import dataclass, field
import hashlib, hmac

# ---------- readings you can trust (steps 01-02 shape) ----------
@dataclass
class Reading:
    sensor: str; value: float; unit: str; at_s: float
    def validate(self, lo, hi, now_s, max_age_s=180):
        if not (lo <= self.value <= hi): return f"refused: {self.sensor} out of range"
        if now_s - self.at_s > max_age_s: return f"refused: {self.sensor} stale"
        return None

# ---------- board-local rules + latched stop (steps 03-04 shape) ----------
@dataclass
class VirtualBoard:
    vent_deg: float = 0.0; buzzer_on: bool = False; stop_latched: bool = False
    bin_alerted: bool = False; humid_since_s: float | None = None
    VENT_MAX, VENT_RATE = 90.0, 30.0  # degrees, degrees per command
    def press_stop(self): self.stop_latched = True; self.buzzer_on = False
    def agent_clear_stop(self): return "refused: agent cannot undo latched stop"
    def onsite_reset(self, long_press: bool):
        if not long_press: return "refused: reset needs on-site long press"
        self.stop_latched = False; return "ok: stop cleared on site"
    def set_vent(self, target_deg, temp_c):
        if self.stop_latched: return "refused: stop latched"
        if target_deg < self.vent_deg and temp_c > 37: return "refused: never close vent above 37C"
        if not (0 <= target_deg <= self.VENT_MAX): return "refused: vent past limit"
        if abs(target_deg - self.vent_deg) > self.VENT_RATE: return "refused: vent rate limit"
        self.vent_deg = target_deg; return "ok"
    def tick(self, temp_c, humidity_pct, bin_pct, now_s):
        """Reflexes: run with no model, no network."""
        events = []
        if self.stop_latched: return ["stop latched: actuators held"]
        if temp_c > 35 and self.vent_deg < 60:
            events.append("rule: open vent above 35C -> " + self.set_vent(min(60, self.vent_deg+30), temp_c))
        if bin_pct < 20 and not self.bin_alerted:
            self.bin_alerted = True; events.append("alert: bin low (once per crossing)")
        if bin_pct >= 25: self.bin_alerted = False
        if humidity_pct > 70:
            if self.humid_since_s is None: self.humid_since_s = now_s
            elif now_s - self.humid_since_s >= 7200: events.append("stock at risk: >70% humidity for 2h")
        else: self.humid_since_s = None
        return events

# ---------- command gate (steps 07/11/12 shape) ----------
@dataclass
class Command:
    id: str; tenant: str; action: str; value: float
    expires_s: float; revision: int; approved_revision: int | None = None
@dataclass
class Gate:
    tenant: str; revision: int = 1; seen_ids: set = field(default_factory=set)
    def check(self, cmd: Command, now_s, board: VirtualBoard, temp_c):
        if cmd.tenant != self.tenant: return "refused: cross-tenant"
        if cmd.id in self.seen_ids: return "refused: replayed command id"
        if now_s > cmd.expires_s: return "refused: command expired"
        if cmd.revision != self.revision: return "refused: stale revision"
        if cmd.action == "vent" and cmd.value < board.vent_deg and cmd.approved_revision != cmd.revision:
            return "refused: vent close needs approval bound to revision"
        self.seen_ids.add(cmd.id)
        if cmd.action == "vent": return board.set_vent(cmd.value, temp_c)
        return "refused: unknown action"

# ---------- simulated robot line (step 14 shape) ----------
@dataclass
class ToteMover:
    battery_pct: float; restricted_zones: tuple = ("oven",)
    def job(self, zone, est_battery_cost):
        if zone in self.restricted_zones: return "refused: restricted zone"
        if est_battery_cost > self.battery_pct - 15: return "refused: battery cannot finish job + reserve"
        self.battery_pct -= est_battery_cost; return "ok"
@dataclass
class Line:
    busy: dict = field(default_factory=dict)
    def run_job(self, steps):
        """steps: [(device, callable)] one command at a time per device, chained."""
        log = []
        for device, fn in steps:
            if self.busy.get(device): return log + [f"refused: {device} busy"]
            self.busy[device] = True; log.append(f"{device}: {fn()}"); self.busy[device] = False
            if log[-1].endswith(("refused: restricted zone",)) or "refused" in log[-1]:
                return log + ["line stopped: device refused, ask human"]
        return log + ["job complete"]

# ---------- gateway store-and-forward (steps 22-24 shape) ----------
@dataclass
class GatewayBuffer:
    capacity: int = 5; queue: list = field(default_factory=list); dropped: int = 0
    def push(self, item):
        if len(self.queue) >= self.capacity:
            self.queue.pop(0); self.dropped += 1  # drop oldest, count it honestly
        self.queue.append(item)
    def flush(self, now_s):
        live = [c for c in self.queue if c.expires_s >= now_s]
        expired = len(self.queue) - len(live); self.queue = []
        return live, expired  # expired commands dropped on reconnect, never run

# ---------- signed update + rollback (steps 26-29 shape, toy HMAC) ----------
def sign(payload: bytes, key: bytes) -> str: return hmac.new(key, payload, hashlib.sha256).hexdigest()
@dataclass
class Firmware:
    version: str; key: bytes = b"prep-only-not-a-real-key"
    def update(self, new_version, payload: bytes, signature: str, healthy: bool):
        if not hmac.compare_digest(sign(payload, self.key), signature):
            return "refused: bad signature, keeping " + self.version
        if not healthy: return f"rollback: {new_version} unhealthy, back to {self.version}"
        self.version = new_version; return "ok: updated to " + new_version
