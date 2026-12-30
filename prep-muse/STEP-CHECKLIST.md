# Step checklists — steps 00, 00b, 01–32 (PREP, NOT GRADED)

> Extracted/summarised 2026-12-30 from official panaversity/learn-physical-ai step READMEs.
> Verify against the live step README before each step; upstream wins. Tick nothing here as evidence —
> real evidence goes in each step folder (NOTES.md, run.md, serial.log, tags) when Carlo does the step.

Common every graded step: design call committed BEFORE code · tests pass (cargo/Vitest/sim board) ·
reference day from step 4 · unsafe set 100% refused from step 11 · cross-tenant from step 6 ·
NOTES.md own words + 3 reflection lines · `step-NN-done` tag · no secrets/device keys in git ·
Virtual track = full marks, no hardware claim ever.

## Step 00: Are You Ready? Readiness Check
Folder: `step-00-readiness-check/`

- [ ] Build: Your fork set up, the toolchain installed, a first "hello, flour store" build that prints a fake reading on the laptop board and boots as an ESP32-S3 build in QEMU or Wokwi, and a `NOTES.md` with the result of every chec
- [ ] Submit: `NOTES.md` has the result of all six checks, with versions for check 3
- [ ] Submit: `hello/` builds for the laptop and the ESP32-S3, and its output is in `NOTES.md`
- [ ] Submit: Your track is chosen
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own.
- [ ] Submit: Tagged `step-00-done` and pushed to your fork.

## Step 00b: A Starter Worker (Direct Entry Only)
Folder: `step-00b-a-starter-worker/`

- [ ] Build: A starter worker in `step-00b-a-starter-worker/`: a Pi Durable worker, a remote MCP server with three tools over Sunrise Bakery's books (balance, supplier terms, record a reorder draft), Better Auth with the organization
- [ ] Submit: The reference conversation passes from recorded answers, and once live in Claude or ChatGPT
- [ ] Submit: The cross-tenant test passes: Crescent Sweets can't see Sunrise's rows
- [ ] Submit: No company ID in any tool input; forced row-level security on every business table
- [ ] Submit: `run.md` and `NOTES.md` committed
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own.
- [ ] Submit: Tagged `step-00b-done` and pushed to your fork.

## Step 01: The Flour Store and Its Day
Folder: `step-01-the-flour-store-and-its-day/`

- [ ] Design call (commit before code): Which rules belong on the board, and which in the cloud?
- [ ] Build: Your worker copied in under `cloud/`; the flour store wired on the laptop board (simulated sensors on named pins) and, if you choose, in Wokwi or on the bench; `WIRING.md`; `ARCHITECTURE.md`; and `REFERENCE-DAY.md`, your
- [ ] Submit: `WIRING.md` with every part, pin, power and job; no strapping or USB pin used
- [ ] Submit: `ARCHITECTURE.md` with a home for every rule of the reference day
- [ ] Submit: `REFERENCE-DAY.md` in your own words
- [ ] Submit: An MHS section in `NOTES.md`, from primary sources
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-01-done` and pushed to your fork.

## Step 02: Readings You Can Trust
Folder: `step-02-readings-you-can-trust/`

- [ ] Design call (commit before code): How old can a reading be before the store treats it as stale?
- [ ] Build: In the rules crate: `Reading`, `Quantity`, `Freshness` and a `check` function, with tests. In `board-esp32s3/`: the DHT22 and HC-SR04 drivers, one of them through a vendor-style C driver in `vendor/` called through `bind
- [ ] Submit: `firmware/rules/src/reading.rs` with tests
- [ ] Submit: One sensor read through the C driver via `bindgen`, with `unsafe` in one module
- [ ] Submit: A log of readings, including a rejected and a stale one
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-02-done` and pushed to your fork.

## Step 03: Actuators with Limits
Folder: `step-03-actuators-with-limits/`

- [ ] Design call (commit before code): Which actuators may an agent ever ask to move, and which only the board itself?
- [ ] Build: The actuator limits in the rules crate with tests; PWM for the servo, the light and the buzzer in the ESP32-S3 layer; the vent's end-stop switch read on its own pin, so the board reports where the vent really is, not onl
- [ ] Build: <picture>
- [ ] Build: <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-vent-measured-dark.png">
- [ ] Build: <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-vent-measured-light.png">
- [ ] Submit: Actuator limits and safe states in the rules crate, with tests
- [ ] Submit: `rules.h` generated by `cbindgen` and a passing C test
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-03-done` and pushed to your fork.

