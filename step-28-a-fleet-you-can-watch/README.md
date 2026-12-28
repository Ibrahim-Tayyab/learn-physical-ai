# Step 28: A Fleet You Can Watch

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 28` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

One board you can watch on a serial log. Twenty boards across three sites you can't. Each board now sends its health to the twin (version, uptime, free memory, reset reason, signal strength, rollbacks) and a crash report from the last crash, saved to flash by ESP-IDF's core dump. A fleet view shows every board at a glance, and a staged rollout runs as a Workflow that goes from one board to a tenth to all, and stops itself when crashes, rollbacks or missing heartbeats pass a limit.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk now has boards at Gulberg, Johar Town and the packing business. Nadia's question is simple: are all my devices healthy right now? Ledger Desk's is harder: can we update twenty boards on a Friday without anyone watching?

> 🎓 **In a class?** This step is **class 28 of 30**. Open the [class 28 workspace](../docs/classes/class-28.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS describes devices that agents can discover and query. A board that reports its own health in a fixed shape is discoverable in the same spirit, and a rollout that stops itself is the owner keeping control when agents act at scale.

> 🔒 **Production firmware.** Milestone 7 makes the board fit for a real site. On the Virtual track the update, rollback and lock-down logic is a state machine in the `rules` crate (tested with `cargo test`) and runs for real in Espressif's QEMU, which emulates the flash and, with ESP-IDF's virtual eFuses, the security settings. On the Kit track you may also run it on a board you are willing to lock.

## Learn first

- [45.4 Locked-down boards and a fleet you can watch](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/locked-down-boards-and-a-fleet/): a fleet you can watch: health, crash reports and what the view shows
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): metrics you can defend: health a client can read
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure: crash reports by cause
- [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/): checks in CI and in the rollout
- [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/): the rollout as a durable Workflow

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF core dump](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/core_dump.html): ESP-IDF core dumps
- [ESP-IDF watchdogs](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/wdts.html): watchdogs and reset reasons
- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/): the staged rollout as a Workflow
- [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview): the fleet view as an MCP App

## Why this step matters

Fleets fail quietly: a slow memory leak, a board that reboots every night, an update that works on nineteen boards and loops on the twentieth. Without health you only learn from the client. With health, crash reports and a rollout that stops itself, you learn first, and a bad update reaches one board, not all of them.

## The brick: fleet health and staged rollout

- **What it is:** A health message in a fixed Zod schema from every board; the last crash's core dump sent on the next boot; a fleet view tool and MCP App; and a rollout Workflow with stages and automatic halt rules.
- **Why a physical worker needs it:** Many boards on many sites must be watched without someone reading logs, and updated without one bad image reaching them all.
- **The contract:** Every board reports health on a schedule and after every boot; a missing heartbeat is a finding; a rollout advances only when the stage's boards are healthy for a set time; it halts and stays halted on any limit, until a person resumes it through the gate.
- **Where it runs:** The board's health and core-dump modules, the twin's health store, a fleet tool and App in the MCP server, and the rollout Workflow.

## What you will learn

- What health a board should send, and how often
- How to capture, send and read a crash report from a board
- How to run a staged rollout that stops itself
- How to show a fleet's state to an owner and to the worker

## What you will build

Health messages from every board, a core-dump partition and the upload of the last crash on boot, a twin store for health with missing-heartbeat findings, a `fleet_status` tool and a fleet view App, and a rollout Workflow (one board, then a tenth, then all) with halt rules; tested on a simulated fleet of twenty boards on your laptop with one board given a bad build that crashes every few minutes.

## Key concepts

- **Heartbeat:** a small health message a board sends on a schedule, so silence itself is a signal
- **Core dump:** a copy of the board's memory at the moment it crashed, saved to flash and read later
- **Reset reason:** why the board last restarted: power on, watchdog, crash, brownout or an update
- **Staged rollout:** updating a few boards, checking them, then more, so a bad image stops early
- **Halt rule:** a limit (crashes, rollbacks, silence) that stops a rollout on its own

## Prerequisites

- [Step 27](../step-27-locked-down-boards/README.md) finished and tagged `step-27-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Every board's health and last crash visible in one place; a missing board noticed within minutes; and a rollout that reaches one board, then a tenth, then all, and halts on its own when a stage goes bad, staying halted until a person resumes it.

