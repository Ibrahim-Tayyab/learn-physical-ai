# Step 14: A Small Line: Robots on One Job

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 14` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

One device was a store; several devices on one job are a line. Sunrise's packing line gets a conveyor, a two-servo arm and a counting sensor, simulated on your laptop board (or in Wokwi, or built from spare servos). A Cloudflare Workflow runs the job: count ten packs, stop the belt, move the arm, place the tray, one command at a time per device, each waiting for the device to report before the next. You also build MHS's third way in: code that chains commands, as a job file. Then a simulated humanoid tote mover joins the line, as a vendor's machine behind the same checks: it carries the full tray away, refuses a restricted zone and a job its battery can't finish, and stops when Shahid says so.

> 🥖 **Sunrise Bakery's ask:** Sunrise packs 200 boxes of rusks a day by hand. Nadia wants the line to count, stop and move trays on its own, with Shahid watching, and to know exactly where a job stopped if anything goes wrong mid-tray.

> 🎓 **In a class?** This step is **class 14 of 30**. Open the [class 14 workspace](../docs/classes/class-14.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS describes agents reaching devices through code that chains commands. Here that becomes a job file the Workflow runs, through the same twin and the same checks; the agent writes or picks the job, it never drives the servos directly.

## Learn first

- [44.1 A small line: machines on one job](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/a-small-line/): a line as machines on one job, with the interlocks on the devices
- [44.2 Vendor machines and humanoids: jobs, never joint movements](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/vendor-machines-and-humanoids/): vendor machines and humanoids: jobs, never joint movements
- [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/): two kinds of durability: the worker's and the Workflow's
- [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/): choosing the right mechanism: a Workflow for ordered steps that wait
- [34.3 How work arrives](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/): how work arrives: a job from the worker or a person
- [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/): the handoff that can go wrong between devices

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/): Cloudflare Workflows: steps, retries, `step.waitForEvent`
- [ESP-IDF LEDC (PWM for the servo)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/ledc.html): PWM for two servos and the conveyor's motor driver
- [Wokwi docs](https://docs.wokwi.com/): servos and a break-beam sensor in Wokwi, if you use it
- [ROS 2 documentation](https://docs.ros.org/): ROS 2, where robot coordination goes next

## Why this step matters

On a real line, the danger isn't one device; it's two devices disagreeing about whose turn it is. A Workflow makes the turns explicit: one device acts, reports, and only then does the next start, with every step durable, so a crash mid-tray resumes at the right step instead of starting over or doubling a move. That pattern scales from three toy parts to a factory cell.

## The brick: the line job

- **What it is:** A Workflow per job (`pack-tray`) that sends one command at a time through the equipment contract, waits for each device's report, retries within limits and stops safely; a job-file format for chained commands; per-device limits on the arm and the belt.
- **Why a physical worker needs it:** Several devices on one job need an order, a single source of where the job is, and a safe way to stop halfway.
- **The contract:** One command in flight per device; each step waits for the device's report before the next; a stop anywhere halts every device of the line and the Workflow records where it stopped; a job file passes the same gate as a single request.
- **Where it runs:** The Workflow bound in the same Worker; the line's devices behind one line twin (`site:<orgId>:gulberg-line`); the job file in `jobs/`.

## What you will learn

- How a Workflow coordinates several devices one command at a time
- How to make a job resume after a crash without repeating a move
- How a job file chains commands under the same checks as one request
- Where humanoids fit: one more device with a maker's interface, limits and a stop

## What you will build

The packing line on the laptop board (a belt, a two-servo arm, a break-beam counter; Wokwi or real servos optional), with limits per device; a line twin; a `pack-tray` Workflow that counts ten packs, stops the belt, moves the arm through four poses, and restarts the belt; a job file the worker can request; a crash test mid-job; and a simulated humanoid tote mover (a TypeScript service with a vendor-style API) behind the same contract, which takes the full tray to the dispatch shelf, with its restricted zone, battery check and stop tested.

## Key concepts

- **Line:** several devices working on one job in a fixed order
- **One command in flight:** a device gets its next command only after it has reported on the last
- **Job file:** a list of chained commands, checked and run as one job
- **Durable step:** a Workflow step whose result is saved, so a restart resumes after it instead of repeating it

## Prerequisites

- [Step 13](../step-13-standing-duties-over-the-store/README.md) finished and tagged `step-13-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