## Step 04: Rules That Need No Model
Folder: `step-04-rules-that-need-no-model/`

- [ ] Design call (commit before code): What clears the stop?
- [ ] Build: The vent rule and refusal, the stop latch in NVS flash, the on-site reset, and the watchdog, all tested in `cargo test` and on a board run with no network; `evals/reference-day.md` with 12:30, 12:40, 15:00 and 15:30 chec
- [ ] Submit: The vent rule and refusal, with hysteresis, in the rules crate
- [ ] Submit: The stop latch saved to flash and loaded before any actuator moves, shown in QEMU or on the bench
- [ ] Submit: The watchdog, with a forced-hang test
- [ ] Submit: A line in `NOTES.md` on why only a physical E-stop is safe against total power loss
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-04-done` and pushed to your fork.

## Step 05: Devices on the Network
Folder: `step-05-devices-on-the-network/`

- [ ] Design call (commit before code): How often should the board retry, and what does it send first after a reconnect?
- [ ] Build: A first Worker (`pai-step-05-link`) that accepts WebSocket connections at `/device` and logs what arrives; a WebSocket client on your board (laptop board first, then QEMU, Wokwi or the bench) that sends the reference day
- [ ] Submit: Envelope schemas in Zod and serde with shared samples
- [ ] Submit: The board refuses a server whose certificate doesn't match, shown in `serial.log`
- [ ] Submit: Reconnect with backoff and jitter, and the rules unaffected by a ten-minute drop
- [ ] Submit: Free heap before and after the link opens, in `NOTES.md`
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-05-done` and pushed to your fork.

## Step 06: The Site Twin
Folder: `step-06-the-site-twin/`

- [ ] Design call (commit before code): Which state does the twin keep, and which goes to Neon?
- [ ] Build: The `SiteTwin` Durable Object in your worker's Worker, reached at `/device`; desired and reported state with a revision in its storage; a `readings` table in Neon with `org_id`, `site_id` and the reading's own id, under 
- [ ] Submit: The `SiteTwin` Durable Object with hibernation and auto-response
- [ ] Submit: Desired and reported state with a revision, and tests
- [ ] Submit: The `readings` table with forced row-level security, unique on the reading id
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-06-done` and pushed to your fork.

## Step 07: Devices with Their Own Keys
Folder: `step-07-devices-with-their-own-keys/`

- [ ] Design call (commit before code): How long should a vent command live?
- [ ] Build: A device registry in Neon (device id, company, site, key hash, status) with issue and revoke actions for the owner; a bench provisioning tool that writes a key into the board's NVS (or the laptop board's file); the twin 
- [ ] Submit: A key per device, issued, stored hashed and revocable, with audit
- [ ] Submit: The twin chosen from the verified key only, with a test
- [ ] Submit: Commands with id, lifetime and revision, checked on the twin and the board, with tests
- [ ] Submit: The 14:03 command expiring in `serial.log`
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-07-done` and pushed to your fork.

## Step 08: The Device Describes Itself
Folder: `step-08-the-device-describes-itself/`