### The architecture

- Board: a health module that sends version, uptime, free heap and its low-water mark, reset reason, signal strength, rollbacks and the last command id, every five minutes and after each boot; a core-dump partition and an upload of the last dump, once, on boot.
- `contracts/health.ts`: the health schema in Zod, shared by the twin and the simulated fleet.
- The twin: the latest health per board, a finding for a heartbeat missed twice, and a daily summary per site.
- The MCP server: a `fleet_status` tool (by company, read-only) and a fleet view App.
- `cloud/src/rollout/`: a Workflow with stages, wait times and halt rules; resume goes through the gate.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- A rollout halts on its own and stays halted; only a person resumes it, through the gate.
- Health and crash reports carry no secrets: no keys, passwords or command contents.
- Fleet views are per company; Crescent never sees Sunrise's boards.
- A health message is untrusted input, checked by the schema.

### Instructions

**1. Start the step.** Start a new session for step 28. Copy step 27 into `step-28-a-fleet-you-can-watch/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-28`.

```text
This is step 28 of the Physical AI Workers bootcamp. Read AGENTS.md and step-28-a-fleet-you-can-watch/README.md first. Then copy step-27-locked-down-boards/ into step-28-a-fleet-you-can-watch/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-27 to pai-step-28; set compatibilityDate to today's date in UTC. Start step-28-a-fleet-you-can-watch/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What stops a rollout, and how long must a stage be healthy before the next?** Set the halt rules (crash count, rollbacks, missed heartbeats, free-memory floor) and the wait at each stage. The sharp question for Claude: which slow failure would get past your wait times and reach every board? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 28 in the Decisions table of step-28-a-fleet-you-can-watch/NOTES.md. The question is: What stops a rollout, and how long must a stage be healthy before the next? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Send health from every board.

```text
Write the board's health module: version, uptime, free heap and its low-water mark, reset reason, signal strength, rollbacks and the last command id, every five minutes and after each boot, in the schema in contracts/health.ts. Add it to the laptop board and QEMU. Show me a health message and check it carries no secret.
```

**4.** Capture and send crash reports.

```text
Add a core-dump partition and turn on ESP-IDF's core dump to flash. On boot, if there's a dump, send it to the twin once and clear it. Plant a crash in QEMU (a deliberate panic behind a test command that only the bench tool can send), then show me the dump decoded with the right tool, pointing at the line that crashed.
```

**5.** Watch for silence.

```text
In the twin, keep the latest health per board and raise a finding when a board misses two heartbeats, once, not every five minutes. Add a daily summary per site for Nadia. Write tests and run them with a board that stops sending.
```

**6.** Show the fleet.

```text
Add a read-only fleet_status tool and a fleet view MCP App: every board for the caller's company with its site, version, health, last crash and any finding. Test that a Crescent user sees none of Sunrise's boards. Show it in Claude and in ChatGPT.
```

**7.** Build the staged rollout.

```text
Write cloud/src/rollout/ as a Workflow: one board, wait; a tenth of the fleet, wait; then the rest. Before each stage it checks my halt rules from the design call; if any is broken, it halts, records why, tells the owner, and stays halted until a person resumes it through the gate. Write tests for each halt rule and run them.
```

**8.** Roll a bad build across a simulated fleet.

```text
Start a simulated fleet of twenty boards on my laptop across three sites. Roll out a good build, then a bad build that crashes every few minutes on one board model only. Show me the rollout halting, how many boards got the bad build, the crash reports, and the rollbacks. Then try to resume as a viewer and as the owner, and show me what happens.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-28-a-fleet-you-can-watch. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-28-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The health module and schema
- A decoded crash report from QEMU
- Missed-heartbeat findings and the daily summary
- `fleet_status` and the fleet view in Claude and ChatGPT
- The rollout Workflow with its halt-rule tests
- The twenty-board run with a bad build, halted

## Acceptance: tests and evals

**Health:** every board, on schedule and after boot, no secrets. **Silence:** a missing board found within two heartbeats, once. **Rollout:** halts on every halt rule, stays halted, resumes only through the gate; the bad build reaches no more than the first stage. **Tenant isolation:** the fleet view is per company. **The reference day:** holds while health is sent.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me which three numbers tell me that a board is unwell. Then ask me what stops a bad release after the first few boards. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-28.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Sixty barriers

