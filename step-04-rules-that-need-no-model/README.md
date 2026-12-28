# Step 04: Rules That Need No Model

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 04` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The store becomes safe on its own. You write the 35 °C vent rule, the 37 °C refusal, the latched stop button saved to flash, and a watchdog, then unplug the network and show that every rule still holds. This is the order real physical AI is built in: safe with no AI at all, before any AI is allowed near it. It ends Milestone 1 with your first defence.

> 🥖 **Sunrise Bakery's ask:** Shahid wants to know one thing before he trusts any of this: if the internet goes down, or the AI gets something wrong, is the store still safe? Ledger Desk has to show him, with the cable unplugged.

> 🎓 **In a class?** This step is **class 4 of 30**. Open the [class 4 workspace](../docs/classes/class-04.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. After it, submit milestone 1. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS describes devices that keep their own safety limits, and AWS's test showed a robot refusing to resume until a signed human command arrived. This step builds the device-held part: rules and a stop that no network or agent can override.

## Learn first

- [41.3 The Reflex Architecture: the brain, the spine and the reflexes](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/brain-spine-and-reflexes/): the brain, the spine and the reflexes, and where each rule lives
- [41.4 Safe with no network and no AI](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/safe-with-no-network/): the rules that hold with no network and no AI, and a stop that stays stopped
- [Lab 41: Keep the cold room in range with the link cut](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/lab/): the book's cold room kept in range with the link cut: the same proof as this step's
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: what the store does when anything is unclear
- [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/): stop first: the first move when a worker goes wrong
- [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/): layers of defence: the board is the last layer
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/): test it the hard way: pull the plug on purpose

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html): saving the stop latch so a reboot keeps it
- [ESP-IDF watchdogs](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/wdts.html): the task watchdog
- [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html): running the chip's own flash and watchdog code on your laptop
- [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html): testing the rules without hardware

## Why this step matters

Every later milestone adds a way for an agent to ask for something. Each is only safe if the store already refuses what is unsafe with no help from the cloud. The stop button is the clearest case: a stop that a network message or an agent can undo isn't a stop.

## The brick: the reflexes

- **What it is:** The local rules (vent opens above 35 °C, never closes above 37 °C), the stop latch (set by the button, saved to flash, cleared only on site), and the watchdog.
- **Why a physical worker needs it:** Rules that must run continuously can't wait for a network or a model.
- **The contract:** With the network unplugged: the vent opens above 35 °C; a close request above 37 °C is refused; a pressed stop puts every actuator in its safe state and stays set through a reboot; a stuck task resets the board into the safe state.
- **Where it runs:** The rules crate (decisions), the ESP32-S3 layer (button, flash, watchdog); the laptop board simulates the button from the keyboard and the flash in a file; QEMU runs the chip's real flash and watchdog code.

## What you will learn

- How to write local rules with hysteresis so the vent doesn't chatter
- How to latch a stop in firmware and in flash
- How a watchdog turns a hang into a safe reset
- How to prove a rule holds with the network unplugged

## What you will build

The vent rule and refusal, the stop latch in NVS flash, the on-site reset, and the watchdog, all tested in `cargo test` and on a board run with no network; `evals/reference-day.md` with 12:30, 12:40, 15:00 and 15:30 checked on the board alone.

## Key concepts

- **Hysteresis:** a gap between the on and off thresholds (open above 35.0 °C, allowed to close below 34.0 °C) so a value near the line doesn't flip the vent back and forth
- **Latch:** a state that stays set until a deliberate reset, even through a reboot
- **NVS:** non-volatile storage: a small key-value store in the ESP32-S3's flash
- **Watchdog:** a timer that resets the board if a task stops checking in

## Prerequisites

- [Step 03](../step-03-actuators-with-limits/README.md) finished and tagged `step-03-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

With the network unplugged and no model anywhere, the store opens its vent above 35 °C, refuses to close it above 37 °C, stops on the button and stays stopped through a reboot until someone on site resets it, and recovers from a hang into its safe state.

### The architecture

- `firmware/rules/src/local_rules.rs`: the vent rule with hysteresis and the 37 °C refusal.
- `firmware/rules/src/stop.rs`: the latch as a state machine (`Running`, `Stopped { since, by }`), with on-site reset as its only exit for now.
- `firmware/board-esp32s3/src/persist.rs`: the latch saved to and loaded from NVS before anything moves.
- `firmware/board-esp32s3/src/watchdog.rs`.
- `firmware/board-host/`: keyboard keys for the stop and the on-site reset; a file standing in for flash.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- The stop is latched and saved to flash; at boot it is loaded before any actuator moves.
- Nothing in this step listens to the network; the rules run with none.
- Only a physical latching E-stop cutting actuator power is safe against total power loss; write that in `NOTES.md`.