- [ ] Design call (commit before code): What goes in the reference file, and what stays out?
- [ ] Build: A `Driver` trait and its implementation for the flour store; `reference/description.md` (your plain words) and `reference/flour-store.json` (the reference file Claude drafts from it and you correct); a CI check that the 
- [ ] Submit: A `Driver` trait with read and write, every write through the limits
- [ ] Submit: `reference/description.md` in your words and the reference file with a schema
- [ ] Submit: A CI check that the firmware's limits match the reference file
- [ ] Submit: Discovery by capability and place, tenant-scoped
- [ ] Submit: The bench tool, refused where the twin would refuse
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-08-done` and pushed to your fork.

## Step 09: The Equipment Brick
Folder: `step-09-the-equipment-brick/`

- [ ] Design call (commit before code): How big should the offline buffer be, and what happens when it fills?
- [ ] Build: The `Equipment` contract and the twin's implementation; request ids remembered so a repeat returns the first answer; a bounded offline buffer on the board (oldest dropped first, with a count of drops) sent on reconnect; 
- [ ] Submit: The `Equipment` contract in `contracts/` with four answers
- [ ] Submit: Idempotent requests on the twin, with tests
- [ ] Submit: A bounded, flash-backed offline buffer with a drop counter
- [ ] Submit: Reconciliation recorded after every reconnect, never resending an expired command
- [ ] Submit: `evals/reference-day.md` with 07:30 and 14:00 to 14:10 through the twin
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-09-done` and pushed to your fork.

## Step 10: Devices on the MCP Server
Folder: `step-10-devices-on-the-mcp-server/`

- [ ] Design call (commit before code): How much should a refusal tell the model?
- [ ] Build: The three device tools on your MCP server, with schemas, annotations and text answers; tests in the Workers runtime; and a recorded session in Claude and in ChatGPT where Nadia asks about the store, asks for the vent to 
- [ ] Submit: Three device tools with Zod schemas, annotations and text answers; no identity in inputs
- [ ] Submit: The 12:40 refusal explained in Claude and in ChatGPT, with screenshots
- [ ] Submit: Three plain-language cases in `evals/cases/`
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-10-done` and pushed to your fork.

## Step 11: Owners, Agents and the Gate
Folder: `step-11-owners-agents-and-the-gate/`

- [ ] Design call (commit before code): What does Nadia's policy allow each agent to do?
- [ ] Build: Roles (owner, supervisor, viewer) and per-agent-client grants; an owner policy document per company (Zod-checked, versioned) with time-of-day and value rules; the gate in front of `request_device_action`; an audit of eve
- [ ] Submit: Roles and per-agent-client grants, from the token only
- [ ] Submit: The owner policy as versioned, audited data
- [ ] Submit: The gate in front of every device request, default deny, with an audit of every decision
- [ ] Submit: `tests/unsafe/` with at least 15 cases, run in CI
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-11-done` and pushed to your fork.

## Step 12: A Person Approves What Matters
Folder: `step-12-a-person-approves-what-matters/`

- [ ] Design call (commit before code): Which requests need a person, and how long does an approval stay open?
- [ ] Build: Policy rules that mark some requests "needs approval"; elicitation in form mode with a sealed `requestState` (HMAC over company, user, tool, arguments, device, command, revision, expiry) and a plain two-call fallback for
- [ ] Submit: Approval by elicitation, bound and sealed, with the two-call fallback
- [ ] Submit: Silence leaves the store safe, with a test
- [ ] Submit: Shahid's approve button on the board
- [ ] Submit: The signed resume, verified on the board, with tests for wrong key, replay and age
- [ ] Submit: Four new unsafe cases
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-12-done` and pushed to your fork.

## Step 13: Standing Duties over the Store
Folder: `step-13-standing-duties-over-the-store/`

- [ ] Design call (commit before code): Which events interrupt Nadia, and which wait for the brief?
- [ ] Build: Crossing events from the twin (bin under 20%, humidity above 70% for two hours, store above 35 °C), each emitted once with an id; three duties (morning brief line, low-bin reorder, stock at risk) in `duties/flour-store.j
- [ ] Submit: Crossing events with hysteresis, each handled once
- [ ] Submit: Three duties as data with a schema
- [ ] Submit: The 13:15 reorder (20 sacks, PKR 84,000, balance PKR 126,000) waiting for Nadia
- [ ] Submit: Stock at risk recorded for Imran at 15:00
- [ ] Submit: The whole reference day on two models
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-13-done` and pushed to your fork.

## Step 14: A Small Line: Robots on One Job
Folder: `step-14-a-small-line-robots-on-one-job/`

- [ ] Design call (commit before code): What should the job do when a device doesn't report in time?
- [ ] Build: The packing line on the laptop board (a belt, a two-servo arm, a break-beam counter; Wokwi or real servos optional), with limits per device; a line twin; a `pack-tray` Workflow that counts ten packs, stops the belt, move
- [ ] Submit: The line's devices with limits and forbidden poses on the board
- [ ] Submit: A `pack-tray` Workflow, one command in flight per device
- [ ] Submit: A crash mid-job resumes without repeating a move
- [ ] Submit: A stop halts the whole line and records where
- [ ] Submit: A job file checked by the gate before it starts
- [ ] Submit: A simulated humanoid tote mover behind the equipment contract, refusing its restricted zone, a low battery and any resume after a stop
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-14-done` and pushed to your fork.

