# Step 01: The Flour Store and Its Day

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 01` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You meet the flour store before you control it. You copy your worker in from Part III, wire the store on the laptop board (and in Wokwi or on the bench), read the reference day until you can say what must be true at each event, and write the architecture you will build: the brain, the spine and the reflexes. You also meet the Model Hardware Standard, the shape every later step builds toward. Nothing moves yet.

> 🥖 **Sunrise Bakery's ask:** Nadia wants the Gulberg flour store kept in range and the bin never run dry. Before Ledger Desk promises that, it needs a store it can see: every part on a known pin, every reading with a meaning, and a day that says what good looks like.

> 🎓 **In a class?** This step is **class 1 of 30**. Open the [class 1 workspace](../docs/classes/class-01.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** This step introduces MHS as Anthropic and Arm describe it (a driver with read and write, a reference file of measures, adjustables and safety limits, three ways in, limits on the device) and the honest line you keep all bootcamp: ready for MHS, never built on it.

## Learn first

- [Part V. Physical AI Workers](https://agentfactory.panaversity.org/physical-ai-workers/overview/): what this part of the book covers, and how it follows the bootcamp's order
- [Chapter 41. Physical AI Workers and the Reflex Architecture](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/overview/): the chapter's reference day, the book's cold room, read the way you read the flour store's
- [41.1 Why physical AI now, and what software must never be trusted to do](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/why-physical-ai-now/): why physical AI now, and what software must never be trusted to do
- [41.2 Devices are equipment: measured, commanded and limits](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/devices-are-equipment/): a device as equipment: what it measures, what it can be told, and its limits
- [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/): physical devices become the worker's third kind of equipment, behind a contract like the browser and the computer
- [2.3 Worker, runtime, channel](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/worker-runtime-channel/): the worker, its runtime and its channels are separate; a body is one more channel
- [40.1 A worker made of bricks](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/a-worker-made-of-bricks/): a worker made of bricks: the device side becomes bricks too
- [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/): the outcome you sell is a store kept in range, not sensors

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Anthropic: MHS research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview): what Anthropic says MHS is
- [Arm newsroom: MHS](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard): what Arm adds: small chips and fleets
- [ESP-IDF programming guide (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/): the ESP32-S3's pins and peripherals
- [Wokwi docs](https://docs.wokwi.com/): wiring the store in the browser, if you use it

## Why this step matters

Every later check is measured against the reference day. If you can't say what must be true at 12:40, you can't test that the vent refuses to close. And every later step puts code in one of three places; deciding now which job belongs where keeps the model away from the rules that must never wait for it.

## The brick: the flour store's map

- **What it is:** `WIRING.md` (every part, its pin, its power and its job), `ARCHITECTURE.md` (the brain, the spine and the reflexes, and which may call which) and your own reading of the reference day.
- **Why a physical worker needs it:** A physical worker acts on real parts. A wrong pin or an unclear owner for a rule becomes a vent that moves when nobody meant it to.
- **The contract:** Each part has one pin and one job; each rule has one home; `ARCHITECTURE.md` states boundaries a script can check.
- **Where it runs:** In your fork; the laptop board and the simulator read `WIRING.md`.

## What you will learn

- What the Reflex Architecture puts in the brain, the spine and the reflexes, and why
- What MHS is today, and what it isn't
- How to read a reference day as an answer key
- How the ESP32-S3's pins, power and boot work, enough to wire a store safely

## What you will build

Your worker copied in under `cloud/`; the flour store wired on the laptop board (simulated sensors on named pins) and, if you choose, in Wokwi or on the bench; `WIRING.md`; `ARCHITECTURE.md`; and `REFERENCE-DAY.md`, your own words for what must be true at each event.

## Key concepts

- **Reflex Architecture:** the brain (the worker and the policy gate) thinks, the spine (the site twin) checks, and the reflexes (the board) act on their own
- **Reference day:** Tuesday 8 June 2027 at the Gulberg flour store: the answer key for every milestone
- **Model Hardware Standard:** a shared way, in research preview, for agents to discover and safely operate devices through a driver and a reference file
- **Strapping pin:** a pin the ESP32-S3 reads at boot to choose how to start; wiring a part to it can stop the board booting
- **Microcontroller or computer:** the ESP32-S3 runs one firmware image on a real-time operating system for a fixed job (the reflexes); a Raspberry Pi runs Linux you can change while it runs (the gateway, from step 22); [compared here](../docs/rust-on-the-board.md#a-microcontroller-or-a-raspberry-pi)

## Prerequisites

- [Step 00](../step-00-readiness-check/README.md) finished (and [Step 00b](../step-00b-a-starter-worker/README.md) if you came in directly).
- The [README](../README.md), [Safety rules](../docs/safety-rules.md), [the reference day](../docs/reference-day.md) and [What MHS is today](../docs/what-mhs-is-today.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A store you can see and a plan you can defend: every part wired on a pin you chose, a board that boots, the reference day in your own words, and an architecture that says where each rule lives.

### The architecture

- `cloud/`: your worker, unchanged apart from names.
- `firmware/`: a Cargo workspace with an empty `rules` crate (no hardware imports), `board-host/` (the laptop board) and `board-esp32s3/`.
- `sim/`: the reference-day sensor script the laptop board plays, and (optional) the Wokwi `diagram.json`.
- `WIRING.md`: part, pin, power, job, and why that pin (not a strapping or USB pin).
- `ARCHITECTURE.md`: brain, spine, reflexes; which part may call which; one line per rule saying where it lives.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Low voltage only; the servo on its own supply with a common ground; the HC-SR04's echo pin protected.
- Nothing moves in this step: no actuator code.
- MHS is described from primary sources only, and nothing claims to be built on it.

### Instructions

**1. Start the step.** Start a new session for step 1. Copy your worker and its MCP server from your last Part III step (or your Step 00b worker) into `step-01-the-flour-store-and-its-day/cloud/`, with the copy rules in `AGENTS.md`: renamed resources (`pai-step-01-<part>`), a fresh `.dev.vars`, a Neon branch `pai-step-01`, today's date in UTC, and every test passing before you change anything. [Write your own brief](../docs/writing-your-own-brief.md#a-worked-example-step-1) works this start through as an example.

```text
This is step 01 of the Physical AI Workers bootcamp. Read AGENTS.md and step-01-the-flour-store-and-its-day/README.md first. Then copy my worker and its MCP server from <path to my last Part III step, or my Step 00b worker> into step-01-the-flour-store-and-its-day/cloud/, following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource to pai-step-01-<part>; make a fresh .dev.vars from .dev.vars.example with a newly generated secret; plan a Neon branch pai-step-01 from my last branch; set compatibilityDate to today's date in UTC. Show me the plan and wait for my approval before you create anything. After the copy, run npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which rules belong on the board, and which in the cloud?** List every rule the reference day implies (open the vent above 35 °C, never close above 37 °C, one alert per bin crossing, stock at risk after two hours above 70%, the stop latch, reorders). For each, say whether it lives in the reflexes, the spine or the brain, and why. The sharp question for Claude: which of your rules would fail if the Wi-Fi dropped for ten minutes? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 01 in the Decisions table of step-01-the-flour-store-and-its-day/NOTES.md. The question is: Which rules belong on the board, and which in the cloud? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Read the reference day and write `REFERENCE-DAY.md`: for each event, in your own words, what must be true and which part of the system makes it true. No AI for this one.