> Thaler Parken in Villach has 60 barrier boards in eleven garages. Each board sends a health message every five minutes. The twin raises a finding when a board misses two in a row.
>
> In three of the garages, the network is switched off every night from 01:00 to 04:00. The barriers there stay open at night. These garages have 14 of the 60 boards.
>
> A new version goes to one board first, then to six, and then to all the others. Four of the six are in the three garages without a network at night.
>
> **Constraints**
>
> 1. A stage is healthy when each of its boards has run for six hours in a row.
> 2. An update stops a barrier for a few minutes. So a stage may only start between 20:00 and 05:00.
> 3. The rollout halts when a board with the new version crashes, is restarted by its watchdog, or misses two health messages in a row, whatever the cause. After any other restart, the six hours of that board begin again.

**1.** It is 18:00, and the first board is healthy. The team wants the six to pass as early as possible. When should their stage start? *Choose one.*

- **A.** At 20:00
- **B.** At 01:00
- **C.** At 19:00
- **D.** At 04:00

**2.** Every morning, the owner finds 14 findings about boards in these three garages, and now reads none of them. What should the twin do in future when a board there goes silent at one o'clock at night? *Choose one.*

- **A.** Raise a finding if all boards of its garage are silent
- **B.** Raise a finding after two messages, as by day
- **C.** Raise a finding if it is still silent at 04:10
- **D.** Raise a finding after two and a half hours of silence

**3.** The new version is 5.2. Six hours after the stage of the six began, a part of the fleet view says:

```text
board        version  running for  last restart   free memory
A-07, A-31   5.2      5 h 50       update         96 KB
A-19         5.2      0 h 40       power on       97 KB
A-22, B-11   5.2      5 h 48       update         95 KB
B-14         5.2      5 h 49       update         96 KB
B-03         5.1      0 h 25       watchdog       94 KB
missed health messages in this stage: A-19 three in a row, all others none
note: electricians switched the power of A-19 off and on again
```

What should the rollout do now? *Choose one.*

- **A.** Wait, because of board A-19
- **B.** Halt, because of board B-03
- **C.** Halt, because of board A-19
- **D.** Go on, as all six work well

#### Case 2: Colder drinks, less memory

> Golondrina Vending in Tandil runs 180 machines for three customers: a hospital, a school and a factory. Version 7.4 cools too little, and people complain about warm drinks. Version 8.0 repairs this. It runs on 20 machines at the hospital and the school. The other 160 machines still have 7.4.
>
> The 20 machines were updated right after a filling, and have 100 KB of free memory. The next fillings are on day 5 and day 9 of this stage. On day 2, a developer fills a test machine by chance. With 8.0, but not with 7.4, each filling takes 70 KB of free memory, and it doesn't come back. Below 20 KB, a machine crashes. The developer halts the rollout.
>
> **Constraints**
>
> 1. A stage lasts three days. It halts by itself when a machine has less than 40 KB of free memory, or crashes.
> 2. Version 8.1, without this fault, can go to the 20 machines on day 6.
> 3. By contract, each customer hears within a day about a fault in a version on its own machines. No customer may learn anything about another one's machines.

**4.** Which change to the stage would have halted it without the developer's luck? *Choose one.*

- **A.** Halt it when the free memory differs between two machines
- **B.** Halt it when the free memory falls on each day of the stage
- **C.** Halt it when a machine has less than 70 KB of free memory left
- **D.** Let it last six days, and keep the other rules as they are

**5.** What should happen to the 20 machines until version 8.1 is there? *Choose one.*

- **A.** They keep version 8.0, and their memory is watched daily
- **B.** They get 8.0 once more, so that their memory is full again
- **C.** They are switched off, and the customers are told why
- **D.** They get the code of 7.4 again, under a newer number

**6.** The manager of the factory has heard about "a memory fault" and asks if the factory's machines have it. What should the answer be? *Choose one.*

- **A.** "We can't say anything about faults before the repair is out."
- **B.** "Yes, it is known. Your machines get a repair in four days."
- **C.** "No. Your machines run 7.4, and it is not in that version."
- **D.** "No. It is only on machines at the hospital and the school."

#### Single questions

**7.** The boards of a cold store in Antalya get firmware 6.1. Now the twin refuses their health messages. The team compares:

```text
shared health schema, since 3 May   number 2: free memory in bytes
message from firmware 6.1           schema 2, free memory 98304
message from firmware 6.0           schema 1, free memory 96
twin, last changed on 11 April      checks: 0 to 512, in KB
```

What should the team do? *Choose one.*

- **A.** Teach the twin schema 2, beside schema 1
- **B.** Let the twin divide any value above 512 by 1,024
- **C.** Make the boards send KB again, as before
- **D.** Let the twin accept values from 0 to 98,304

**8.** A belt and an arm load trays in a warehouse in Matosinhos. Their boards need version 4.0, and a board with 4.0 can't work with one that has 3.9. Each update takes ten minutes. Trays come all day, two minutes apart, and none come between two and three at night. Both boards passed the update on test copies. How should the rollout treat the pair? *Choose one.*

- **A.** Update both in the pause, and start jobs after both have reported
- **B.** Update the arm tonight, and the belt after one good day of work with it
- **C.** Update both between two trays, at the same moment
- **D.** Update the belt in the pause, and the arm in the next one

**9.** A rollout in the depots of a courier firm in Varna halted. The reason is "more than 3 crashes in this stage". The person on call sees the crash reports:

```text
received  board  crashed at    program line  sent after
03:10     C-14   Tue 22:41:07  scan 212      power on
05:30     C-14   Tue 22:41:07  scan 212      power on
07:05     C-14   Tue 22:41:07  scan 212      power on
07:50     C-14   Tue 22:41:07  scan 212      power on
```

What is wrong here, besides the crash itself? *Choose one.*

- **A.** The rule of 3 crashes is too strict for this stage
- **B.** A report stays on the board after it was sent
- **C.** The twin has stored one message four times
- **D.** The board crashes again and again in the same line

**10.** A locker company in Oradea puts its boards on mobile links. Each board may use 1,000,000 bytes in a month of 30 days for its health messages. One message has 200 bytes. A missing board must be noticed within 25 minutes, and two missed messages in a row make a finding. How often should a board send? *Choose one.*

- **A.** Every 15 minutes
- **B.** Every 10 minutes
- **C.** Every 20 minutes
- **D.** Every 5 minutes

**11.** It is Friday noon in Durban. A tool-rental firm wants to update the key cabinets of its eight shops. A cabinet that fails needs a person who opens it by hand. Seven shops are closed at weekends, and their first customers come on Monday at six. The airport shop always has staff. The first stage is one cabinet, and lasts 48 hours. The rollout halts by itself. What is the best plan? *Choose one.*

- **A.** Nothing now, and then all stages from Monday noon
- **B.** All stages now, as the rollout halts by itself
- **C.** The airport now, and the others from Monday noon
- **D.** One closed shop now, and the airport after it

**12.** The fleet view of a cold-store chain near Lyon shows this at 11:20:

```text
site    device       last message  last value
west    gateway      11:02         link good
west    rooms 1-8    11:02         all normal
north   gateway      11:19         link good
north   rooms 1-6    11:19         all normal
```

What should go to a person about the west site? *Choose one.*

- **A.** Eight findings: one for each room that is silent
- **B.** One finding: the site's link or gateway is down
- **C.** No finding yet: all the last values were normal
- **D.** One finding: the program of the room boards failed

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** Four of the six are silent from 01:00 to 04:00, and the stage needs six hours. After 20:00 there are only five hours left before the silence. From 04:00 it can pass at 10:00. (A) is the first start that is allowed. But four boards go silent after five hours, and that halts the rollout (constraint 3). (B) begins with three hours of silence. The boards can't even fetch the image. (C) would leave exactly six hours before the silence, but no stage may start then (constraint 2). *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own). Read:* [Key concepts](#key-concepts)

