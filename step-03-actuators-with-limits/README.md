# Step 03: Actuators with Limits

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 03` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The board starts to act, within limits. The vent servo, the status light and the buzzer get limits in firmware: angle, rate, duty and a safe state on boot. You put every limit in the hardware-free rules crate, make illegal commands impossible to write where you can, and expose the rules crate through a C interface so code in any language could use the same limits.

> 🥖 **Sunrise Bakery's ask:** Nadia's vent damper is cheap and the store room is small. A vent that slams, a buzzer that never stops or a damper that closes at boot would cost her stock or a neighbour's patience. Ledger Desk wants every actuator to have limits nobody can talk it past.

> 🎓 **In a class?** This step is **class 3 of 30**. Open the [class 3 workspace](../docs/classes/class-03.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** A reference file lists what can be adjusted and its safety limits, and MHS says each device keeps its own limits. This step makes those limits live on the device, before any network exists.

## Learn first

- [41.2 Devices are equipment: measured, commanded and limits](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/devices-are-equipment/): every adjustable with its limits, and a safe state
- [41.3 The Reflex Architecture: the brain, the spine and the reflexes](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/brain-spine-and-reflexes/): why the board, not the cloud, has the last word on a limit
- [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/): least privilege applied to a motor: it can do only what its limits allow
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: the safe state is where an actuator goes when anything is unclear
- [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/): blast radius: how far a wrong command can reach

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF LEDC (PWM for the servo)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/ledc.html): driving the servo with PWM on the ESP32-S3
- [cbindgen](https://docs.rs/cbindgen/): generating a C header for the rules crate
- [Embassy](https://embassy.dev/): the Pico 2 W layer, built in CI
- [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html): testing limits without hardware

## Why this step matters

From step 10 on, agents can ask for actuator changes. Whatever they ask, the device must refuse what is unsafe. That only holds if the limits are in the device's own code, tested, and impossible to bypass from the network.

## The brick: the actuator limits

- **What it is:** Types and functions in the rules crate: `VentAngle` (0 to 90°), a rate limiter (30° per second), buzzer duty (10 s on, then 20 s off), the light's colours, and each actuator's safe state.
- **Why a physical worker needs it:** A command that passes every cloud check can still be wrong; the last check must be on the device.
- **The contract:** No function in the crate can produce an angle outside 0 to 90° or a move faster than the rate limit; at boot every actuator is in its safe state (vent open).
- **Where it runs:** The rules crate; the ESP32-S3 layer drives PWM; the laptop board prints what would move; the Pico 2 W layer builds in CI; a C interface (`rules.h`) exposes `check_vent_command`.

## What you will learn

- How to make an invalid actuator command unrepresentable in Rust
- How to rate-limit a servo and duty-limit a buzzer
- Why the vent's safe state is open, and how a board boots into it
- How to expose a Rust crate to C with `cbindgen`, and build the same crate for a second board in CI

## What you will build

The actuator limits in the rules crate with tests; PWM for the servo, the light and the buzzer in the ESP32-S3 layer; the vent's end-stop switch read on its own pin, so the board reports where the vent really is, not only where it was told to go; the laptop board printing every move; `rules.h` generated by `cbindgen` with a small C test that calls `check_vent_command`; and, if you go further, a CI job that builds the rules for the Pico 2 W.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-vent-measured-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-vent-measured-light.png">
  <img src="../assets/diagram-vent-measured-light.png" alt="Commanded is not measured. A healthy vent: the command to open passes the gate, the twin and the rules crate; the servo moves while the board starts a time limit; the end-stop closes in time; the board reports the vent open, as measured. A stuck vent: the time limit passes with the end-stop still open, so the board reports the vent not open, stays in its safe state and tells the twin." width="100%">
</picture>


## Key concepts

- **Safe state:** the position an actuator takes when anything is unclear: the vent open, the buzzer off
- **Rate limit:** the fastest an actuator may change, so a command can't slam it
- **Unrepresentable state:** a value the type system can't hold, so the bug can't be written
- **cbindgen:** a tool that writes a C header for a Rust crate's exported functions
- **Commanded and measured position:** a hobby servo never reports its angle, so only a sensor such as the vent's end-stop says where the vent really is

## Prerequisites

- [Step 02](../step-02-readings-you-can-trust/README.md) finished and tagged `step-02-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Every actuator moves only within its limits and boots into its safe state, whatever any caller asks, and the limits can be checked from C as well as Rust.