```text
I've written step-01-the-flour-store-and-its-day/REFERENCE-DAY.md myself. Compare it with docs/reference-day.md event by event. For each event, tell me if I missed what must be true or put the job in the wrong part (reflexes, spine or brain). Quote my line and the reference line. Don't rewrite my file.
```

**4.** Choose a pin for every part from the ESP32-S3's documentation, avoiding strapping and USB pins, and write `WIRING.md`.

```text
Read docs/kit-and-costs.md and the ESP32-S3 DevKitC-1 pin documentation. I need pins for: the DHT22 (temperature and humidity), the HC-SR04 (trigger and echo), the vent servo, the stop button, the approve button, the status light and the buzzer. Propose a pin for each that avoids the strapping pins (GPIO0, 3, 45 and 46), the USB pins (GPIO19 and 20) and the pins the module's octal PSRAM uses (GPIO35 to 37 on N16R8 and N8R8). For each, give one reason. Then show me the WIRING.md table (part, pin, power, job, why this pin) but don't write the file until I've chosen.
```

**5.** Set up the Cargo workspace with an empty `rules` crate and the two board layers, and make the laptop board play the reference day's 07:30 readings from `sim/`.

```text
Set up firmware/ as a Cargo workspace with three members: rules (a library with no hardware or std-only imports beyond core and alloc, empty for now), board-host (a binary for my laptop) and board-esp32s3 (the std ESP-IDF binary, from the esp-idf-template layout). Read the pinned esp-idf-svc version's docs before you write board-esp32s3. Make board-host read sim/reference-day.csv and print the 07:30 readings with units and the time. Show me the plan first, then run cargo test and cargo run -p board-host and show me the output.
```

