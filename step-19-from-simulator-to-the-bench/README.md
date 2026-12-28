# Step 19: From Simulator to the Bench

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 19` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The same firmware meets a second world. On the Kit track you flash a real ESP32-S3 and wire the store on the bench; on the Virtual track you run a second simulated board with a fault-injection harness for the things simulators hide (a loose wire, a brownout, a crossed pin, a stuck servo, a noisy sensor, a wrong reference file). Six bench faults must be caught before anything moves. The Pico 2 W build becomes a tested second board in CI. Every gap between simulation and reality goes in a sim-to-real log.

> 🥖 **Sunrise Bakery's ask:** Before Ledger Desk installs the board at Gulberg, Nadia wants to know it behaves on real hardware the way it did on the laptop, and what happens when Shahid knocks a wire loose.

> 🎓 **In a class?** This step is **class 19 of 30**. Open the [class 19 workspace](../docs/classes/class-19.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS's limits live on the device. Proving they hold on real hardware, and on a second chip family (the Pico 2 W's Arm cores), is what makes a board ready for whatever runs on top.

## Learn first

- [41.5 How today's tools build it: Rust on the board, C drivers, simulators on a laptop](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/todays-tools/): the laptop board, QEMU, Wokwi and the real board: what each one tests
- [44.4 Prove it works: injected faults, a second board, and evals that report honest failure](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/prove-it-works/): why a second board finds bugs a simulator hides
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure: a sim-to-real gap is a named failure
- [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/): golden sets: the reference day as the golden run on every board
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/): test it the hard way, now with hardware

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [espflash](https://docs.rs/crate/espflash/latest): flashing and monitoring the real board
- [Embassy](https://embassy.dev/): the Pico 2 W layer
- [ESP-IDF programming guide (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/): brownout detection and GPIO on the ESP32-S3
- [Wokwi docs](https://docs.wokwi.com/): Wokwi as the second simulated board, if you use it

## Why this step matters

Simulators are honest about logic and silent about physics: a servo that stalls, a supply that sags, a wire on the wrong pin. A board that has only run in a simulator hasn't met the failures a bakery will give it. Catching faults before anything moves, and writing down every place the simulator was wrong, is how firmware earns a place on a real shelf.

## The brick: the bench check and the sim-to-real log

- **What it is:** A power-on self-test that catches six bench faults before any actuator moves; the same reference-day run on the bench (or a second simulated board with injected physical faults); the Pico 2 W layer tested in CI; and `SIM-TO-REAL.md`.
- **Why a physical worker needs it:** Real hardware fails in ways simulators don't; a physical worker must notice before it acts.
- **The contract:** On boot, the board checks every sensor and actuator it can before leaving the safe state; any failed check keeps it safe and reports why; every difference between simulator and bench is logged with its fix.
- **Where it runs:** The self-test in the rules crate plus each board layer; `SIM-TO-REAL.md` in the step root; the Pico 2 W job in CI.

## What you will learn

- What simulators hide, and how to find it
- How a power-on self-test catches bench faults before anything moves
- How the same rules run on a second chip family
- How to log sim-to-real gaps so the next board is easier

## What you will build

A power-on self-test for six faults (sensor missing, sensor stuck or impossible, servo power missing, brownout during the first move, a crossed or wrong pin seen through an unexpected reading, an unapproved reference version); the reference day run on the bench (Kit) or on a second simulated board with a harness that injects those physical faults (Virtual); the Pico 2 W layer running the rules crate in CI on a simulated input set; and `SIM-TO-REAL.md`.

## Key concepts

- **Power-on self-test:** checks a board runs at boot, before leaving its safe state
- **Brownout:** a dip in supply voltage that can reset or confuse a board; the ESP32-S3 can detect it
- **Sim-to-real gap:** a way the real hardware behaves differently from the simulator
- **Second chip family:** the Pico 2 W's Arm cores, a different architecture from the ESP32-S3's Xtensa cores

## Prerequisites

- [Step 18](../step-18-ready-for-mhs/README.md) finished and tagged `step-18-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