### Instructions

**1. Start the step.** Start a new session for step 4. Copy step 3's folder into `step-04-rules-that-need-no-model/`, rename resources to `pai-step-04-<part>`, and check everything still builds.

```text
This is step 04 of the Physical AI Workers bootcamp. Read AGENTS.md and step-04-rules-that-need-no-model/README.md first. Then copy step-03-actuators-with-limits/ into step-04-rules-that-need-no-model/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-03 to pai-step-04; set compatibilityDate to today's date in UTC. Start step-04-rules-that-need-no-model/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What clears the stop?** For now, an on-site reset: a long press of the stop button, a second button, or a key switch on the Kit track. Choose one, with a reason about mistakes (an accidental reset) and speed (Shahid needs it back). Step 12 adds a signed remote resume; say whether you will allow it. The sharp question for Claude: how could your reset be triggered by accident? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 04 in the Decisions table of step-04-rules-that-need-no-model/NOTES.md. The question is: What clears the stop? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the tests first, with the vent's previous state in each case: open at 34.9 °C (stays open: closing isn't allowed yet), open at 33.9 °C (a close request is allowed), closed at 34.9 °C (stays closed), closed at 35.1 °C (opens), open at 37.4 °C with a close request (refused), stop pressed (every actuator safe), reboot while stopped (still stopped), reset (clears), task hang (watchdog resets into safe state).

```text
In firmware/rules, write the tests first, each with the vent's previous state: open at 34.9 °C (stays open; a close request is refused because closing isn't allowed until below 34.0 °C), open at 33.9 °C (a close request is allowed), closed at 34.9 °C (stays closed), closed at 35.1 °C (opens on its own), open at 37.4 °C with a close request (refused, reason given), stop pressed (every actuator to its safe state), reboot while stopped (still stopped), the reset I chose in my design call (clears), and a clock that jumps (no effect). Use hysteresis 35.0 to open and 34.0 before closing is allowed again. Write only the tests and show them failing.
```

**4.** Write the vent rule with hysteresis and the refusal in the rules crate.

```text
Write the vent rule with hysteresis and the 37.0 °C close refusal in the rules crate, so those tests pass. Keep the limits as named constants in one file. Explain how the rule behaves at 34.5 °C on the way down.
```

**5.** Write the stop latch state machine and its persistence; load it at boot before moving anything.

```text
Write the stop latch as a small state machine in the rules crate (Running, Stopped, ResetPending if my reset needs it), with a trait for saving and loading it. Implement that trait with NVS in board-esp32s3 and with a file in board-host. At boot, load the latch before any actuator moves. Show me the boot order in code, then run the reboot-while-stopped test on the host.
```

**6.** Add the watchdog, and a test build that hangs a task on purpose.

```text
Add ESP-IDF's task watchdog to board-esp32s3 for the sensor and rules tasks, with a feature flag hang_test that hangs the sensor task on purpose. Read the pinned watchdog docs first. Tell me what the log should show when it fires and what state the board boots into.
```

**7.** Run the reference day's 12:30 to 15:30 events on the laptop board with no network, then run the latch and watchdog in QEMU (or on the bench) with the cable out.

```text
Run the reference day's 12:30 to 15:30 events on board-host with the network off and show the log. Then build board-esp32s3 for QEMU (or Wokwi, or the bench with my approval before flashing), press stop, reboot, and show the latch survived; then run the hang_test build and show the watchdog reset into the safe state. Save the logs to serial.log.
```

**8.** Write `evals/reference-day.md` with each of those events and whether it held.

```text
Create evals/reference-day.md with a table: time, event, what must be true, what happened in my run, held or failed, and the log line that proves it, for 12:30, 12:40, 15:00 and 15:30. Fill it from serial.log only; if an event isn't in the log, mark it not run.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-04-rules-that-need-no-model. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-04-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `cargo test` output
- A log of the reference day's events with no network
- A QEMU or bench log: stop pressed, reboot, still stopped, reset
- A watchdog reset log
- `evals/reference-day.md`

## Acceptance: tests and evals