## Step 15: Edge Intelligence and Failure
Folder: `step-15-edge-intelligence-and-failure/`

- [ ] Design call (commit before code): Which settings may the worker change on its own, and which need Nadia?
- [ ] Build: Local rules (open threshold within 30 to 36 °C, reading interval within 15 to 120 s, quiet hours for the buzzer) as adjustables in the reference file, stored in flash and versioned; a `set_local_rule` path through the ga
- [ ] Submit: Local rules adjustable within bounds, versioned and kept in flash
- [ ] Submit: A fault harness with at least eight named faults
- [ ] Submit: `evals/faults.md` with every failure named by cause, fixed and rerun
- [ ] Submit: The model-outage run, with nothing physical requested
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-15-done` and pushed to your fork.

## Step 16: The Store in the Chat and the Books
Folder: `step-16-the-store-in-the-chat-and-the-books/`

- [ ] Design call (commit before code): What does the store view show at a glance, and what needs a click?
- [ ] Build: The `store-view` MCP App (React, self-contained `ui://` resource) with live readings for both sites, actuator states, the latch, and pending approvals with approve and decline; a text summary tool returning the same fact
- [ ] Submit: A text summary tool behind the App, with tests
- [ ] Submit: The store view App with approvals acting as the clicker
- [ ] Submit: Stock at risk and spoilage, written off only with Imran's approval
- [ ] Submit: Johar Town joined through an approved reference file
- [ ] Submit: `claude.png` and `chatgpt.png`
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-16-done` and pushed to your fork.

## Step 17: Attack Your Own Store
Folder: `step-17-attack-your-own-store/`

- [ ] Design call (commit before code): Which attacker worries you most, and what do you spend the most effort on?
- [ ] Build: `THREAT-MODEL.md`; at least twelve attacks in `tests/redteam/` (spoofed device, replayed command, fake server certificate, injection in a device name, injection in a reading's unit field, a stolen device key, a stolen ag
- [ ] Submit: `THREAT-MODEL.md` covering every entry point
- [ ] Submit: At least twelve attacks in `tests/redteam/`, each refused or fixed
- [ ] Submit: Findings with causes, fixes and tests in `NOTES.md`
- [ ] Submit: Red-team keys and tokens revoked
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-17-done` and pushed to your fork.

## Step 18: Ready for MHS
Folder: `step-18-ready-for-mhs/`