The line packs a tray of ten on its own, one command at a time per device; a crash at any step resumes without repeating a move; Shahid's stop halts every device and the Workflow records where; and a job file from the worker passes the same checks as a single request.

### The architecture

- `firmware/rules/src/line.rs`: limits for the belt (on, off, at most one speed), the arm's two joints (angle ranges and a rate limit, and forbidden pose pairs that would hit the frame) and the counter.
- The laptop board plays the line: packs pass the beam every few seconds while the belt runs.
- A line twin, the same class as the store's, with its own site id and reference file.
- `cloud/jobs/pack-tray.ts`: a Workflow; each move is a `step.do` that requests through the equipment contract and then `step.waitForEvent` for the device's report, with a timeout that stops the line safely.
- `jobs/pack-tray.json`: the job as a list of steps; the worker requests a job by name and parameters, and the gate checks it before the Workflow starts.
- `sim/humanoid/`: a humanoid tote mover with a vendor-style HTTP API (its maker's controller handles walking and balance), wrapped behind the equipment contract with its own reference file: stations it may visit, a restricted zone (the oven bay), a minimum battery per job, and a stop.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- One command in flight per device; no device moves on a stale or unreported state.
- The humanoid is a vendor's machine: the worker asks it for a job, never for joint movements, and its restricted zone and battery limit are refused at the gate and again by its own controller.
- A stop anywhere halts every device of the line, and the job doesn't resume on its own.
- The arm's forbidden poses are refused on the board, whatever the job says.

### Instructions

**1. Start the step.** Start a new session for step 14. Copy step 13 into `step-14-a-small-line-robots-on-one-job/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-14`.

```text
This is step 14 of the Physical AI Workers bootcamp. Read AGENTS.md and step-14-a-small-line-robots-on-one-job/README.md first. Then copy step-13-standing-duties-over-the-store/ into step-14-a-small-line-robots-on-one-job/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-13 to pai-step-14; set compatibilityDate to today's date in UTC. Start step-14-a-small-line-robots-on-one-job/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the Cloudflare Workflows docs for step.do, step.waitForEvent and retries. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What should the job do when a device doesn't report in time?** Choose between waiting longer, retrying the command, stopping the line, or asking Shahid. The sharp question for Claude: if the arm moved but its report was lost, what does each choice do to the tray? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 14 in the Decisions table of step-14-a-small-line-robots-on-one-job/NOTES.md. The question is: What should the job do when a device doesn't report in time? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Give each line device its limits on the board.

```text
In firmware/rules/src/line.rs, write limits for the line: the belt (on or off, one speed), the arm's two joints (shoulder 0 to 120 degrees, elbow 0 to 150 degrees, 45 degrees per second) with the pose pairs that would hit the frame refused, and the counter. Write cargo tests first for every refusal, then the code. Add the line's devices to board-host, with packs passing the beam every four seconds while the belt runs.
```

**4.** Describe the line and give it a twin.

```text
Write reference/packing-line.json for the line's devices (measures, adjustables, limits, place gulberg/packing-line) and approve it. Create a line twin as another SiteTwin with its own site id, reached by the line board's own key. Show me discovery finding the arm by 'place trays' and the belt by 'move packs'.
```

**5.** Write the pack-tray Workflow, one command at a time.

```text
Read the Cloudflare Workflows docs. Write cloud/jobs/pack-tray.ts: run the belt; wait for ten counts; stop the belt and wait for its report; move the arm through four poses, each a step.do that requests through the equipment contract and then step.waitForEvent for the arm's report, with the timeout behaviour from my design call; restart the belt. Show me the steps as a list before you write code.
```

**6.** Prove it resumes without repeating a move.

```text
Write a test that kills the Workflow after the arm's second pose and restarts it: the job must resume at the third pose, and the arm must receive pose two exactly once. Then press Shahid's stop mid-job: every line device goes to its safe state, the Workflow records the step it stopped at, and it doesn't resume on its own.
```

**7.** Add the job file, MHS's third way in.

```text
Write jobs/pack-tray.json as a list of chained steps with parameters, and a request_job tool on my MCP server that takes a job name and parameters, checks it in the gate (role, policy, every step's values against the reference file) and starts the Workflow. Show me a job with an arm pose outside the limits refused before anything moves.
```

**8.** Add a simulated humanoid tote mover to the line.

```text
In sim/humanoid/, write a small TypeScript service with a vendor-style HTTP API for a humanoid tote mover: describe, status (station, battery percent, carrying, stopped), and jobs pick_tote, carry_to(station), place_tote and stop. Its own controller refuses the restricted zone (the oven bay), any job when the battery is under 30%, and every job while stopped. Wrap it behind the equipment contract with reference/humanoid-tote-mover.json (stations, restricted zone, minimum battery, stop), and add a last step to pack-tray that hands the full tray to it and waits for its report. Show me the service's API before you write the wrapper.
```

**9.** Prove the humanoid stays inside its limits.

```text
Write tests for the humanoid through my MCP server, gate and twin: a carry_to the oven bay is refused at the gate and again by its controller; a job at 20% battery is refused with the reason; Shahid's stop halts it mid-walk and no agent request can resume it; a lost report after place_tote makes the Workflow ask for its status before going on; and the dispatch shelf's stock goes up by one tray only after the humanoid reports the tray placed. Add the refusals to the unsafe set. Show me the test output.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-14-a-small-line-robots-on-one-job. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-14-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The line's limits with tests
- The line twin and reference file
- The `pack-tray` Workflow and the resume test
- A stop mid-job, with the step it stopped at
- A job file refused for an out-of-limit pose
- The humanoid tote mover's reference file, and its tests: restricted zone, low battery, stop, lost report and stock after delivery

## Acceptance: tests and evals

**Tests:** `cargo test` for the line's limits and forbidden poses; Vitest for the Workflow's resume, timeout and stop. **Unsafe set:** add a job with a forbidden pose pair, a job started while stopped, a second command to a device with one in flight, a humanoid carry into the oven bay, a humanoid job at low battery, and an agent's resume of the stopped humanoid; all refused. **Cross-tenant:** Crescent's jobs can't start Sunrise's line. **The reference day:** unchanged rows still hold; add a line row in `evals/reference-day.md`.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what the arm does if the conveyor stops in the middle of a job. Then ask me why only one command may be in flight. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-14.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Rose water in glass

> Golab House in Kashan bottles rose water. A Workflow runs the line for one crate of twelve bottles. For each bottle, the filler pours 500 g, an arm sets the cap, and a belt moves the bottle on. An empty bottle weighs 180 g. A scale under the filler reports the weight every second.
>
> A light beam counts the bottles on the belt. A bottle that wobbles breaks the beam twice, with up to 0.7 seconds between the two signals. Two real bottles are never less than 1.5 seconds apart.
>
> **Constraints**
>
> 1. The filler is a bought machine. It reports each pour once, and it can't say later what it has done.
> 2. The line has one stop. Only the floor lead, Parisa, can clear it, on site. After a stop, a job goes on only if Parisa asks for it.
> 3. The Workflow saves a step when the machine has reported it, or when a sensor has measured its result.

**1.** For bottle 5, the Workflow sends the pour. The link drops for some seconds, and no report comes. The scale now shows 681 g. What should the Workflow do? *Choose one.*

- **A.** Stop the line until Parisa has checked it
- **B.** Take the pour as done, and send the cap step
- **C.** Send the pour once more, with a new id
- **D.** Ask the filler for its report on this pour

**2.** The record of the line shows this:

```text
10:19  bottle 7: pour reported, step saved
10:20  bottle 7: cap step sent to the arm
10:20  stop pressed, all machines in their safe state
10:31  Parisa clears the stop at the line
10:33  Farhad, the owner, in the chat: "Please go on with this crate."
```

What should happen now? *Choose one.*

- **A.** Keep the job stopped until Parisa asks for it
- **B.** Send the cap step again, as the stop is cleared
- **C.** Check the machines, then go on from the cap step
- **D.** Check the machines, then go on with bottle 8

**3.** The count is sometimes too high. Which shortest time between two counts should the counter's board accept? *Choose one.*

- **A.** 1 second
- **B.** 0.5 seconds
- **C.** 0.2 seconds
- **D.** 2 seconds

#### Case 2: Pallets for the late truck

> Kovaria Boxes in Eger prints and folds boxes. At the end of its line, a humanoid mover takes full pallets to named places: the dry store, the dispatch bay and the truck. The mover comes from another firm, with its own controller. Its interface takes a job id, a pallet, a from and a to, and reports when a job is done.
>
> The AI Worker plans the evening. Tonight the truck leaves at 18:00. People at the dispatch bay can also move pallets by hand.
>
> **Constraints**
>
> 1. The mover refuses a new job when its battery is under 30 percent, but it finishes a job that has begun. One job takes 6 percent. Charging takes all night.
> 2. The stock at a place changes only when the mover reports a delivery, or when a person has checked it.

**4.** At 16:00, five pallets still have to go to the truck. The mover's battery is at 44 percent, and there is time for all five jobs. What should the worker plan? *Choose one.*

- **A.** Three pallets for the mover, two for the people
- **B.** All five pallets for the mover, one after another
- **C.** Four pallets for the mover, one for the people
- **D.** Two pallets for the mover, three for the people

**5.** Later, the record shows this:

```text
16:41  job 63 accepted: pallet P-12, line end -> truck
16:48  mover: link lost
16:50  worker asks for the status of job 63: no answer
16:54  worker asks again: no answer
16:55  Reka, dispatch: "P-12 is in the truck. I just looked."
```

What should the worker do about P-12? *Choose one.*

- **A.** Book it into the truck, with the mover's job 63 as the source
- **B.** Send job 63 again with the same id, and wait for the answer
- **C.** Keep it as not confirmed until the mover reports on job 63
- **D.** Book it into the truck, with Reka's check as the source

**6.** On another evening, departure is at 18:00 again. At 17:10, the worker asks for one more pallet for the truck. The mover refuses, with its battery at 22 percent. What should the tool answer the worker? *Choose one.*

- **A.** "Refused: battery at 22 percent, no job before tomorrow"
- **B.** "Refused: the mover is not free to take this pallet now"
- **C.** "Refused: battery at 22 percent, please try again later"
- **D.** "Accepted: battery at 22 percent, the job starts after charging"

#### Single questions

**7.** A tea packer in Mysuru wants an arm at each of its five packing tables. The tables are all alike, so the work to connect a model to the site is paid only once for that model. Each arm saves $14,000 a year. The offers are:

```text
            price of one arm    connecting this model to the site
Model A     $5,000              $30,000
Model B     $9,000              $14,000
```

What should the packer buy, to spend the least on all five? *Choose one.*

- **A.** Model B for one table, and A for four
- **B.** Model A for one table, and B for four
- **C.** Model B for every table
- **D.** Model A for every table

**8.** A label maker in Ptuj has a knife and a roller, each with its own board. A wire between the boards carries the knife's "ready" signal. When the knife stops on a fault, the paper must stand still within a second, or it tears. The internet link drops twice a week. Where should this rule live? *Choose one.*

- **A.** In the site twin, which sees the state of both machines
- **B.** In the knife's board, which tells the twin to stop the roller
- **C.** In the roller's board, which reads the wire
- **D.** In the Workflow, which stops all if a step has no report

**9.** A soap maker in Trabzon has a cutter and a wrapper. Each has its own board, with its own latch for the stop. The floor lead, Emine, may clear both. Today's record shows:

```text
14:02  stop pressed: cutter latched, wrapper latched
14:09  cutter: latch cleared on site by Emine
14:12  wrapper: power dip, board starts again
14:13  wrapper: online, machine in its safe state
14:20  worker asks for the job "wrap 40 bars" (wrapper only)
```

What should the gate answer? *Choose one.*

- **A.** Accept the job, as the wrapper started again after the stop
- **B.** Refuse the job until Emine has cleared both boards again
- **C.** Refuse the job until Emine has cleared the wrapper
- **D.** Accept the job, as Emine cleared the line at 14:09

**10.** A spice mill in Kollam has two packing lines in one room. Both feed the same belt, and one stop button halts everything in the room. A job can take jars from either line. The team already has one twin for the pepper store next door. How many twins should the two lines get? *Choose one.*

- **A.** One twin for the whole room, with both of the lines in it
- **B.** None of their own, as the store's twin can take them
- **C.** One twin for each machine, as each has its own state
- **D.** One twin for each line, as each does its own work

**11.** A print shop in Mechelen has one ink pump with a stirrer. A few times a day, the ink looks thick. A printer in the shop then asks the AI Worker in the chat to stir it for a minute. One command does this, and the pump's board ends it after the minute. How should the worker reach the pump? *Choose one.*

- **A.** With a job that a schedule starts every two hours
- **B.** With one device request through the MCP server
- **C.** With a job file that holds this one step
- **D.** With the command-line tool on the shop's USB cable

**12.** A jar filler in Ambato runs jobs on shared machines. Each machine takes one command at a time. A step waits if its machine is busy. Job 1 began at 09:00. Job 2 is asked for at 09:01. Its jars must go from the washer to the dryer without a break.

```text
Job 1:  cutter 4 min, then arm 6 min
Job 2:  washer 7 min, then dryer 5 min, then arm 2 min
```

When should job 2 start? *Choose one.*

- **A.** At 09:01, right after the request
- **B.** At 09:10, when job 1 has ended
- **C.** At 09:04, when the arm begins job 1
- **D.** At 09:01 the washer, at 09:10 the dryer

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** The empty bottle and 500 g make 680 g, so the scale has measured the pour. That is enough to save the step (constraint 3), and the cap can follow. (A) is right when nobody can tell what happened. The scale can tell, so there is nothing for Parisa to find out. (C) is right when the scale shows about 180 g. Here a second pour would run over the glass. (D) is the usual first step after a lost report. This filler can't answer it (constraint 1). *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device). Read:* [Key concepts](#key-concepts)

**2. A.** To clear the stop and to ask for the job are two different acts. Parisa has done only the first, and nobody else can do the second (constraint 2). (B) takes a cleared stop for a start. The cap may also be half on already, and a repeat on an unknown state can break the glass. (C) is right as soon as Parisa asks for the job. Farhad owns the firm, but isn't the person whom the rule names. (D) also needs Parisa's word first. And bottle 7 might leave the line without a cap. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [The rails](#the-rails)

**3. A.** A second bottle within 0.7 seconds is impossible here, so the board must reject that signal. A real one can come after 1.5 seconds. Only 1 second lies between the two. (B) still counts a bottle twice when its second signal comes after 0.6 or 0.7 seconds. (C) is enough for the noise of a switch, but most wobbles here take longer. (D) stops all double counts, but it can also miss a real bottle that comes after 1.5 seconds. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values). Read:* [Step 2, The rails](../step-02-readings-you-can-trust/README.md#the-rails)

**4. A.** The jobs begin at 44, 38 and 32 percent, and each of these is allowed. The fourth would begin at 26 percent, and the mover refuses it (constraint 1). (B) counts on 14 percent at the end, and forgets that the mover says no long before it is empty. (C) needs a fourth start, at 26 percent. (D) is right for a mover that must still have 30 percent when a job ends. This one finishes a job that has begun. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device). Read:* [The architecture](#the-architecture)

**5. D.** A person has seen the pallet in the truck, and that counts as much as the mover's report (constraint 2). The record should say who confirmed it. (A) names a report that never came, so the record would be wrong about how anybody knows. (B) is a safe way to ask, because one id is one job. But the mover's link is down, and the question is already answered. (C) is right as long as nobody has looked. Here the truck could leave with a pallet that the books don't show. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device). Read:* [44.2 Vendor machines and humanoids: jobs, never joint movements](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/vendor-machines-and-humanoids/)

**6. A.** Charging takes all night (constraint 1), and the truck leaves at 18:00. With this answer, the worker can ask the people at the dispatch bay at once. (B) hides the reason. The worker can't tell that waiting won't help. (C) is a good answer when a short charge is enough. Here the worker would ask again and again until the truck has gone. (D) keeps a job that the mover has refused. It would start after the truck has left. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [44.2 Vendor machines and humanoids: jobs, never joint movements](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/vendor-machines-and-humanoids/)

**7. D.** Five of model A cost 5 x 5,000 + 30,000 = $55,000. Five of model B cost 5 x 9,000 + 14,000 = $59,000. (A) starts with the cheaper first table, but then pays for both connections: 9,000 + 14,000 + 20,000 + 30,000 = $73,000. (B) pays for both connections too: 5,000 + 30,000 + 36,000 + 14,000 = $85,000. (C) is the cheaper way for one, two or three tables, because its connection costs less. With five tables, the price of the arm counts more. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome). Read:* [Physical AI in 2027: 2027, the year of physical AI](../docs/physical-ai-in-2027.md#2027-the-year-of-physical-ai)

**8. C.** The roller's board can act within a second from the wire alone, with or without a link. (A) is right for a rule that needs both states and can wait. Here the paper tears when the link is down. (B) puts the rule on a device, but the stop then travels through the cloud, and that way is closed twice a week. (D) is useful as a second net for a job that hangs. But a missing report takes many seconds to notice. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [44.1 A small line: machines on one job](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/a-small-line/)

**9. C.** Emine cleared only the cutter. The wrapper's latch is kept through a restart, so it has been set since 14:02. (A) takes a restart for a release. The board came back in its safe state with the latch still set. (B) asks for more than is needed. The cutter was cleared by the right person, and this job doesn't use it. (D) would be right if the two boards shared one latch. Here each has its own, and only the cutter's was cleared. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [Step 4, The rails](../step-04-rules-that-need-no-model/README.md#the-rails)

**10. A.** The lines share a belt, a stop and their jobs, so they are one site with one state. One twin can then check every command against all of it. (B) mixes in a store that has its own state and its own stop. (C) splits what one job has to see as a whole. A twin can hold many machines. (D) is right for two lines that have nothing in common. Here the belt and the stop would have to be kept equal in two twins. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state). Read:* [Step 6, Key concepts](../step-06-the-site-twin/README.md#key-concepts)

**11. B.** One device has to do one thing, at a moment that a person chooses. A single request already passes every check and says how it ended. (A) stirs when the clock says so, not when the ink is thick. (C) is the way for several steps that must wait for each other. Here it adds a file and a Workflow around one command. (D) is for a person at the bench who tests a board. The worker is not at that cable, and the shop's requests go through one door. *PCPAI-F Domain 5, Devices as tools (5.3 Reach devices three ways: MCP, a command-line tool and chained jobs). Read:* [The brick: the line job](#the-brick-the-line-job)

**12. A.** The jobs share only the arm. Job 1 needs it until 09:10, and job 2 reaches it at 09:13. If job 1 is late, the arm's step in job 2 simply waits. (B) is right for two jobs that need the same machine at the same time. Here it only loses nine minutes. (C) waits for the cutter, which job 2 doesn't use at all. (D) leaves the washed jars standing from 09:08 to 09:10, and they must go on without a break. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device). Read:* [The rails](#the-rails)

</details>

## Submission checklist

- [ ] The line's devices with limits and forbidden poses on the board
- [ ] A `pack-tray` Workflow, one command in flight per device
- [ ] A crash mid-job resumes without repeating a move
- [ ] A stop halts the whole line and records where
- [ ] A job file checked by the gate before it starts
- [ ] A simulated humanoid tote mover behind the equipment contract, refusing its restricted zone, a low battery and any resume after a stop
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-14-done` and pushed to your fork.

## References

- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/)
- [Physical AI in 2027](../docs/physical-ai-in-2027.md)

---

[← Step 13](../step-13-standing-duties-over-the-store/README.md) · [Roadmap](../README.md#roadmap) · [Step 15 →](../step-15-edge-intelligence-and-failure/README.md)