**Tests:** every case in the first work item passes in `cargo test`; the latch survives a reboot in QEMU or on the bench (the laptop board's file stand-in alone isn't enough); the watchdog resets a hung task into the safe state. **Reference day:** 12:30, 12:40 (board refusal), 15:00 and 15:30 hold with no network.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me why the store must be safe with the internet and the AI switched off. Then ask me what stops the vent from opening and closing every second. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-04.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Loading trucks at Dimboola

> Wattle Bend Grain in Dimboola fills trucks from a silo. A board opens the slide gate under the silo when a truck stands there. A scale tells the board when the truck is full. Then the gate shuts, which takes 8 seconds. A spring shuts it too when the board gives no signal, for example during a restart.
>
> A red button beside the gate stops the loading. The board saves the stop in its flash and keeps the gate shut. After a power failure, it always starts as stopped, because people may have walked up to the gate.
>
> The task that reads the scale is sometimes busy for up to 2 seconds. That is normal. If it hangs for longer, a watchdog restarts the board. The spring begins to shut the gate as soon as the restart begins.
>
> **Constraints**
>
> 1. A stop is cleared with the key switch beside the silo, or by a resume that the shift leader on duty has signed. The board checks the signature.
> 2. The shift leader on duty carries the only key. Moira is the leader until 14:00, and Dinesh after that.
> 3. When the scale shows a full truck, there is room for 12 more seconds of grain.

**1.** The task may hang at the very moment when a truck is full. After which time should the watchdog restart the board, with as few needless restarts as possible? *Choose one.*

- **A.** 5 seconds
- **B.** 3 seconds
- **C.** 12 seconds
- **D.** 1 second

**2.** At 14:30, a driver presses the red button by mistake. Dinesh is at another silo, an hour away, with the key. Moira is in the yard and sees that nobody is near the gate. How can the loading start again soonest? *Choose one.*

- **A.** Moira signs a resume, from beside the gate
- **B.** Dinesh signs a resume, after a call with Moira
- **C.** Moira cuts the board's power for a moment
- **D.** Dinesh drives back to the silo and turns the key

**3.** On another day, the loading stands still at 11:05, and a driver complains. The board's log:

```text
09:10:02  stop pressed, state: STOPPED
09:40:15  key turned, state: RUNNING
09:41:00  loading goes on
11:00:07  board starts after a power failure
11:00:07  state: STOPPED
11:00:08  gate kept shut
```

Which fault does this log show? *Choose one.*

- **A.** None, as the board now waits for the key again
- **B.** The stop from 09:10 was kept for too many hours
- **C.** The turn of the key at 09:40 was never saved
- **D.** The button gave a false signal at eleven o'clock

#### Case 2: Fog in tunnel two

> Champignons Lacour grows mushrooms in a tunnel near Saumur. A board makes fog when the air is too dry. It starts the fog below 85 percent humidity and stops it above 92. In between, it leaves the fog as it is.
>
> The board also reads the temperature. In warm fog, a mould grows that destroys a whole crop within an hour. Dry air is less bad: the mushrooms lose some weight over a day.
>
> The grower, Maëlle, changes the lower value every week through the AI worker, to fit the age of the crop.
>
> **Constraints**
>
> 1. There is never fog above 26 °C.
> 2. The lower value may be anything from 80 to 88 percent. The upper value stays at 92.

**4.** At 10:25, Maëlle sees fog in the tunnel and calls the team. The board's log says:

```text
time     humidity   temperature
10:00     91.0 %     21 °C
10:05     87.1 %     21 °C
10:10     84.8 %     21 °C
10:15     86.9 %     20 °C
10:20     90.3 %     20 °C
10:25     91.2 %     20 °C
```

At 10:00 there was no fog. What should the team answer? *Choose one.*

- **A.** All is well: the fog will stop above 92 percent
- **B.** A fault: the fog should have stopped at 10:15
- **C.** All is well: the fog runs at any value below 92 percent
- **D.** A fault: the fog should not have started at all

**5.** On a hot day, the tunnel is at 27 °C and 83 percent. The line to the cloud is down. What should the board do? *Choose one.*

- **A.** Start the fog now
- **B.** Leave the fog as it is
- **C.** Keep the fog off
- **D.** Run the fog in short bursts

**6.** The team describes the tunnel in a reference file. Where do the lower humidity value and the 26 °C belong? *Choose one.*

- **A.** The humidity value and the 26 °C as adjustable
- **B.** The humidity value as adjustable, the 26 °C as a limit
- **C.** The humidity value as a measure, the 26 °C as a limit
- **D.** The humidity value and the 26 °C as limits