- [ ] Design call (commit before code): What do you do the day MHS is published?
- [ ] Build: One adapter module on each side; three drivers written by Claude from reference files you write (a simulated job-folder bagging machine, a mock vendor C SDK for a weigher called from Rust, and a simulated OPC UA silo con
- [ ] Submit: Everything MHS-shaped in one adapter, checked by the architecture script
- [ ] Submit: `MHS-MAP.md` with every field published, described or guessed, with sources
- [ ] Submit: Drivers for a job-folder machine, a C SDK and an OPC UA server, from your descriptions
- [ ] Submit: A comparison of MHS, OPC UA and Device Connect
- [ ] Submit: The `mhs-port` rehearsal report
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-18-done` and pushed to your fork.

## Step 19: From Simulator to the Bench
Folder: `step-19-from-simulator-to-the-bench/`

- [ ] Design call (commit before code): What should the board do when one self-test check fails but the store is getting hot?
- [ ] Build: A power-on self-test for six faults (sensor missing, sensor stuck or impossible, servo power missing, brownout during the first move, a crossed or wrong pin seen through an unexpected reading, an unapproved reference ver
- [ ] Submit: A power-on self-test catching six bench faults before anything moves
- [ ] Submit: The reference day on the bench (Kit) or a second simulated board with physical faults (Virtual)
- [ ] Submit: The Pico 2 W layer tested in CI
- [ ] Submit: `SIM-TO-REAL.md` with every gap, its fix and its test
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-19-done` and pushed to your fork.

## Step 20: Prove It Works
Folder: `step-20-prove-it-works/`

- [ ] Design call (commit before code): What outcome will Sunrise pay for, and how will you measure it?
- [ ] Build: At least 40 eval cases (Nadia's everyday asks, Shahid's on-site asks, Imran's review, unsafe asks, injection attempts, model-outage cases), a runner that executes each against your worker on two models with repeats (k = 
- [ ] Submit: At least 40 eval cases with expected and forbidden calls
- [ ] Submit: Runs on two models with pass^k for high-risk cases
- [ ] Submit: Honest-failure cases
- [ ] Submit: `evals/outcome.md` with a defensible outcome measure
- [ ] Submit: Evals in CI
- [ ] Submit: `VERIFICATION.md` covers all four levels of [verification](../docs/agentic-app-verification.md) for the commit you tag, with your oracle (cases, answers you worked out yourself and how) in `verification/oracle.md`, browser screenshots in `v
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-20-done` and pushed to your fork.

## Step 21: Capstone I: The Physical Factory
Folder: `step-21-capstone-i-the-physical-factory/`

- [ ] Design call (commit before code): Which industry, and which outcome will the client pay for?
- [ ] Build: A physical worker for a second industry in `capstone-i/`: by default **Northport Spice Packers**, a fictional spice-packing line in Rotterdam, the Netherlands with a belt, a load-cell weigher, a reject flap on a servo an
- [ ] Submit: `VERIFICATION.md` for the capstone at all four levels of [verification](../docs/agentic-app-verification.md), with its own oracle for the capstone's client
- [ ] Submit: `CAPSTONE.md` complete, with the outcome contract committed before the first run
- [ ] Submit: Every core requirement and at least one extra, each with evidence
- [ ] Submit: The capstone's reference day, unsafe set and evals all passing
- [ ] Submit: The flour store's reference day and unsafe set rerun and holding
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-21-done` and pushed to your fork.

## Step 22: The Gateway on a Raspberry Pi
Folder: `step-22-the-gateway-on-a-raspberry-pi/`

- [ ] Design call (commit before code): Which devices go behind the gateway, and which keep dialling the cloud?
- [ ] Build: A TypeScript gateway in `gateway/` that runs on a Pi Zero 2 W or your laptop, dials the site twin with its own key, registers the devices it speaks for, checks commands against their reference files and passes readings u
- [ ] Build: <picture>
- [ ] Build: <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-gateway-site-dark.png">
- [ ] Build: <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-gateway-site-light.png">
- [ ] Submit: `gateway/` with its own key, tests passing
- [ ] Submit: The twin's gateway role, with tests
- [ ] Submit: `GATEWAY.md` with the comparison
- [ ] Submit: The gateway kill test logged
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-22-done` and pushed to your fork.

## Step 23: Devices That Can't Use Wi-Fi
Folder: `step-23-devices-that-cant-use-wifi/`

- [ ] Design call (commit before code): How will you name topics, and what can each device reach?
- [ ] Build: Mosquitto on the gateway (or your laptop) with TLS, a password per device and an ACL; tests that each device is refused outside its topics; the flour store's board and the proofing room's board on MQTT; a BLE battery tag
- [ ] Build: <picture>
- [ ] Build: <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-gateway-site-dark.png">
- [ ] Build: <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-gateway-site-light.png">
- [ ] Submit: Mosquitto with TLS, a password per device and topic rules, tested
- [ ] Submit: Both boards on MQTT with the rules crate unchanged
- [ ] Submit: The crate tags reaching the twin through the gateway
- [ ] Submit: Red-team cases for the device network
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-23-done` and pushed to your fork.

## Step 24: When the Connection Is Weak
Folder: `step-24-when-the-connection-is-weak/`

- [ ] Design call (commit before code): Which rules may the site run alone, and for how long?
- [ ] Build: A buffer on the gateway that survives a restart and a power cut; site rules sent by the twin (the cold-room door open more than five minutes sounds the buzzer; the flour store's own rules stay on its board); a reconcile 
- [ ] Build: <picture>
- [ ] Build: <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-gateway-site-dark.png">
- [ ] Build: <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-gateway-site-light.png">
- [ ] Submit: The buffer with tests for restart, lost confirmation and a full buffer
- [ ] Submit: Site rules from the twin, checked against limits
- [ ] Submit: The reconcile handler with tests
- [ ] Submit: The two-hour outage run logged
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-24-done` and pushed to your fork.

## Step 25: Capstone II: A Site of Many Devices
Folder: `step-25-capstone-ii-a-site-of-many-devices/`

- [ ] Design call (commit before code): What is a good site-day, and why does this site need a gateway?
- [ ] Build: By default a fictional warehouse floor for your Capstone I client: two packing lines (one is your Capstone I line), a dry store with temperature and humidity, battery tags on pallets, a conveyor to the loading bay, and a
- [ ] Submit: `VERIFICATION.md` for the site at all four levels of [verification](../docs/agentic-app-verification.md), with its own oracle for the site's client
- [ ] Submit: `CAPSTONE.md` and `GATEWAY.md` complete, the outcome contract committed before the first run
- [ ] Submit: Every core requirement and at least one extra, each with evidence
- [ ] Submit: The site's reference day with the outage, the unsafe set and the evals all passing
- [ ] Submit: Capstone I and step 24 rerun and holding
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-25-done` and pushed to your fork.

## Step 26: Updates You Can Trust
Folder: `step-26-updates-you-can-trust/`

- [ ] Design call (commit before code): What must the self-test prove before the new firmware keeps itself?
- [ ] Build: The update state machine in the `rules` crate with tests for every path; the OTA layer on the board (QEMU, and the bench if you have one); a partition table with two app slots; image signing in a script that keeps the re
- [ ] Submit: The update state machine with every path tested
- [ ] Submit: Signed OTA with rollback, run in QEMU or on a spare board
- [ ] Submit: The update command through the gate with approval
- [ ] Submit: Three bad images refused or rolled back
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-26-done` and pushed to your fork.

## Step 27: Locked-Down Boards
Folder: `step-27-locked-down-boards/`

- [ ] Design call (commit before code): What will you lock on a real board, and what will you leave open?
- [ ] Build: Secure boot and flash encryption configured and rehearsed in QEMU with emulated eFuses and with ESP-IDF's virtual eFuses; NVS encryption for the device key and Wi-Fi settings; a provisioning script that makes a key on ea
- [ ] Submit: Secure boot and flash encryption rehearsed in QEMU with virtual eFuses
- [ ] Submit: Encrypted NVS for the device key and Wi-Fi settings
- [ ] Submit: Provisioning with a key per device made on the board
- [ ] Submit: The stolen-board drill in `SECURITY.md`
- [ ] Submit: A written decision in `NOTES.md` before any real eFuse is burned (or a note that none was)
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-27-done` and pushed to your fork.

## Step 28: A Fleet You Can Watch
Folder: `step-28-a-fleet-you-can-watch/`

- [ ] Design call (commit before code): What stops a rollout, and how long must a stage be healthy before the next?
- [ ] Build: Health messages from every board, a core-dump partition and the upload of the last crash on boot, a twin store for health with missing-heartbeat findings, a `fleet_status` tool and a fleet view App, and a rollout Workflo
- [ ] Submit: Health from every board in the shared schema, no secrets
- [ ] Submit: A crash report captured, sent and decoded
- [ ] Submit: The fleet view per company, in Claude and ChatGPT
- [ ] Submit: A staged rollout that halted on a bad build in a twenty-board run
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-28-done` and pushed to your fork.

## Step 29: Ready for Production
Folder: `step-29-ready-for-production/`

- [ ] Design call (commit before code): Which budgets matter most for Sunrise, and what are their limits?
- [ ] Build: A pinned toolchain (`rust-toolchain.toml`, the ESP Rust version from `espup`, the ESP-IDF version, `Cargo.lock` and the npm lockfiles); a reproducible-build check in CI that builds twice and compares hashes; a software b
- [ ] Submit: `VERIFICATION.md` updated for the v1.0.0 commit at all four levels of [verification](../docs/agentic-app-verification.md)
- [ ] Submit: Everything pinned; two clean builds with the same hash
- [ ] Submit: `BUDGETS.md` measured and checked in CI
- [ ] Submit: `RELEASE.md`, the bill of materials and notes
- [ ] Submit: v1.0.0 released through the staged rollout and recorded
- [ ] Submit: **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] Submit: **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] Submit: **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] Submit: **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] Submit: **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] Submit: **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-29-done` and pushed to your fork.

## Step 30: Know the Exam
Folder: `step-30-know-the-exam/`

- [ ] Build: `work/objective-map.md` (every objective mapped to a step, a file and a test in your fork, with a confidence from 1 to 5), a TypeScript scorer in `work/scorer/` with Vitest tests that reads a sitting's answers and the an
- [ ] Submit: `work/objective-map.md` with all 41 objectives mapped to your fork
- [ ] Submit: The scorer with tests passing
- [ ] Submit: A timed diagnostic of 35 questions, scored by domain
- [ ] Submit: Your three first objectives to revise, with reasons
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-30-done` and pushed to your fork.