### The architecture

- `firmware/rules/src/actuators.rs`: limits and safe states, no hardware.
- `firmware/rules/src/ffi.rs`: `#[unsafe(no_mangle)] extern "C"` functions; `cbindgen.toml`; generated `include/rules.h`.
- `firmware/rules/tests/c/`: a small C test linked against the crate.
- `firmware/board-esp32s3/src/actuators/`: PWM through `esp-idf-svc`.
- `firmware/board-pico2w/`: a stub layer that builds in CI.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Limits live in the rules crate; no board layer may move an actuator except through it.
- At boot, before anything else, every actuator is put in its safe state.
- On the Kit track, ask before anything moves on the bench.

### Instructions

**1. Start the step.** Start a new session for step 3. Copy step 2's folder into `step-03-actuators-with-limits/`, rename resources to `pai-step-03-<part>`, and check everything still builds and `cargo test` passes.

```text
This is step 03 of the Physical AI Workers bootcamp. Read AGENTS.md and step-03-actuators-with-limits/README.md first. Then copy step-02-readings-you-can-trust/ into step-03-actuators-with-limits/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-02 to pai-step-03; set compatibilityDate to today's date in UTC. Start step-03-actuators-with-limits/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which actuators may an agent ever ask to move, and which only the board itself?** The vent, the light and the buzzer could each be agent-requestable, board-only, or both. Decide for each, with a reason. The sharp question for Claude: which of your choices would let an agent cause harm if every cloud check failed open? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 03 in the Decisions table of step-03-actuators-with-limits/NOTES.md. The question is: Which actuators may an agent ever ask to move, and which only the board itself? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the limit tests first: angles below 0 and above 90, a move faster than 30° per second, the buzzer past its duty, and boot.

```text
In firmware/rules, write tests first for the actuators: vent angle below 0 or above 90 is refused; a move faster than 30 degrees per second is split into steps that respect the rate; the buzzer can't sound more than 10 s, then must stay off 20 s; at boot every actuator's first command is its safe state (vent open at 90, buzzer off, light on). Write only the tests, run them so they fail, and show me.
```

**4.** Write the types so the out-of-range cases don't compile where possible, and are rejected where they can't be types.

```text
Write the actuator types and checks so those tests pass. Use types so an out-of-range angle can't be constructed where possible (a VentAngle newtype with a checked constructor), and return a clear refusal reason where it can't be a type. Explain which cases you made impossible by type and which you check at run time.
```

**5.** Drive the servo, the light and the buzzer through the rules crate on the ESP32-S3 layer, and print the same moves on the laptop board.

```text
In board-esp32s3, drive the servo with LEDC PWM, and the light and buzzer with GPIO, only through the rules crate's checked commands. Read the pinned esp-idf-svc LEDC docs first. In board-host, print the same moves with timestamps instead. Show me one move from 0 to 90 degrees and its steps on the host.
```

**6.** Read the vent's end-stop switch (closed when the vent is fully open) and report the vent as measured, not as commanded: open only when the end-stop says so. On the laptop board, simulate the end-stop, including one that never closes.

```text
Add the vent's end-stop switch: in the rules crate, a VentPosition that is Open only when the end-stop reports closed contact, Unknown when it doesn't agree with the command after the move time, and tests for both. In board-esp32s3, read the switch on its own GPIO with the internal pull-up; in board-host, simulate it, with a fault switch for an end-stop that never closes. Report position as measured, not commanded, and show me the host log for a normal open and for a stuck vent.
```

**7.** Export `check_vent_command` with `cbindgen`, and call it from the C test.

```text
Expose check_vent_command from the rules crate with a C ABI (#[unsafe(no_mangle)] extern "C", repr(C) types), generate rules.h with cbindgen, and write a small C test in firmware/c-test/ that calls it with an allowed and a refused angle. Run the C test and show me the output.
```

**8. Go further (optional, not graded).** Add a CI job that builds the rules crate for the Pico 2 W target.

```text
Add a CI job (GitHub Actions) that builds the rules crate for thumbv8m.main-none-eabihf, the Pico 2 W's target, with no_std, and runs cargo test on the host. Don't add the Pico board layer yet. Show me the workflow file before you write it.
```

**9.** Boot the board (laptop, QEMU or Wokwi; on the bench, with your approval) and show the vent going to open first.

```text
Boot the board on <the laptop board | QEMU | Wokwi | the bench> and show in the log that the vent goes to open, the buzzer stays off and the light comes on before anything else runs. If on the bench, tell me what to watch before you flash, and ask me before you run espflash.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-03-actuators-with-limits. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-03-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `cargo test` output for the limits
- The C test passing
- A log of boot showing the safe state first, confirmed by the end-stop

## Acceptance: tests and evals

**Tests:** every limit and the boot safe state are tested in `cargo test`; the C test calls `check_vent_command` and gets the same answers; the vent is reported open only when the end-stop says so, and a stuck end-stop shows as unknown. If you did the **Go further** instruction, the Pico 2 W build passes in CI.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what the vent does if the program stops in the middle of a move. Then ask me how I made a dangerous state impossible, and not only unlikely. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-03.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: A window over the path

> Invernadero Solana grows peppers in a greenhouse near El Ejido. A board moves the large roof window and a small pump that sprays water. The window goes from 0 degrees, which is shut, to 60 degrees. A switch on the frame closes when the window is fully shut. Nothing measures the angles in between.
>
> In a storm, an open window can break off and fall on the path beside the greenhouse, where people walk. Storms come within ten minutes. The wind meter stands on the neighbour's roof, and the board gets its values only over the network. Heat is slower: with the window shut on a hot day, the peppers suffer after two hours.
>
> The pump breaks if it runs while the water tank is empty.
>
> **Constraints**
>
> 1. The window moves at 5 degrees a second, never faster.
> 2. Its motor may run for 20 seconds. Then it must rest for 40 seconds, and after that it may go on. The board keeps to this by itself.

**1.** The board restarts at noon on a hot, calm day. The network is not up yet, and the tank's level is not known. Which state should it set first? *Choose one.*

- **A.** Window open, pump on
- **B.** Window as it was, pump off
- **C.** Window open, pump off
- **D.** Window shut, pump off

**2.** The window is shut, and the motor is rested. A grower wants to open it fully and shut it again at once, to shake off some leaves. When will it be shut again? *Choose one.*

- **A.** 24 seconds after the start
- **B.** 64 seconds after the start
- **C.** 104 seconds after the start
- **D.** 44 seconds after the start

**3.** The window stood fully open for an hour. At 14:00:00, the board began to shut it. At 14:00:09, the switch on the frame is still open. What should the board report now? *Choose one.*

- **A.** Position not known, please check
- **B.** Open at 60 degrees, as before
- **C.** Shut, as the command said
- **D.** On its way, not yet shut

#### Case 2: Dim the lamps slowly

> Coopertown Eggs keeps 12,000 hens in a house without windows near Tamworth. A board dims the lamps from 100 to 0 percent. Its lamp driver turns the lamps off by itself as soon as the board stops. If the light changes fast, the hens panic and climb on each other, and some die.
>
> In a second, older house, another company's controller does this work. It has no network, and nobody can put new code into it. When it starts, it reads its limits from a memory card. Both houses need the same limits, and the egg company's vet changes them several times a year.
>
> **Constraints**
>
> 1. The board never changes the light by more than 2 points a minute, up or down.
> 2. Between 30 and 60 percent, the hens begin to peck each other after about an hour. At lower or higher levels they are calm.
> 3. The line to the cloud can be out for three days.

**4.** At two in the afternoon, the lamps are at 80 percent. The board restarts within four seconds. Which level should it set first? *Choose one.*

- **A.** 80 percent, the level before the restart
- **B.** 100 percent, the level of the day
- **C.** 25 percent, a calm level for hens
- **D.** 0 percent, the level of the night

**5.** How should the older house get the limits for its lamps? *Choose one.*

- **A.** The controller gets the crate's rules again as new C code
- **B.** The controller asks the gate in the cloud before a change
- **C.** The controller reads a list that is written from the crate
- **D.** The controller calls the crate's own check as a C library

**6.** At 17:00, the board accepts a command to dim from 80 to 20 percent. At 17:15, the line to the cloud goes down. What should the board do with the lamps? *Choose one.*

- **A.** Go on slowly to 20 percent
- **B.** Go down to 0 percent at once
- **C.** Stay at the level it has now
- **D.** Return slowly to 80 percent

#### Single questions

**7.** In a mushroom farm near Zalău, a buzzer warns people of bad air. The board lets it sound for 8 seconds at most, and then it must be silent for 24. The buzzer burns out if it sounds longer. The farm's safety officer now asks for at least 30 seconds of sound within the first two minutes. What should the team do? *Choose one.*

- **A.** Allow 30 seconds in one piece for this alarm
- **B.** Cut the silence to 8 seconds for this alarm
- **C.** Leave the limit as it is, and repeat the alarm
- **D.** Buy a louder buzzer that may sound longer

**8.** A team in Kisumu writes the rules crate for a hatchery. A motor tilts the egg trays, and the types in Rust should stop as many mistakes as possible before the program runs. Four rules are on the list. Which one still needs a check right before each move, whatever the types are? *Choose one.*

- **A.** A tray's angle always lies between 0 and 90 degrees
- **B.** With eggs on it, a tray tilts by 45 degrees at most
- **C.** A command to a tray is never made without an end time
- **D.** A humidity is never used in place of a temperature

**9.** A team in Kaunas builds a climate control for greenhouses. Its rules crate works on the first board. A second board has another chip and no operating system. There, the crate doesn't build, because its buzzer rule asks the operating system for the time. The rule is the same on both boards. What should the team change? *Choose one.*

- **A.** Each board's layer gets a buzzer rule of its own
- **B.** The crate gets a second version for the second board
- **C.** The crate uses the clock library of the second chip
- **D.** Each board's layer gives the time to the rule as an input

**10.** A cheese maker near Aurillac adds three sensors to a board. Its inputs take 3.3 V at most. The data sheets say:

```text
sensor              supply       signal to the board
distance (brine)    5 V          3.0 V
door                5 V          5.0 V
humidity            3.3 to 5 V   3.3 V
```

Which sensors need two resistors in front of the board's input? *Choose one.*

- **A.** All three of the sensors
- **B.** Only the door sensor
- **C.** The door and distance sensors
- **D.** None of these sensors

**11.** A grain silo near Dalby is dried by a fan. The board lets it run only while the air outside is dry enough. It gets the outside humidity from a weather service. That value can change within an hour. At harvest, the line is often out for four days. After two days without fresh air, the grain begins to spoil. What should be changed? *Choose one.*

- **A.** Use the last value from the service for up to a day
- **B.** Run the fan at fixed hours while the line is out
- **C.** Put a humidity sensor outside, wired to the board
- **D.** Keep the fan off while the line is out

**12.** A startup in Chania controls the roof flaps of greenhouses. The flaps' limits are checked in the board's firmware, and also stand in a PDF for the customers. The worker reaches the flaps only through the startup's MCP server. The server calls the flap maker's own functions directly. A form for a grant asks: "Which part of the shape described for MHS is still missing in your product?" Which answer is correct? *Choose one.*

- **A.** A way for agents to reach a flap through MCP
- **B.** A compliance test that the product has passed
- **C.** Limits that the device itself keeps at all times
- **D.** A reference file that lists what a flap can do

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** The board can't know if a storm is near, and a falling window can hurt people within minutes. The heat harms the peppers only after two hours. (A) cools the peppers best, but the window may break off, and the pump may run dry. (B) avoids a needless move, but nobody can say if the old position is still safe. (C) is right for a store or a stable where heat is the first danger. Here an open window is the greater one. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state). Read:* [Key concepts](#key-concepts)

**2. B.** Each way takes 60 / 5 = 12 seconds, so the motor has to run for 24. After 20 seconds it rests for 40, and then it runs for the last 4. (A) counts only the movement and forgets the rest (constraint 2). (C) adds a rest after each way. The motor needs only one, after 20 seconds of running. (D) has the right movement, but half of the rest. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state). Read:* [The brick: the actuator limits](#the-brick-the-actuator-limits)

**3. D.** The way from 60 degrees takes 12 seconds, and only 9 have passed. An open switch is normal at this time. (A) is right when the time for the move is over and the switch is still open. (B) was true nine seconds ago. The motor has been running since then. (C) reports the command as if it were a measurement. The switch has not confirmed it. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state). Read:* [Key concepts](#key-concepts)

**4. D.** The lamps went dark when the board stopped, so any other first level is a sudden change of light. From 0, the board can go up slowly. (A) is right when the lamps keep their level during a restart. Here they are dark, and this would be a jump of 80 points. (B) is a jump of 100 points in one moment (constraint 1). (C) is a level at which the hens don't peck, but it is still a jump of 25 points. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state). Read:* [Key concepts](#key-concepts)

**5. C.** This controller takes no new code, but it reads limits from a card. If the list is written from the crate, both houses get the same values at each change. (A) makes two versions of the same rules, and this controller can't take in new code anyway. (B) needs a network, and this controller has none. (D) is the best way for a controller that can take in a library. Nobody can put new code into this one. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C). Read:* [The brick: the actuator limits](#the-brick-the-actuator-limits)

**6. A.** After 15 minutes the lamps are at 50 percent, where the hens peck, and the line may be out for days. The command was accepted in time, and the board can finish it alone. (B) brings the dark that calms hens, but far too fast (constraint 1). (C) sounds careful, but it would leave the hens at 50 percent for up to three days. (D) ends at a calm level, but nobody has asked for it, and it takes back a command that is still good. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [Safety rules: The rails in the system](../docs/safety-rules.md#the-rails-in-the-system)

**7. C.** One round takes 32 seconds, so four rounds begin within two minutes: at 0, 32, 64 and 96 seconds. They give 4 x 8 = 32 seconds of sound. (A) fulfils the wish in the simplest way, but the buzzer may burn out in the middle of an alarm. (B) gives more sound, but it breaks the limit that protects the buzzer. (D) is right when the present one can't give enough sound. It gives 32 seconds. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state). Read:* [The brick: the actuator limits](#the-brick-the-actuator-limits)

**8. B.** Whether eggs lie on the tray changes during the day, so the program has to look at the tray before each move. (A) is the same for every tray at every moment, so a type with a checked constructor can hold it. (C) is solved once, by a command type that can't be made without an end time. (D) is solved by giving each quantity a type of its own. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C). Read:* [Key concepts](#key-concepts)

**9. D.** With the time as an input, the crate needs no hardware and no system. It builds for both boards, and a test on a laptop can give it any time. (A) is right for something that only one board needs. This rule is the same on both, and two copies will drift apart. (B) has the same problem: every later change must be made twice. (C) repairs the second board and breaks the first one. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C). Read:* [Step 2, The architecture](../step-02-readings-you-can-trust/README.md#the-architecture)

**10. B.** Only the voltage of the signal reaches the input. The door sensor sends 5 V, and the other two stay within 3.3 V. (A) looks at the supply. A sensor can run on 5 V and still send a lower signal. (C) is right for a distance sensor that sends its echo at 5 V. This one sends 3.0 V. (D) would put 5 V on an input that takes 3.3 V. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs). Read:* [Safety rules: Electrical safety (Kit track)](../docs/safety-rules.md#electrical-safety-kit-track)

**11. C.** The rule has to work with no line for days, so the board needs the value from a sensor of its own. (A) is fine for a value that changes slowly. This one is old after an hour. (B) keeps some air moving, but on a wet day it blows damp air into the grain. (D) is safe for a short time. After two days the grain begins to spoil. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [Safety rules: The rails in the system](../docs/safety-rules.md#the-rails-in-the-system)

**12. D.** MHS is described with a reference file of measures, adjustables and limits. A PDF for customers is not something that software can use. (A) is one of the three ways in, and the startup's server already offers it. (B) doesn't exist. No specification is published, so there is nothing to test against. (C) is part of the shape, but the startup has it: the firmware checks the limits. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [What the Model Hardware Standard is today: The shape, as Anthropic and Arm describe it](../docs/what-mhs-is-today.md#the-shape-as-anthropic-and-arm-describe-it)

</details>

## Submission checklist

- [ ] Actuator limits and safe states in the rules crate, with tests
- [ ] `rules.h` generated by `cbindgen` and a passing C test
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-03-done` and pushed to your fork.

## References

- [ESP-IDF LEDC](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/ledc.html)
- [cbindgen](https://docs.rs/cbindgen/)
- [Embassy](https://embassy.dev/)

---

[← Step 02](../step-02-readings-you-can-trust/README.md) · [Roadmap](../README.md#roadmap) · [Step 04 →](../step-04-rules-that-need-no-model/README.md)