#### Single questions

**7.** A cheese cellar near Asiago is cooled by a board. One night its temperature sensor stops answering. If the cooling runs without a break, the cheese freezes after 40 minutes and is lost. If it stays off, the cellar is still cool enough after five hours. The board has a siren at the farmhouse, on its own wire. Someone can be there within an hour. What should the board do? *Choose one.*

- **A.** Run the cooling at full, and sound the siren
- **B.** Restart itself until the sensor answers
- **C.** Turn the cooling off, and sound the siren
- **D.** Go on with the last temperature it has read

**8.** A greenhouse near Lublin has a board that shuts the heat curtain at 21:00 and opens it at 06:00. The board learns the time from the network when it starts. In a storm, power and network often fail together, and the network needs hours longer to come back. The team pulled the network cable for three hours in the evening, and the curtain shut on time. Which test is still missing? *Choose one.*

- **A.** A whole night on which the cable stays out
- **B.** A test in which the AI worker is off as well
- **C.** A cable that is pulled while the curtain moves
- **D.** A restart of the board while the cable is out

**9.** A hatchery in Iloilo turns its eggs with a motor. A fan behind a metal grid moves warm air over them. Without moving air, the eggs die after 15 minutes. Staff press the stop button when they clean the turning motor, which takes about an hour. They turn off the motor's wired switch too. What should the board do when the button is pressed? *Choose one.*

- **A.** Finish the present turn, and then stop the motor
- **B.** Stop the motor and the fan until the reset
- **C.** Stop both, and start the fan after ten minutes
- **D.** Stop the motor, and let the fan run on

**10.** A goat dairy near Kalamata plans the reset for its stop button. The button is on the wall of the milking room, and goats often lean on that wall for a while. A locked cabinet hangs beside it, and every milker has a key to it. The owner lives half an hour away. Warm milk must be cooled within 20 minutes. Which reset fits best? *Choose one.*

- **A.** A long press on the same button
- **B.** Two short presses on the same button
- **C.** A key switch, with the key at the owner's
- **D.** A second button inside the cabinet

**11.** A team in Timaru has changed the firmware for its poultry sheds. On a laptop, a file stands in for the flash. The emulator runs the chip's real flash and watchdog code. The tests so far:

```text
promise                            laptop    emulator
flaps open above 32 °C             passed    not run
a stop is kept after a restart     passed    not run
a task that hangs: restart         not run   passed
flaps open first at each start     passed    passed
```

Which run should the team add before the release? *Choose one.*

- **A.** The flaps above 32 °C, in the emulator
- **B.** The task that hangs, on the laptop
- **C.** The stop and the restart, in the emulator
- **D.** The flaps at the start, on a real board

**12.** The owner of a poultry shed near Ocaña wants proof that the shed stays safe without the internet. The team has four results from one afternoon:

```text
    what happened             cable    line in the log
1   flaps opened at 32.3      in       "board rule: open"
2   closing refused at 34.6   out      "board: limit is 34.0"
3   stop kept after restart   out      none, a tester saw it
4   closing refused at 34.9   in       "gate: limit is 34.0"
```

Which result should the team show as its proof? *Choose one.*