**2. C.** The silence from 01:00 to 04:00 is planned. A board that has missed two messages after the network came back is really missing. (A) reports the planned silence every night, and misses a single dead board. (B) is the right rule for the other eight garages. Here it reports a switch that somebody turns every night. (D) is right when the network is off for two hours. Here it still reports all 14 boards at half past three. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [The architecture](#the-architecture)

**3. C.** A-19 has the new version and missed three messages in a row. That halts the rollout, whatever the cause (constraint 3). A person can then look at it and start the stage again. (A) is right when a board only restarts and misses one message at most. Then its six hours begin again. A-19 missed three. (B) is right for a board with the new version. The restart of B-03 needs a look, but it still runs 5.1 and says nothing about 5.2. (D) forgets the three missed messages, and that A-19 has shown only 40 minutes of the six hours. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own). Read:* [Key concepts](#key-concepts)

**4. D.** Nothing falls before the filling on day 5. Then only 30 KB are left, and the present rule halts the stage below 40 (constraint 1). (A) looks for one bad machine. All 20 have the same numbers on the same days. (B) is the best sign of a slow leak. Here the memory stays at 100 KB on all three days. (C) is stricter than the present rule, but in three days no machine goes below 100 KB. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own). Read:* [Instructions](#instructions)

**5. A.** The filling on day 5 leaves 30 KB, and 8.1 comes on day 6, before the next filling. So no machine crashes, and the drinks are cold. (B) wins some memory that nobody needs, and a board refuses the version that it already runs. (C) is right when a machine could do harm. These work well for the time that is needed. (D) is the usual way back from a bad version. Here it brings the warm drinks back, for a crash that can't come before 8.1. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own). Read:* [The brick: fleet health and staged rollout](#the-brick-fleet-health-and-staged-rollout)

**6. C.** Version 8.0 runs only at the other two customers. The answer is true, and tells nothing about them. (A) leaves a customer without an answer about its own machines, and it has a right to that. (B) is the message for a customer whose machines run 8.0. The factory has none of them. (D) is true, but it tells one customer about the machines of two others (constraint 3). *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart). Read:* [The rails](#the-rails)

**7. A.** The shared schema has said bytes since 3 May, and the new firmware follows it. The twin is the side that is out of date, and boards with schema 1 still need their old check. (B) guesses the unit from the size of the number. The message names its schema, so nobody has to guess. (C) is right when the shared schema says KB, and the firmware has broken it. (D) mixes the units. An old board with a mad value of 90,000 KB would pass. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values). Read:* [The architecture](#the-architecture)

**8. A.** The two only work with the same version, so they must change in one pause. The next tray waits until both boards say that they are good. (B) is the usual way, one device first and then a day of watching. Here the line would stand still for that day. (C) has two minutes for an update that takes ten. (D) leaves the pair with different versions from one night to the next. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device). Read:* [Step 14, The rails](../step-14-a-small-line-robots-on-one-job/README.md#the-rails)

**9. B.** All four reports have the same crash time, to the second. The board crashed once, and sends the old report after each start. (A) blames the limit. One crash was counted as four, so any limit would be wrong. (C) is right when one message is stored more than once. Here the board sent the report four times, once after each start. (D) is how four reports of the same line usually look. But then each one would have its own time. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own). Read:* [The architecture](#the-architecture)

**10. B.** Every 10 minutes makes 144 x 30 x 200 = 864,000 bytes, and two missed messages take 20 minutes. Both limits hold. (A) saves bytes, but two missed messages take 30 minutes. (C) needs the fewest bytes, but a missing board is noticed after 40 minutes. (D) notices a missing board after 10 minutes, but needs 1,728,000 bytes. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own). Read:* [Key concepts](#key-concepts)

**11. C.** At the airport, somebody can open a cabinet that fails. The first stage uses the weekend, and the closed shops change when staff are there. (A) is safe, and right if no shop had staff. Here it wastes two good days of watching. (B) trusts the halt too much. It stops the next boards, but it opens no cabinet for the customers on Monday at six. (D) is quiet, but a failure there would be found by the first customer. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own). Read:* [Why this step matters](#why-this-step-matters)

**12. B.** The gateway and all eight rooms went silent in the same minute. One common cause is far more likely than eight broken boards, and one person can look for it. (A) is right when rooms go silent one by one, each at its own time. Here it says one thing eight times. (C) takes the last value for the present one. Nobody has seen these rooms for 18 minutes. (D) is right when the gateway still reports, and only the rooms are silent. Here the gateway fell silent in the same minute. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own). Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] Health from every board in the shared schema, no secrets
- [ ] A crash report captured, sent and decoded
- [ ] The fleet view per company, in Claude and ChatGPT
- [ ] A staged rollout that halted on a bad build in a twenty-board run
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-28-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)

---

[← Step 27](../step-27-locked-down-boards/README.md) · [Roadmap](../README.md#roadmap) · [Step 29 →](../step-29-ready-for-production/README.md)
