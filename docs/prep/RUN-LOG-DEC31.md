# Run log — B7 Physical AI (virtual track) prep prototype verification

> **PREP / SYNTHETIC VERIFICATION ONLY — NOT Mohammed Ibrahim Memon's graded run evidence.**
> Re-run by Muse on 2026-12-31 (Asia/Karachi, early morning PKT) against fork main at `8761370` to confirm the
> preparation prototype in `docs/prep/` actually executes. All data is invented/
> synthetic. This log claims no bootcamp step done, no score, no defence and
> no submission readiness. Graded evidence for this bootcamp remains 0% until
> Mohammed Ibrahim Memon does the real steps himself.

Result summary: 21 unit tests on the virtual store simulation: stale/out-of-range readings refused, tote restricted-zone and battery-reserve rules, line stops on refusal, gateway buffer drops oldest, expired messages dropped on reconnect, signed update with rollback. No hardware claimed.

## Command

```text
cd docs/prep
python3 -m unittest discover -s tests -v
```

Exit status: 0

```text
test_bin_alert_once_per_crossing (test_virtual_store.TestBoard.test_bin_alert_once_per_crossing) ... ok
test_never_close_above_37 (test_virtual_store.TestBoard.test_never_close_above_37) ... ok
test_stock_at_risk_after_2h (test_virtual_store.TestBoard.test_stock_at_risk_after_2h) ... ok
test_stop_latch_agent_cannot_clear (test_virtual_store.TestBoard.test_stop_latch_agent_cannot_clear) ... ok
test_vent_limit_and_rate (test_virtual_store.TestBoard.test_vent_limit_and_rate) ... ok
test_vent_opens_above_35 (test_virtual_store.TestBoard.test_vent_opens_above_35) ... ok
test_cross_tenant_refused (test_virtual_store.TestGate.test_cross_tenant_refused) ... ok
test_expired_refused (test_virtual_store.TestGate.test_expired_refused) ... ok
test_replay_refused (test_virtual_store.TestGate.test_replay_refused) ... ok
test_stale_revision_refused (test_virtual_store.TestGate.test_stale_revision_refused) ... ok
test_unapproved_close_refused (test_virtual_store.TestGate.test_unapproved_close_refused) ... ok
test_buffer_drops_oldest_counts (test_virtual_store.TestGatewayFirmware.test_buffer_drops_oldest_counts) ... ok
test_expired_dropped_on_reconnect (test_virtual_store.TestGatewayFirmware.test_expired_dropped_on_reconnect) ... ok
test_signed_update_and_rollback (test_virtual_store.TestGatewayFirmware.test_signed_update_and_rollback) ... ok
test_line_chained_job (test_virtual_store.TestLine.test_line_chained_job) ... ok
test_line_stops_on_refusal (test_virtual_store.TestLine.test_line_stops_on_refusal) ... ok
test_tote_battery_reserve (test_virtual_store.TestLine.test_tote_battery_reserve) ... ok
test_tote_restricted_zone (test_virtual_store.TestLine.test_tote_restricted_zone) ... ok
test_fresh_ok (test_virtual_store.TestReadings.test_fresh_ok) ... ok
test_out_of_range_refused (test_virtual_store.TestReadings.test_out_of_range_refused) ... ok
test_stale_refused (test_virtual_store.TestReadings.test_stale_refused) ... ok

----------------------------------------------------------------------
Ran 21 tests in 0.001s

OK
```
