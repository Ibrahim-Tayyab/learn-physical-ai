"""PREP NOT GRADED tests for the synthetic simulation. Run: python3 -m unittest discover -s tests -v"""
import sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "simulation"))
from virtual_store import Reading, VirtualBoard, Command, Gate, ToteMover, Line, GatewayBuffer, Firmware, sign

class TestReadings(unittest.TestCase):
    def test_out_of_range_refused(self): self.assertIn("out of range", Reading("temp",85,"C",0).validate(-10,60,10))
    def test_stale_refused(self): self.assertIn("stale", Reading("temp",30,"C",0).validate(-10,60,999))
    def test_fresh_ok(self): self.assertIsNone(Reading("temp",30,"C",100).validate(-10,60,150))
class TestBoard(unittest.TestCase):
    def test_vent_opens_above_35(self):
        b=VirtualBoard(); b.tick(36,50,80,0); self.assertGreater(b.vent_deg,0)
    def test_never_close_above_37(self):
        b=VirtualBoard(vent_deg=60); self.assertIn("never close", b.set_vent(30,38))
    def test_vent_limit_and_rate(self):
        b=VirtualBoard(); self.assertIn("past limit", b.set_vent(120,30)); self.assertIn("rate", b.set_vent(60,30))
    def test_stop_latch_agent_cannot_clear(self):
        b=VirtualBoard(); b.press_stop(); self.assertIn("cannot undo", b.agent_clear_stop())
        self.assertIn("latched", b.set_vent(30,30)); self.assertIn("long press", b.onsite_reset(False))
        self.assertIn("ok", b.onsite_reset(True))
    def test_bin_alert_once_per_crossing(self):
        b=VirtualBoard(); a=b.tick(30,50,10,0); c=b.tick(30,50,10,60)
        self.assertTrue(any("bin low" in e for e in a)); self.assertFalse(any("bin low" in e for e in c))
    def test_stock_at_risk_after_2h(self):
        b=VirtualBoard(); b.tick(30,80,80,0); self.assertTrue(any("stock at risk" in e for e in b.tick(30,80,80,7300)))
class TestGate(unittest.TestCase):
    def setUp(self): self.b=VirtualBoard(vent_deg=60); self.g=Gate("sunrise")
    def cmd(self,**kw): d=dict(id="c1",tenant="sunrise",action="vent",value=30,expires_s=1000,revision=1,approved_revision=1); d.update(kw); return Command(**d)
    def test_cross_tenant_refused(self): self.assertIn("cross-tenant", self.g.check(self.cmd(tenant="crescent"),0,self.b,30))
    def test_expired_refused(self): self.assertIn("expired", self.g.check(self.cmd(),2000,self.b,30))
    def test_stale_revision_refused(self): self.assertIn("stale revision", self.g.check(self.cmd(revision=0),0,self.b,30))
    def test_unapproved_close_refused(self): self.assertIn("approval", self.g.check(self.cmd(approved_revision=None),0,self.b,30))
    def test_replay_refused(self):
        self.assertEqual("ok", self.g.check(self.cmd(),0,self.b,30))
        self.assertIn("replay", self.g.check(self.cmd(),0,self.b,30))
class TestLine(unittest.TestCase):
    def test_tote_restricted_zone(self): self.assertIn("restricted", ToteMover(90).job("oven",10))
    def test_tote_battery_reserve(self): self.assertIn("battery", ToteMover(30).job("packing",20))
    def test_line_chained_job(self):
        t=ToteMover(90); log=Line().run_job([("conveyor",lambda:"ok"),("arm",lambda:"ok"),("tote",lambda:t.job("packing",10))])
        self.assertEqual("job complete", log[-1])
    def test_line_stops_on_refusal(self):
        t=ToteMover(90); log=Line().run_job([("tote",lambda:t.job("oven",10)),("arm",lambda:"ok")])
        self.assertIn("line stopped", log[-1])
class TestGatewayFirmware(unittest.TestCase):
    def test_buffer_drops_oldest_counts(self):
        g=GatewayBuffer(capacity=2)
        for i in range(3): g.push(Command(f"c{i}","sunrise","vent",30,1000,1))
        self.assertEqual(1,g.dropped); self.assertEqual("c1",g.queue[0].id)
    def test_expired_dropped_on_reconnect(self):
        g=GatewayBuffer(); g.push(Command("old","sunrise","vent",30,10,1)); g.push(Command("new","sunrise","vent",30,9999,1))
        live,expired=g.flush(now_s=100); self.assertEqual((1,1),(len(live),expired))
    def test_signed_update_and_rollback(self):
        f=Firmware("1.0"); p=b"prep-payload"
        self.assertIn("bad signature", f.update("2.0",p,"deadbeef",True))
        self.assertIn("rollback", f.update("2.0",p,sign(p,f.key),False)); self.assertEqual("1.0",f.version)
        self.assertIn("ok", f.update("2.0",p,sign(p,f.key),True))
if __name__=="__main__": unittest.main()