The board refuses to leave its safe state when any of six bench faults is present and says why; the reference day holds on the bench or on the second simulated board under physical faults; the Pico 2 W runs the same rules in CI; and every sim-to-real gap is logged and fixed.

### The architecture

- `firmware/rules/src/selftest.rs`: the checks as pure logic over readings and reports (sensor present, value possible, not stuck, vent end-stop closed within a time after an open command, supply stable, reference version approved).
- Each board layer gathers the evidence: the ESP32-S3 reads its brownout status and times the vent's end-stop after an open command (a hobby servo can't report its angle); the laptop board and Wokwi get a physical-fault harness (`sim/faults/`).
- The board stays in its safe state until every check passes, reports each result to the twin, and the twin refuses commands while the self-test is failing.
- `firmware/board-pico2w/`: Embassy, the same rules crate, a test that replays the reference day's readings and checks the same decisions, run in CI.
- `SIM-TO-REAL.md`: gap, where it showed, cause, fix, test.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Kit track: low voltage only, power off while wiring, servo on its own supply with a common ground, echo divider in place; Claude asks before every flash.
- The board never leaves its safe state while a self-test check fails.
- Real keys only on the real board, provisioned at the bench; none in logs or the repo.

### Instructions

**1. Start the step.** Start a new session for step 19. Copy step 18 into `step-19-from-simulator-to-the-bench/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-19`.

