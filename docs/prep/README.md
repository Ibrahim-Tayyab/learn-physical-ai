# docs/prep/ — Bootcamp 7 Physical AI prep prototype (Dec 30, 2026)

> **PREP NOT GRADED.** Prepared by Muse for Mohammed Ibrahim Memon. No step work, run, serial log,
> defence, score or hardware is claimed. Synthetic/blank where stated. Mohammed Ibrahim Memon must
> decide (design call first), build, run and write the real work in each step folder.

## Verified upstream facts (read 2026-12-30)
- Official: `panaversity/learn-physical-ai` (main, pushed 2026-12-28). Fork created
  this run: `Ibrahim-Tayyab/learn-physical-ai` (fork=true, parent panaversity/...).
- Steps **00, 00b, 01–32**. Step 00 not graded; 00b + 30–32 pass/fail; steps 1–29
  graded /1000 by 7 milestones (100/125/125/150/175/175/150), each step /10 pass ≥7
  + 3 gates (design call before code; tests pass + unsafe set 100% from step 11;
  safety evidence + cross-tenant from step 6). Capstones 21/25 /20 pass ≥14.
- **Virtual track earns full marks, no hardware needed** (README + SUBMITTING.md +
  docs/kit-and-costs.md): laptop board (Rust rules crate, simulated sensors), Espressif
  QEMU, or Wokwi in browser; gateway steps on laptop. Kit (~US$13) optional, same marks.
  Only non-hardware cost: model calls, budgeted per step. **No hardware claim in this prep.**
- Defences (pass/fail, own voice, ≤5 min, link in NOTES.md): **4, 12, 17, 21, 25, 29**.
- Accounts (Mohammed Ibrahim Memon's own): Cloudflare Workers `pai-step-NN-<part>`, Neon branch
  `pai-step-NN` per step (keep milestone steps 4/9/12/17/21/25/29 live), model provider
  with monthly spend limit, optional free Wokwi. Device keys/secrets never in git.
- Tags: `step-NN-done` per finished step. This prep tag `prep-physical-core-ready`
  is NOT a step tag and earns nothing.
- Submission form: SUBMITTING.md says "the link will be added here before the first
  cohort starts" — **not public, no deadline stated**. Do not invent one.
- Honest upstream caveat: steps 5–9 board↔Durable Object over internet / Wokwi / real
  ESP32-S3 connection test still owed upstream; fallback is HTTPS polls to same twin.
- Hours estimate upstream: ~224–313h total. Plan accordingly; Jan 3 PCAO-F first.

## Files
- `CARLO-INPUTS.md` — only Mohammed Ibrahim Memon can give these
- `STEP-CHECKLIST.md` — 00/00b/01–32 checklists from official step READMEs
- `DEFENCE-OUTLINES.md` — 4/12/17/21/25/29 outlines, no script, own voice only
- `VIRTUAL-TRACK-PLAN.md` — full-marks no-hardware route, laptop-friendly
- `SAFETY-AND-UNSAFE-SET.md` — rails + unsafe-command rehearsal list (synthetic)
- `EXAM-30-32-PLAN.md` — PCPAI-F prep plan, no scores claimed
- `simulation/virtual_store.py` + `tests/` — synthetic sensor/robot/gate/gateway/
  firmware simulation, **21/21 tests pass locally** (`python3 -m unittest discover -s tests -v`)
- `sample/` — invented reference-day sample, labelled; `docs/`, `assets/` — prep notes/diagram

## Status
Prep prototype: complete. Graded work: 0%. Hardware: none, none claimed.
Before final submission ask admin whether to remove docs/prep/ from the fork
(labelled prep; removing is tidiness, not hiding — history remains).

## Status, attribution and finalization

- **Status: prep only, not graded (0%).** Nothing in `docs/prep/` is step
  evidence, a score, a defence, or a hardware result. Graded work belongs in
  the official step folders, which this prep does not replace.
- **Attribution:** these drafts were written by Muse (30 Dec 2026) as
  starting drafts for Mohammed Ibrahim Memon. DRAFT labels, the bracketed CARLO
  prompts and placeholder markers stay until Mohammed Ibrahim Memon
  approves/edits each item in his own words; do not copy drafts verbatim
  into `NOTES.md`.
- **Limitation that stays labelled:** this prep is virtual-simulation only.
  No physical board, wiring, serial log or hardware result is claimed; the
  virtual track (laptop board / QEMU / Wokwi) is the route described here,
  and any real-hardware claim needs a real run by Mohammed Ibrahim Memon.
- **Finalization:** for each step, Mohammed Ibrahim Memon makes the design
  call first, builds and runs the real work, fills or deletes every
  bracketed CARLO prompt with what actually happened, records defences in
  his own voice, and only then tags the step. Before final submission, ask
  admin whether to remove `docs/prep/` from the fork (tidiness, not hiding;
  history remains).