**6.** On the Kit track, build the wiring on the breadboard with the power off, check it against `WIRING.md`, then boot. On Wokwi, draw the same wiring.

```text
I'm on the <Kit track | Virtual track with Wokwi> . Read WIRING.md. If Kit: give me a checklist to wire the breadboard with the power off, in order, with the servo on its own 4 x AA supply, a common ground, and the divider on the HC-SR04 echo pin; list the three checks I do with the multimeter before I plug in USB. If Wokwi: write sim/diagram.json with the same parts on the same pins, and tell me how to open it at wokwi.com. Don't put any key or Wi-Fi password in it.
```

**7.** Write `ARCHITECTURE.md`, with your design call's answer for every rule.

```text
Read my REFERENCE-DAY.md and my design call in NOTES.md. Draft ARCHITECTURE.md with three sections (brain, spine, reflexes), a 'who may call whom' table, and one line per rule of the reference day saying where it lives, using my design call's answers. Mark any rule where my design call and the rails in AGENTS.md disagree, and stop to ask me.
```

**8.** Write a short MHS section in `NOTES.md`: the shape Anthropic and Arm describe, what isn't published, and which later step builds each part.

```text
Read docs/what-mhs-is-today.md and the two Anthropic MHS pages it links. Ask me five questions, one at a time, to check I can explain MHS's shape (driver, reference file, three ways in, limits on the device), what isn't published, and why we say 'ready for MHS'. Then I'll write the MHS section of NOTES.md myself; after that, check it for any claim the sources don't support.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-01-the-flour-store-and-its-day. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-01-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `REFERENCE-DAY.md`, `WIRING.md`, `ARCHITECTURE.md`
- The laptop board printing the 07:30 readings (and the Wokwi or bench boot, if you use one)
- `NOTES.md` with the MHS section

## Acceptance: tests and evals

**Tests:** your worker's own tests still pass after the copy; `cargo test` runs (no rules yet); the laptop board prints the 07:30 readings with units and time. No evals yet.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what could go wrong in a flour store when nobody is there. Then ask me which decisions belong on the board, which in the cloud and which to a person. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-01.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Nine thousand chicks

> Safwan Poultry near Sahiwal raises 9,000 chicks in one shed. A startup has put a board on the wall. It reads the temperature every minute and moves the roof flaps. A site twin in the cloud keeps the shed's state, and an AI worker reads mails and makes requests.
>
> The board opens the flaps by itself above a set temperature. This value has to go down every Monday, because older birds need cooler air. On day one, the vet mailed the values for all six weeks. Rukhsana, the owner, approved them, and the board stored them with their dates.
>
> Every evening, the weather office sends a short text about the next day. If great heat is coming, Rukhsana wants the flaps open from ten in the morning. It helps, but the birds are safe without it.
>
> **Constraints**
>
> 1. The line to the cloud fails several times a month, for up to a day.
> 2. For the first five weeks, cold air from open flaps can kill the chicks in an hour. These chicks are two weeks old.
> 3. A command is valid for 30 seconds from the worker's request. The board closes the flaps on request only below 31 °C.

**1.** Where does the early opening at ten belong? *Choose one.*

- **A.** With the board, which keeps the last text in its flash
- **B.** With the twin, which compares the text with a fixed number
- **C.** With the board, which opens the flaps at ten on its own clock
- **D.** With the worker, which reads the text and makes a request

**2.** The line fails on Sunday night and is still down on Monday. The board runs on without a break. Which value should its flap rule use on Monday? *Choose one.*

- **A.** Last week's value, for now
- **B.** The lowest value it has
- **C.** None, with the flaps shut
- **D.** This Monday's new value

**3.** Rukhsana asks the worker to close the flaps. The shed is at 29.4 °C the whole time. The logs, all on one clock, show:

```text
10:59:44  worker: request, close flaps, from revision 14
10:59:46  gate: Rukhsana may do this, allowed
10:59:49  twin: still at revision 14, passed on
11:00:21  board: command received, after a slow line
```

What should happen to the command? *Choose one.*

- **A.** The twin calls it back
- **B.** The board closes the flaps
- **C.** The board refuses it
- **D.** The gate checks it again

#### Case 2: Wires in room four

> Ilse builds a small control for room four of Pilzhof Adler, a mushroom farm near Kassel. A board gets its power over USB. A sensor above the water trough sends its echo pulse to the board. This pulse has the same voltage as the sensor's supply. The sensor gets 6 V from a holder with four cells, and the minus of that holder is joined to the board's ground.
>
> A small servo moves the air flap. It needs at least 4.8 V and has its own holder with four cells. The minus of this holder is joined to the board's ground too. In a first test, the holder gave 6.1 V at rest, and 4.0 V while the flap moved.
>
> A switch on the room's door closes when the door is shut. When the chip starts, it reads a few pins to choose how it starts. The switch's pin is not one of them.
>
> **Constraints**
>
> 1. An input of the board takes 3.3 V at most. It sees a pulse only from 2.5 V up.
> 2. On Sundays, the door stands open to dry the floor. A blower then takes the board's usual place, so the board gets its power through a long, old USB cable.

**4.** Ilse puts two resistors in line between the echo pin and ground. The board's input is joined between them. Which pair is right? *Choose one.*

- **A.** 2 kΩ on the sensor's side, 2 kΩ on the ground's side
- **B.** 2 kΩ on the sensor's side, 1 kΩ on the ground's side
- **C.** 1 kΩ on the sensor's side, 3 kΩ on the ground's side
- **D.** 1 kΩ on the sensor's side, 2 kΩ on the ground's side

**5.** In that test, the flap trembled and stopped at random places. What should Ilse do first? *Choose one.*

- **A.** Take the servo's plus and minus from the board's own pins
- **B.** Lower the servo's signal with two resistors
- **C.** Put four fresh cells into the servo's holder
- **D.** Join the minus of the servo's holder to the board's ground

**6.** On the first Sunday, the board doesn't start, however often Ilse plugs it in. On Monday, it starts at the first try. What should Ilse change? *Choose one.*

- **A.** The cable that powers the board
- **B.** The door switch, for a new one
- **C.** The firmware, by adding a watchdog
- **D.** The pin that the door switch uses

#### Single questions

**7.** A startup near Rosario offers a service to a barley cooperative. A board and an AI worker run the fans of its silos and log the temperature every minute. A silo is full for three to eight months a year. Some farmers bring barley that is too wet. Nobody measures that, and such barley can spoil in any silo. What should the price count? *Choose one.*

- **A.** Each hour in which the worker runs a fan at the right time
- **B.** Each silo that has a board, at one fixed fee per year
- **C.** Each week in which a full silo stays in its agreed range
- **D.** Each tonne of barley that is sold without any damage

**8.** A honey farm near Pécs has three drying rooms on one site. Each room has its own board and dryer, and a board sees only its own room. The site's supply can carry two dryers. If a third one starts, a breaker switches off all three for an hour, which does the honey no harm. Dryers start only when the worker asks. Where does the rule "two at a time" belong? *Choose one.*

- **A.** In each board, which refuses a third start
- **B.** In the gate, as a limit for each dryer
- **C.** In the worker's instructions, as a fixed rule
- **D.** In the twin, which refuses a third start

**9.** Tariq left a mushroom farm near Sialkot on Friday, and was removed from the members' list the same day. On Saturday, the misters ran for five minutes. Nobody at the farm had asked for that. The records show:

```text
gate    Saturday: no requests
twin    Saturday: no commands sent
        06:31 board reports: misters on