```text
This is step 19 of the Physical AI Workers bootcamp. Read AGENTS.md and step-19-from-simulator-to-the-bench/README.md first. Then copy step-18-ready-for-mhs/ into step-19-from-simulator-to-the-bench/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-18 to pai-step-19; set compatibilityDate to today's date in UTC. Start step-19-from-simulator-to-the-bench/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What should the board do when one self-test check fails but the store is getting hot?** Decide what happens when, say, the humidity sensor is missing at boot on a hot day: stay fully safe, run the vent rule only, or run everything but report. The sharp question for Claude: which faults should block the vent rule, and which should only be reported? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 19 in the Decisions table of step-19-from-simulator-to-the-bench/NOTES.md. The question is: What should the board do when one self-test check fails but the store is getting hot? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the self-test as pure logic first.

```text
In firmware/rules/src/selftest.rs, write the power-on self-test as pure logic over evidence the board layer gathers: sensor present, value possible, not stuck over N samples, the vent's end-stop closed within a time after an open command (a hobby servo never reports its angle, so the end-stop is the only measured position), supply stable, reference version approved. Write cargo tests first for each of the six faults and for the partial-failure behaviour in my design call.
```

**4.** Gather the evidence on each board, and keep the board safe until it passes.

```text
In board-esp32s3, read the brownout status and time the vent's end-stop after an open command; in board-host, take the same evidence from a new physical-fault harness in sim/faults/ (missing sensor, stuck value, servo power off, brownout on first move, crossed pins, unapproved reference). Keep every actuator in its safe state until the self-test passes, report each result to the twin, and make the twin refuse commands while it fails.
```

**5.** Run the bench (Kit) or the second simulated board (Virtual).

```text
I'm on the <Kit track | Virtual track>. Kit: give me a checklist to wire the store on the bench with the power off, then ask me before you run espflash flash and monitor; run the reference day's 07:30 to 15:30 at 60x with real sensors where possible. Virtual: run the reference day on a second simulated board (Wokwi or a second board-host profile) with the physical-fault harness on. Save serial.log without secrets.
```

**6.** Cause each of the six faults and show it caught before anything moves.

```text
Walk me through causing each of the six faults one at a time (Kit: unplug the DHT22, hold the servo arm, remove the servo's battery, swap two signal wires with the power off, flash an unapproved reference version; Virtual: the harness). For each, show the log line where the self-test caught it and that no actuator left its safe state.
```

**7.** Make the Pico 2 W a tested second board.

```text
Write firmware/board-pico2w/ with Embassy (embassy-rp at the version pinned in docs/standards-and-versions.md; read its docs first), using the same rules crate. Add a host-run test that replays the reference day's readings through the rules crate built for the Pico target's logic and checks the same decisions as the ESP32-S3. Add it to CI and show the run.
```

**8.** Write the sim-to-real log.

```text
List every place the bench (or the second simulated board) behaved differently from board-host so far: timing, servo speed, sensor noise, heap, Wi-Fi reconnect times, anything. I'll write SIM-TO-REAL.md myself from your list: gap, where it showed, cause, fix, test. Then check my file for any gap without a test.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-19-from-simulator-to-the-bench. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-19-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The self-test with tests for all six faults
- `serial.log` showing each fault caught before anything moved
- The reference day on the bench or a second simulated board
- The Pico 2 W layer passing in CI
- `SIM-TO-REAL.md`

## Acceptance: tests and evals

**Tests:** `cargo test` for the self-test; the Pico 2 W job in CI. **Unsafe set:** add a command sent while the self-test is failing; refused by the twin and the board. **Cross-tenant:** unchanged suite passes. **The reference day:** holds on the bench or the second simulated board.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what was different on the bench, or what I expect to be different if I stayed on the simulator. Then ask me what I would check before I connected the power. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-19.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: The song library's flap

> A library of old songbooks in Bergen has a board that moves an air flap. At each start, the board tests itself. The flap stays in its safe state, which is open, until every test has passed. The team tried all this on a laptop first, and this week on a real board.
>
> On Friday, the flap gets a new motor and version 7 of the reference file. Version 6 would break this motor. The owner has agreed to one exception. If only the approval of a reference file is missing, the board may use a small rule of its own, which suits any motor and closes the flap in wet air.
>
> The test for a stuck sensor fails when the humidity shows the same value for 10 minutes. The simulator added a little noise to every value.
>
> **Constraints**
>
> 1. Outside, the air is wet. An open flap does no harm for up to 20 minutes. After that, the books suffer, so every start must be over by then.
> 2. At any time, also during the start, a hanging task must be noticed within 15 seconds. The watchdog is set to 10 seconds: a task that doesn't check in for that long restarts the board.
> 3. From Friday evening to Monday morning, the internet link is often down.

**1.** At the start of the real board, the stuck-sensor test often fails. The team places a second, tested sensor beside the first and logs both for a day:

```text
                              board's sensor   tested sensor
smallest step                 1 %              1 %
longest time on one value     22 minutes       24 minutes
lowest and highest value      41 % / 47 %      41 % / 47 %
```

How should this test at the start change? *Choose one.*

- **A.** It compares the two sensors, and the second one stays
- **B.** It waits for 40 minutes before it calls a value stuck
- **C.** It adds a little noise to each value before it looks
- **D.** It stays as it is, and the tested sensor replaces the first

**2.** On Saturday at 04:00, the power fails for a moment, and the board starts again. The link is down. All tests pass except one, which is still waiting: "Has the owner approved this reference file?" The board's memory shows:

```text
reference file in use               version 7, fingerprint 90d2
reference file before that          version 6, fingerprint 3b1f
last approval received by the board  version 6, fingerprint 3b1f
received                             Thursday, 15:20
stop button                          not pressed
```

What should the board do now? *Choose one.*

- **A.** Load version 6 again, and run its local rules
- **B.** Use its own small rule until the twin answers
- **C.** Run version 7 now, and ask for the approval later
- **D.** Keep the flap open until the twin answers

**3.** The real humidity sensor needs up to 12 seconds for its first value. The self-test checks in with the watchdog when it has that value. On the laptop, the value came at once. Now the board restarts again and again. What should the team change? *Choose one.*

- **A.** The watchdog's limit goes up to 14 seconds
- **B.** A timer checks in for the self-test by itself
- **C.** The watchdog's limit goes up to 30 seconds
- **D.** The watchdog starts only after the self-test

#### Case 2: Two boards for the veneer room

> Hobel und Span, a furniture workshop in Detmold, keeps thin sheets of wood in a warm, dry room. A board there runs a small fan. The rules are one Rust library without any hardware code. Each kind of board has a thin layer of its own, which reads the sensors, prepares the values and hands them to the rules.
>
> The workshop wants to use a second kind of board in a branch next year. So the team plays the same recorded readings through both boards, and compares the decisions.
>
> **Constraints**
>
> 1. The fan starts at 35.0 °C or above, on every board. The sensors are exact only to a tenth of a degree, so all values are rounded to tenths before they are used.
> 2. An alarm goes to the workshop when the fan has run for 40 minutes and the room is not cooler. The wood can take the heat for an hour.
> 3. Before each release, all tests run on a laptop in a few minutes. The real room is free for tests only once a year.

**4.** The two boards agree on all readings except one:

```text
reading 212    from the sensor   given to the rules   decision
first board    34.96             35.0                 fan on
second board   34.96             34.96                fan off
```

What should the team change? *Choose one.*

- **A.** Search the rules for something tied to one chip
- **B.** Take the rounding out of the first board's layer
- **C.** Round the value in the second board's layer too
- **D.** Let the fan start at 34.9 on the second board

**5.** With the fan on, the simulated room gets cooler after 5 minutes. The team now measures the real room, and it needs about 25. What should the team change? *Choose one.*

- **A.** The simulated room and the alarm time
- **B.** The simulated room, and nothing else
- **C.** The alarm time, and nothing else
- **D.** The place of the test: the real room only

**6.** The team keeps a log of all differences between the simulator and the real board. Each repair has a test, and all tests pass:

```text
   difference              repair                  test
1  Wi-Fi needs 40 s        wait longer each time   laptop: link comes after 40 s
2  values jump by 0.3 °C   fan stops 1 °C lower    laptop: a recorded hour
3  sensor needs 2 s first  wait before reading     laptop: no value for 2 s
4  open door cools sensor  wait 2 minutes first    real room: door open for an hour
```

Which line still needs work? *Choose one.*

- **A.** Line 3, the sensor
- **B.** Line 1, the Wi-Fi
- **C.** Line 4, the open door
- **D.** Line 2, the jumps

#### Single questions

**7.** In a print museum in Mainz, a servo opens a flap. A switch shows when the flap is fully open. The self-test gives the servo a time limit. If the switch hasn't closed by then, the test fails. The simulator needs 1 second. Ten good runs on the bench took between 4.1 and 5.6 seconds. A blocked servo gets too hot after 8 seconds. Which limit is best? *Choose one.*

- **A.** 7 seconds
- **B.** 3 seconds
- **C.** 5 seconds
- **D.** 10 seconds

**8.** An organ builder in Alkmaar has humidity rules in a Rust library. A dryer from another maker should follow the same rules. The dryer has a controller, and its maker writes the software for it in C. Nobody else may change that software, but the maker will gladly link a library into it. What should the organ builder deliver? *Choose one.*

- **A.** The Rust library, with a C header for its functions
- **B.** A list of the limits, which the dryer fetches online
- **C.** A Rust program that calls the maker's C functions
- **D.** The same rules, written again in C for this maker

**9.** A piano shop in Riga builds its first board on the bench. A servo moves a louvre. The servo has a battery pack of its own, and all grounds are joined. The board starts again and again. The team logs three starts:

```text
start   Wi-Fi          servo          result
1       on at 2.1 s    waits          power dip at 2.2 s, restart
2       on at 2.1 s    unplugged      power dip at 2.2 s, restart
3       off            moves at 5 s   no dip, runs for an hour
```

What should the team change first? *Choose one.*

- **A.** The battery pack that feeds the servo
- **B.** The USB supply and cable of the board
- **C.** The ground wire between board and servo
- **D.** The time at which the servo first moves

**10.** A museum of masks in Oaxaca tests a new board on the bench. Temperature and humidity come from two separate sensors. Somebody has crossed their wires. The room has 22 °C and 46 percent. The self-test passes with this result:

```text
                 value    allowed at start    same value for
temperature      46 °C    -10 to 60 °C        4 seconds
humidity         22 %     0 to 100 %          6 seconds
```

Which change makes the self-test catch this fault? *Choose one.*

- **A.** Check that an answer comes from each of the two sensors
- **B.** Look longer to see if one of the two values is stuck
- **C.** Allow only 5 to 40 °C at the start, as rooms here have
- **D.** Ask for a new value when the first one is a surprise

**11.** In a sculpture studio in Carrara, a worker sends the command "open the skylight to 40 degrees". It is valid for 20 seconds. The board's clock counts only from its last start, and commands are kept in working memory. The log says:

```text
10:00:00   command 88 arrives, and the skylight starts to move
10:00:05   power dip, the board restarts, skylight to its safe state
10:00:12   self-test passed
10:00:14   link to the twin is back
```

What should happen with command 88? *Choose one.*

- **A.** The board carries it out now, as 6 seconds are still left
- **B.** The board reports the restart, and the worker decides anew
- **C.** The twin sends it once more, with another 20 seconds
- **D.** The board saves such commands in flash from now on

**12.** A theatre library in Lviv waits for its first real board, which arrives next month. The rules have passed all tests on the laptop. The new code saves the stop button's state in the chip's flash and reads it at each start. The team wants to know today if this code works. It can use:

```text
laptop             the rules, and a file that plays the flash
wiring simulator   board, parts and wires; its memory is empty at each start
chip emulator      the chip's program and its flash; no sensors, no Wi-Fi
bench              everything, from next month
```

Where should the code run? *Choose one.*

- **A.** In the simulator of the wiring
- **B.** On the emulator of the chip
- **C.** On the bench, when the board is there
- **D.** On the laptop, with a file as flash

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** A good sensor can stay on one value for 24 minutes here, but the flap may stay open for only 20 (constraint 1). Two sensors can be compared at once, without a wait. (B) is right when the flap may stay open for that long. Here a start could take more than 20 minutes, and the books would suffer. (C) makes the real board look like the simulator. Then a sensor that is really stuck would pass too. (D) is right when only the board's sensor stands still for so long. The tested one does the same, so the test would fail again. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [The architecture](#the-architecture)

**2. B.** Only the approval is missing, so the agreed exception holds. Version 7 has no approval, and version 6 would break the new motor. The link may stay down until Monday (constraint 3), and the books can't wait that long under an open flap (constraint 1). (A) is right when the approved file still fits the machine. The motor was changed on Friday, and this file would break it. (C) is right when the saved approval fits version 7. It fits version 6, so nobody has said yes to the new limits. (D) is right when an open flap does no harm for days. Here the books would suffer long before Monday. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault). Read:* [Instructions](#instructions)

**3. A.** The first value can take 12 seconds, so a limit of 10 is too short. With 14, a good sensor has enough time, and a hanging task is still found within 15 (constraint 2). (B) stops the restarts. But the timer goes on when the self-test hangs, so the watchdog would never notice. (C) is right when a hanging task may go unnoticed for that long. It leaves more room, but here 15 seconds is the most. (D) is right when nothing can hang during the start. A dead sensor could hold up the self-test, and the rule covers the start too. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault). Read:* [Step 4, Key concepts](../step-04-rules-that-need-no-model/README.md#key-concepts)

**4. C.** The rules got two different numbers, because only the first board's layer rounds. All values have to be rounded to tenths, so 34.96 counts as 35.0 (constraint 1). (A) is right when both boards give the rules the same number and the decisions still differ. Here the numbers differ. (B) is right when the rules should see each value as the sensor gives it. Here that digit means nothing, and rounding is agreed. (D) changes the limit on one board only, and the limit is the same everywhere (constraint 1). *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C). Read:* [The architecture](#the-architecture)

**5. B.** The simulator is wrong about the room. The alarm comes after 40 minutes, so it already fits a room that needs 25 (constraint 2). (A) is right when the alarm comes before the room can get cooler, for example after 15 minutes. At 40, it gives no false alarm and is still early enough for the wood. (C) is right when the simulated room is as slow as the real one and only the alarm is too early. Here it is the other way round. (D) is right when the real room is free before each release. It is free once a year (constraint 3). *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [Key concepts](#key-concepts)

**6. C.** The real room is free for tests only once a year (constraint 3). So the test of line 4 can't run before each release, and a later change could break this repair unseen. (A) needs work when the laptop's sensor answers at once. Here it is silent for the same 2 seconds. (B) needs work when its laptop test has the link at once. Here the link comes as late as in real life. (D) needs work when its test uses smooth, invented values. The recorded hour holds the real jumps. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [The architecture](#the-architecture)

**7. A.** 7 seconds are more than every good run needed and less than the 8 seconds after which a blocked servo gets too hot. (B) leaves plenty of room above the simulator's 1 second. But every real run took longer than that. (C) is right when all good runs stay well below it. Here the slowest took 5.6 seconds, so good servos would fail. (D) is right when a blocked servo can take the heat for longer. This one gets too hot after 8 seconds. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state). Read:* [The architecture](#the-architecture)

**8. A.** The C program is the one that runs on the dryer, so it has to call the rules. A C header lets it do that, and there is still only one copy of the rules. (B) brings the numbers, but not the rules that use them. And the dryer gets nothing while the link is down. (C) is right when the organ builder's own board runs the dryer. Here the maker's program is in charge. (D) works on the first day. After the next change there are two sets of rules, and one of them is old. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C). Read:* [Step 3, The architecture](../step-03-actuators-with-limits/README.md#the-architecture)

**9. B.** The dip comes when the Wi-Fi starts, even with the servo unplugged. So the board's own supply is too weak for that moment. (A) is right when the dip comes as the servo moves. In start 3 the servo moves without any trouble. (C) is right when the servo shakes or doesn't follow its signal. In start 3 it does. (D) is right when the servo and the Wi-Fi together are too much. In start 2 the servo isn't even there. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs). Read:* [Key concepts](#key-concepts)

**10. C.** 46 °C is possible for the sensor, but not for this room. A range that fits the room turns the crossed wires into a failed test, and the board stays in its safe state. (A) is right when a wire is loose, because then one sensor is silent. Here both answer. (B) is right when a value never moves. These two change after a few seconds. (D) is right when a single value is wrong by chance. With crossed wires, the next one is just as wrong. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault). Read:* [What you will build](#what-you-will-build)

**11. B.** After the restart, the board no longer knows the command or its end. The room and the skylight may have changed, so the worker looks at them and decides. (A) is right when only the link was lost and the board never restarted. Here the board has lost both the command and its clock. (C) is wrong because a new lifetime makes an old decision look fresh. Nobody has looked at the room since. (D) would make an old move start by itself after each power dip. A decision made before the fault shouldn't run after it. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands). Read:* [Step 7, The rails](../step-07-devices-with-their-own-keys/README.md#the-rails)

**12. B.** The emulator runs the chip's real program, with its flash code. It has no sensors and no Wi-Fi, but this code needs neither. (A) is right when the question is about wires and sensors. It forgets its memory at each start, and this code has to find the old state there. (C) is needed later in any case, because only a real board shows a real power dip. But the team wants an answer today. (D) is right for the rules, which don't know any chip. A file can't show if the chip's own flash code works. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [Step 4, The brick: the reflexes](../step-04-rules-that-need-no-model/README.md#the-brick-the-reflexes)

</details>

## Submission checklist

- [ ] A power-on self-test catching six bench faults before anything moves
- [ ] The reference day on the bench (Kit) or a second simulated board with physical faults (Virtual)
- [ ] The Pico 2 W layer tested in CI
- [ ] `SIM-TO-REAL.md` with every gap, its fix and its test
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-19-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [Kit and costs](../docs/kit-and-costs.md)

---

[← Step 18](../step-18-ready-for-mhs/README.md) · [Roadmap](../README.md#roadmap) · [Step 20 →](../step-20-prove-it-works/README.md)