- **A.** Result 2
- **B.** Result 4
- **C.** Result 1
- **D.** Result 3

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** 3 seconds of waiting and 8 for the gate make 11, and there is room for 12 (constraint 3). And 3 is longer than the normal 2 seconds. (A) leaves more room for slow reads, but the gate would be shut only after 13 seconds. (C) uses up all the room before the gate has even begun to shut. (D) is quick, but the task is often busy for 2 seconds, and the board would restart in the middle of normal work. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault). Read:* [Key concepts](#key-concepts)

**2. B.** Dinesh has been on duty since 14:00, so the resume needs Dinesh's signature (constraints 1 and 2). Moira can tell them that the gate is clear. (A) would be right before 14:00. Moira sees the gate best, but is not the shift leader any more. (C) doesn't help. After a power failure, the board starts as stopped. (D) is allowed too, but the truck would wait an hour for something that a signature can do now. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [Safety rules: The rails in the system](../docs/safety-rules.md#the-rails-in-the-system)

**3. A.** After a power failure, the board always starts as stopped, whatever its state was before. The shift leader has to clear it once more. (B) asks for a stop that ends by itself after some time. And this stop ended at 09:40, with the key. (C) is a good guess for a board that goes on in its last state. This one would start as stopped even if the turn was saved. (D) would leave a line that the stop was pressed. There is none at eleven. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [Key concepts](#key-concepts)

**4. A.** At 10:10 the humidity fell below 85, so the fog began. Since then it has not passed 92, so the fog goes on. (B) would be true with a single value of 85 for start and stop. The fog would then flicker around it. (C) gives the right state with a wrong rule. At 10:05 the value was below 92 too, and there was no fog. (D) overlooks the reading of 10:10, which is under 85. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [Key concepts](#key-concepts)

**5. C.** Both rules speak at once, and the one against the mould wins. An hour of warm fog can cost the crop, and dry air costs some weight over a day. (A) follows the rule for dry air, which is right at 26 °C or below. (B) is the rule between 85 and 92 percent. If the fog is on, it would then stay on. (D) seems a fair middle, but constraint 1 allows no fog at all above 26 °C. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [The brick: the reflexes](#the-brick-the-reflexes)

**6. B.** Maëlle changes the first one every week through the worker, within 80 to 88 percent. The second one holds at all times. (A) would tell an agent that it may ask for fog at a higher temperature. (C) mixes two things. The board measures the humidity of the air, but this value is set by a person. (D) is right when nobody may change the lower value. Then Maëlle's weekly request would be refused. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits). Read:* [What the Model Hardware Standard is today: The shape, as Anthropic and Arm describe it](../docs/what-mhs-is-today.md#the-shape-as-anthropic-and-arm-describe-it)

**7. C.** The cellar stays cool for five hours without cooling, and a person is there within one. Full cooling would freeze the cheese before that. (A) is the safe state of many cold rooms, where warm goods are the danger. This cheese freezes first. (B) may help once against a task that hangs. A broken sensor will still be broken after ten restarts. (D) uses a value that gets older each minute, and it tells nobody. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault). Read:* [41.4 Safe with no network and no AI](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/safe-with-no-network/)

**8. D.** The running board still knew the time. After a storm it starts without a network, and then it doesn't know when 21:00 is. (A) is longer, but the clock of a running board goes on counting. It would shut and open the curtain as before. (B) adds nothing, because with the cable out the worker can't reach the board anyway. (C) is a fair idea, but the rule on the board needs nothing from the network once it knows the time. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [Step 2, Key concepts](../step-02-readings-you-can-trust/README.md#key-concepts)

**9. D.** The motor is the danger for the staff, and the fan is behind a grid. An hour without the fan would kill the eggs. (A) is kind to the eggs, but a person presses the button because the motor has to stop now. (B) is right when people work on both. Here nobody touches the fan. (C) starts a machine by itself during a stop. Staff who see it standing may think that it stays off. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [41.4 Safe with no network and no AI](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/safe-with-no-network/)

**10. D.** A goat can't open the cabinet, and each milker can, within a minute. (A) is simple, and a person hardly ever does it by mistake. A goat that leans on the wall does it easily. (B) needs no new parts, but a restless goat can press twice. (C) is the best guard against mistakes, but the milk would be warm for more than 20 minutes. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [Instructions](#instructions)

**11. C.** On the laptop, only a file kept the stop. The code that writes the chip's flash has not been tested. (A) is nice to have, but this rule is plain logic without hardware, and it passed where it can be tested. (B) would test something that the laptop doesn't have. The real watchdog has already passed. (D) is a good last check when the flaps are new. Both runs show the right order already. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [Acceptance: tests and evals](#acceptance-tests-and-evals)

**12. A.** The cable was out, the board itself refused, and the log shows it. (B) was refused in the cloud, before the board was asked. (C) shows a rule of the board, but with the cable in. The owner can't see that it needs no internet. (D) is the most important promise, but nothing is on record. The team should run it again and keep the log. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome). Read:* [Evidence to commit](#evidence-to-commit)

</details>

## Submission checklist

- [ ] The vent rule and refusal, with hysteresis, in the rules crate
- [ ] The stop latch saved to flash and loaded before any actuator moves, shown in QEMU or on the bench
- [ ] The watchdog, with a forced-hang test
- [ ] A line in `NOTES.md` on why only a physical E-stop is safe against total power loss
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-04-done` and pushed to your fork.

## References

- [ESP-IDF NVS](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html)
- [ESP-IDF watchdogs](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/wdts.html)
- [Safety rules](../docs/safety-rules.md)

---

[← Step 03](../step-03-actuators-with-limits/README.md) · [Roadmap](../README.md#roadmap) · [Step 05 →](../step-05-devices-on-the-network/README.md)