board   06:30 command "misters on, 5 min"
        sender: a phone on the farm's Wi-Fi
```

Which part has to be repaired first? *Choose one.*

- **A.** The Wi-Fi, which must get a new password today
- **B.** The gate, which must read the list at each request
- **C.** The board, which must listen only to its twin
- **D.** The twin, which must know who has left the farm

**10.** A startup in Tartu controls the fans of grain silos. The fans' limits are in the board's firmware. The worker calls the fan maker's own library in fourteen places of its code. No file describes what a fan can do. The founder wants one line for the website today. Which line is honest? *Choose one.*

- **A.** "With support for MHS from the first half of 2027."
- **B.** "Built on the shape that Anthropic and Arm describe."
- **C.** "No setting past a fan's limits, even with no internet."
- **D.** "Ready for MHS, with a reference file for each fan."

**11.** In January 2027, a dairy group in Leeuwarden asks for offers on the control of its cheese rooms. The work runs until 2029. One question is: "When will your system work with MHS? Give a date, or an event and a number of days." A startup has reference files and one adapter for its devices. What should it write? *Choose one.*

- **A.** "Within 60 days after the specification is published."
- **B.** Nothing, and leave this offer to a larger company.
- **C.** "By 30 June 2027, when more details are expected."
- **D.** "From the first day, through our driver's read and write."

**12.** An egg farm near Ballina has twelve sheds. The board in each shed has almost no free memory. Its chip maker has said nothing about MHS. A small computer in the farm's office already takes in the readings of all twelve. For which place should the farm plan an MHS driver? *Choose one.*

- **A.** The small computer in the office
- **B.** New boards from a named chip partner
- **C.** The AI worker's own code in the cloud
- **D.** The present board in each shed

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** Somebody has to understand a text, and the birds are safe if the opening fails once. So this job may depend on the line and the model. (A) protects against a broken line, but the board can't read a text, and nothing bad happens without the early opening. (B) is right when the forecast is a plain number. The twin only compares numbers, and this is a written text. (C) is right for something that must happen every day. On a cool day, this would let cold air in on the chicks (constraint 2). *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [Key concepts](#key-concepts)

**2. D.** The board has all six values with their dates, and the owner has approved them. So the change needs no line. (A) is right when the new value still has to come over the line. Here the board stored it on day one, and older birds need cooler air. (B) is meant for birds of six weeks. For these chicks, the flaps would open too early and let cold air in (constraint 2). (C) avoids the cold, but it stops the rule that protects the birds from heat, for up to a day. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [Safety rules: The rails in the system](../docs/safety-rules.md#the-rails-in-the-system)

**3. C.** The request was made at 10:59:44, so the command ended at 11:00:14 (constraint 3). It was still good at the gate and at the twin, so only the board can stop it. (A) would be right if the twin still had it. The twin passed it on when it was valid. (B) seems fine, because person, revision and temperature are all in order. But the command is seven seconds too old. (D) is a check that comes before the twin, and the gate's answer was correct at that time. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [Safety rules: The rails in the system](../docs/safety-rules.md#the-rails-in-the-system)

**4. A.** The input gets the share of the resistor on the ground's side: 6 V x 2 / 4 = 3.0 V. That is under 3.3 V and over 2.5 V (constraint 1). (B) gives 2.0 V. That is safe, but the board would not see the pulse. (C) gives 4.5 V, which is far too much for the input. (D) is the usual pair for a sensor with a lower supply. From 6 V it lets 4.0 V through. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs). Read:* [Safety rules: Electrical safety (Kit track)](../docs/safety-rules.md#electrical-safety-kit-track)

**5. C.** The holder falls to 4.0 V as soon as the servo needs current, and the servo needs 4.8 V. Fresh cells hold their voltage better. (A) would end the trouble with the cells, but the servo would then draw its current through the board. (B) is for a voltage that is too high for an input of the board. This signal leaves the board. (D) is the usual cure for a servo that trembles. Here the two are already joined. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs). Read:* [Step 19, Key concepts](../step-19-from-simulator-to-the-bench/README.md#key-concepts)

**6. A.** Two things are different on Sundays: the open door and the cable (constraint 2). The chip doesn't look at the switch's pin when it starts, so the cable is left. (B) changes nothing. An open switch is normal on a Sunday, and it has no part in the start. (C) helps against a task that hangs while the firmware runs. Here the firmware never starts. (D) is right when the chip reads this pin at the start. An open door would then make it start in another way. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs). Read:* [Step 19, Key concepts](../step-19-from-simulator-to-the-bench/README.md#key-concepts)

**7. C.** The logs prove the range, and the startup controls it. The state of the barley also depends on how wet it came in. (A) counts the work and not the result. A cool week with few fan hours would earn almost nothing. (B) is simple, but the cooperative pays the same for an empty silo or for one that got too hot. (D) is closer to what the cooperative earns, and is right when the startup controls it. Here wet barley would spoil at the startup's cost. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome). Read:* [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/)

**8. D.** The twin holds the state of the whole site, so it knows how many dryers are running. No harm comes if the rule fails once. (A) is the place for a rule about the board's own room. A board doesn't know what the other two are doing. (B) is the place for a value that one dryer may never pass. Each start here is allowed when it stands alone. (C) helps the worker to plan well, but instructions are only a request, and two tasks may ask at the same moment. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [Key concepts](#key-concepts)

**9. C.** The command never passed the gate or the twin. The board took it straight from the local network. (A) is a good idea, but any other phone on the Wi-Fi could still move the misters. (B) is right when a request of a former member has passed the gate. The gate saw no request. (D) sent nothing, so a better check there would not have stopped this command. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [Safety rules: The rails in the system](../docs/safety-rules.md#the-rails-in-the-system)

**10. C.** The limits are in the firmware, so the board refuses such a setting by itself. This is the one thing in the list that is built. (A) promises a date that nobody has given. More details are expected then, not a finished standard. (B) names a shape in which a reference file describes each device. This product has no such file. (D) is a good line for a product with such files and one adapter. This one has neither. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [What the Model Hardware Standard is today: How the bootcamp gets you ready](../docs/what-mhs-is-today.md#how-the-bootcamp-gets-you-ready)

**11. A.** The work can start only when there is a specification, and nobody has given a date for that. The group accepts an event and a number of days. (B) is right when the group wants a working link at a fixed date. This question leaves room for an honest answer. (C) ties the startup to a date that depends on others. Details may come by then, or later. (D) sounds true, because MHS is described with read and write. But no driver format is published, so nothing can work with it yet. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [What the Model Hardware Standard is today: What isn't published](../docs/what-mhs-is-today.md#what-isnt-published)

**12. A.** A driver may run on a computer beside the devices. This one already reaches all twelve boards, whatever chip they have. (B) may become a good way later. Today it means twelve new boards for something that the office computer can do. (C) puts the driver far away from the devices, and a driver sits between a computer and a device. (D) fits what Arm says about small chips. But no chips are named, and these boards have no room left. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [What the Model Hardware Standard is today: Which board, and the routes into MHS](../docs/what-mhs-is-today.md#which-board-and-the-routes-into-mhs)

</details>

## Submission checklist

- [ ] `WIRING.md` with every part, pin, power and job; no strapping or USB pin used
- [ ] `ARCHITECTURE.md` with a home for every rule of the reference day
- [ ] `REFERENCE-DAY.md` in your own words
- [ ] An MHS section in `NOTES.md`, from primary sources
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-01-done` and pushed to your fork.

## References

- [What MHS is today](../docs/what-mhs-is-today.md)
- [The reference day](../docs/reference-day.md)
- [ESP32-S3 DevKitC-1](https://www.espressif.com/en/products/devkits/esp32-s3-devkitc-1)

---

[← Step 00b](../step-00b-a-starter-worker/README.md) · [Roadmap](../README.md#roadmap) · [Step 02 →](../step-02-readings-you-can-trust/README.md)