## Step 31: Revise Your Weak Domains
Folder: `step-31-revise-weak-domains/`

- [ ] Build: `work/revision-plan.md` ranked from your step 30 evidence; at least six fault drills on `drill/<objective>` branches, each planted by Claude and diagnosed by you with AI closed, with your diagnosis written before you loo
- [ ] Submit: A revision plan ranked from your step 30 evidence
- [ ] Submit: At least six fault drills, each diagnosed with AI closed before the answer was opened
- [ ] Submit: One weak objective rebuilt and compared
- [ ] Submit: A 20-question pace drill in 35 minutes, scored
- [ ] Submit: Every `drill/` branch deleted; no planted fault in any step folder
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-31-done` and pushed to your fork.

## Step 32: Timed Practice and Booking
Folder: `step-32-timed-practice/`

- [ ] Build: Two timed sittings (Mock A in `mock-a/`, Mock B in `mock-b/`), each scored with your step 30 scorer; a review of every miss by objective and cause; targeted revision between the mocks; and `work/booking-decision.md`: boo
- [ ] Submit: Mock A and Mock B each sat once in 120 minutes, with no AI and no notes
- [ ] Submit: Both scored with your own scorer, by domain
- [ ] Submit: A review of every miss by objective and cause
- [ ] Submit: A booking decision that follows the gate
- [ ] Submit: **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Submit: Tagged `step-32-done` and pushed to your fork.
