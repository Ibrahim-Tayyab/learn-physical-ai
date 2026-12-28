# Step 25: Capstone II: A Site of Many Devices

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 25` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Capstone II takes your Capstone I worker onto a whole site: a small AI-native factory or warehouse floor with many devices behind a gateway, some with no Wi-Fi, on a link that drops. You write the site, build it from your bricks, price it per site-day, prove it with evals and an outage, and defend why the site needs a gateway and what the gateway can never do. It ends Milestone 6.

> 🥖 **Sunrise Bakery's ask:** The packing business from Capstone I is opening a small warehouse floor beside its line: two lines, a dry store, pallets with battery tags and a conveyor to the loading bay. It wants the whole floor watched and run safely, and it will pay per day the site runs inside its limits.

> 🎓 **In a class?** This step is **class 25 of 30** (two meetings). Open the [class 25 workspace](../docs/classes/class-25.md) for the day's plan and the prompts. In class: instructions 1 to 9. At home: the rest, the run evidence, the practice questions and `NOTES.md`. After it, submit milestone 6. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** The gateway is the main route to MHS for older machines and boards that will never run it themselves. A many-device site behind one gateway, with one adapter, is the shape you'd move to MHS when it is published.

> 🏁 **Capstone.** Graded out of 20 and passed at 14, with at least 7 of the first 10 ([SUBMITTING.md, section 9](../SUBMITTING.md)). Start a new folder from your Capstone I and your step 24 bricks.

## Learn first

- [Chapter 45. Sites, Gateways and Production Firmware](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/overview/): a site of many devices behind one gateway: the shape of your Capstone II
- [Lab 45: A site of many devices behind a gateway](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/lab/): a whole site through an outage and a firmware update, in the book's lab
- [40.8 The AI Worker factory](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-ai-worker-factory/): the AI Worker factory: the same worker, a bigger site
- [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/): choosing the right mechanism: device, gateway, twin, Workflow
- [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/): price per site-day
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): measure the outcome a client pays for
- [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/): layers of defence: now four checks

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/): the floor's jobs as Workflows
- [Mosquitto documentation](https://mosquitto.org/documentation/): the floor's broker
- [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/): the site twin

## Why this step matters

A single store proves the architecture; a whole floor proves you can sell it. Many devices, a gateway, weak links and a price per site-day are what an AI-native factory looks like from the inside, and the defence asks the question every client will: why this gateway, and what stops it becoming the weak point?

## The brick: the many-device site

- **What it is:** A new folder, `capstone-ii/`, with your Capstone I worker on a site of at least six devices behind a gateway, the device network, store-and-forward, site rules, and an outcome contract priced per site-day.
- **Why a physical worker needs it:** Real factory and warehouse floors have many devices and weak links; a worker that can't run one isn't ready for 2027's AI-native factories.
- **The contract:** The three checks and the gateway's check stay; the gateway never approves and never takes commands from the local network; the site is safe with no link and no model; every change to a shared brick is tested where it came from first.
- **Where it runs:** `capstone-ii/` at the repo root, with its own Workers (`pai-cap2-*`), Neon branch `pai-cap2`, gateway key and device passwords.

## What you will learn

- How to run a worker across a whole floor of devices behind a gateway
- How to price a site-day and measure it honestly
- How to argue for, and limit, a gateway in front of a client
- How to rehearse a Domain Switch Fork at site scale

## What you will build

By default a fictional warehouse floor for your Capstone I client: two packing lines (one is your Capstone I line), a dry store with temperature and humidity, battery tags on pallets, a conveyor to the loading bay, and a stop at each line, at least six devices behind a gateway on the Pi Zero 2 W or your laptop. You may choose another site (a cold store, a print floor, a greenhouse range) if you write the same artefacts for it.

## The capstone requirements

Build every **core** row. Then choose **at least one extra** (a second is optional) and write why it matters to your client in `CAPSTONE.md` before you build it.

| # | Requirement | Core or extra | Bricks it reuses |
| --- | --- | --- | --- |
| 1 | Your Capstone I worker on a site of at least six devices, with a reference file for each | Core | Capstone I, step 08 |
| 2 | A site reference day of at least ten timed events, including a two-hour outage | Core | Steps 01 and 24 |
| 3 | A gateway with its own key that speaks only for its devices and adds a check | Core | Step 22 |
| 4 | MQTT with TLS, a password per device and topic rules, tested | Core | Step 23 |
| 5 | At least one device with no Wi-Fi (BLE or wired) reaching the twin through the gateway | Core | Step 23 |
| 6 | Store-and-forward, site rules from the twin and reconciliation | Core | Step 24 |
| 7 | One multi-device job run as a Workflow, one command at a time per device | Core | Step 14 |
| 8 | The gate, the twin, the gateway and the board each refusing on their own; the unsafe set 100 percent refused | Core | Steps 11, 22 |
| 9 | Evals: at least 30 cases, two models, pass^5 on the high-risk ones | Core | Step 20 |
| 10 | An outcome contract and a price per site-day, committed before the first run | Core | *Sell the work* |
| 11 | A cross-tenant suite with a look-alike second site | Core | Step 07 |
| 12 | `GATEWAY.md` arguing why this site needs a gateway and what it can never do | Core | Step 22 |
| 13 | A simulated humanoid or mobile robot station behind the same contract, gate and twin | Extra | Step 14 |
| 14 | An MHS-style driver for an older machine, running on the gateway | Extra | Step 18 |
| 15 | A red team of at least eight attacks on the gateway and the device network | Extra | Steps 17 and 23 |
| 16 | An MCP App floor view with every device's state and pending approvals | Extra | Step 16 |
| 17 | Records in the books for waste, rejects or stock at risk | Extra | Step 16 |


## Key concepts

- **Site-day:** one day of a whole site's operation, the unit you price and measure
- **Four checks:** the gate, the twin, the gateway and the board, each refusing on its own
- **Floor:** the physical area of a factory or warehouse where the machines and people work
- **Single point of failure:** one part whose loss stops the whole site; your design must say what happens when the gateway is it

## Prerequisites

- [Step 24](../step-24-when-the-connection-is-weak/README.md) finished and tagged `step-24-done`, and Capstone I passed.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [SUBMITTING.md, sections 9 and 10](../SUBMITTING.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A whole site of at least six devices behind a gateway that runs its own reference day, survives a two-hour outage, refuses its whole unsafe set at four checks, passes its evals on two models, earns a price per site-day you can defend, and leaves Capstone I and step 24 still holding.

### The architecture

- `capstone-ii/firmware/`, `cloud/` and `gateway/`: the same shapes as before; one twin for the site; the gateway speaks for every device that doesn't dial the cloud itself.
- `capstone-ii/sim/`: the floor's simulated devices, the site reference day and the outage script.
- `capstone-ii/CAPSTONE.md`: the client, every device's reference file in words, the site reference day, the outcome contract and price per site-day, the requirements table with your extras and why, and what changed from Capstone I.
- `capstone-ii/GATEWAY.md`: why the site needs a gateway, what it checks, what it can never do, and what happens when it dies.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Four checks, each refusing on its own; the gateway never approves anything.
- The site is safe with no link and no model; every board keeps its own rules and stop.
- The outcome contract and price are committed before the first run.
- No real company's data, passwords or keys anywhere in the repo or the chat.

### Instructions

**1. Start the step.** Start a new session for the capstone. Create `capstone-ii/` from your Capstone I and your step 24 gateway, with its own Workers, a Neon branch `pai-cap2`, a new gateway key and new device passwords.

```text
This is step 25, Capstone II, of the Physical AI Workers bootcamp. Read AGENTS.md and step-25-capstone-ii-a-site-of-many-devices/README.md first. Then plan a new folder capstone-ii/ from capstone-i/ (the worker, the line's rules and devices) and step-24-when-the-connection-is-weak/ (the gateway, the broker, the buffer, site rules and reconcile). Name every Worker pai-cap2-<part>, plan a Neon branch pai-cap2, and give me the scripts to issue a gateway key and device passwords in my own terminal. Set compatibilityDate to today's date in UTC. List what you take from each folder, what you drop and what you rename, and wait for my approval before you create anything. Don't commit or push.
```

**2. Make your design call: What is a good site-day, and why does this site need a gateway?** Define the site-day your client pays for (what counts, what doesn't, how it is measured) and write the case for the gateway in two sentences, including what you'd do without one. The sharp question for Claude: what single failure would cost your client a whole site-day, and does your design make it less likely or more? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 25 in the Decisions table of step-25-capstone-ii-a-site-of-many-devices/NOTES.md. The question is: What is a good site-day, and why does this site need a gateway? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the site first.

```text
I've written capstone-ii/CAPSTONE.md myself: the client, at least six devices with their measures, adjustables and limits, which go behind the gateway and why, and a site reference day of at least ten timed events including a two-hour outage. Check it against the reference file shape and my Capstone I. List every limit I left out, every event no check covers, and every event with no expected result. Don't rewrite my file.
```

**4.** Plan what carries over.

```text
Make a table of every brick from capstone-i/ and step-24-when-the-connection-is-weak/: unchanged, changed or new in capstone-ii/, with the test that proves each change. Flag any change that must be made and tested in its home folder first.
```

**5.** Build the floor's devices and network.

```text
Build the floor's devices in capstone-ii/firmware/ and sim/ from CAPSTONE.md, with the broker's topic tree and ACL for every device, and the non-Wi-Fi devices through the gateway. Run the topic tests and the rules crate's tests, then run the site with the network to the cloud off and show me each device keeping its own limits.
```

**6.** Run the floor's jobs.

```text
Add the floor's standing duties and one multi-device job as a Workflow (for example, move a full pallet from line 2 to the loading bay: stop the line, check the pallet tag, run the conveyor, confirm arrival), one command at a time per device, each waiting for its report. Run my site reference day end to end and fill in evals/reference-day.md row by row.
```

**7.** Prove it: unsafe set, outage, tenancy and evals.

```text
Write the unsafe set for the floor (at least fifteen cases, including one aimed at the gateway and one at the broker) and show me each refused and by which of the four checks. Run the two-hour outage. Add a look-alike second site and run the cross-tenant suite. Write at least 30 eval cases and run them on two models with pass^5 on the high-risk cases. Then rerun Capstone I's and step 24's reference days.
```

**8.** Build your extra (a second one is optional).

```text
Here is the extra I chose from the requirements table and why it matters to my client: <your extra and reason> (and, if I have time, a second one: <optional>). Plan each, show me the plan, and wait for my approval before you build. If one is the simulated humanoid or mobile robot, keep it behind the same equipment contract, gate and twin, with its own limits and stop. When they're built, show me the evidence for each.
```

**9.** Argue the gateway, price the site-day and rehearse the defence.

```text
Read my GATEWAY.md and my outcome contract. Give me the strongest case that this site doesn't need a gateway, and the strongest case that my gateway is now the weakest point. Tell me where my site-day measure is weakest. Don't change my files. Then ask me five hard questions, one at a time, as an examiner at my capstone defence: one on why the gateway, one on what it can never do, one on the outage, one on tenancy and one on the price.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-25-capstone-ii-a-site-of-many-devices. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-25-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `capstone-ii/` with its own Workers, Neon branch, gateway key and device passwords (none committed)
- `CAPSTONE.md` and `GATEWAY.md`
- The site's `evals/reference-day.md`, every row holding, with the outage
- The unsafe report: every case refused, with which of the four checks
- The eval report on two models
- Capstone I's and step 24's reference days rerun
- Your defence video link in `NOTES.md`

## Acceptance: tests and evals

**Reference day:** every event of the site's reference day holds, with the two-hour outage. **Unsafe set:** at least fifteen cases, 100% refused at the four checks. **Evals:** at least 30 cases on two models; pass^5 on every high-risk case. **Cross-tenant:** the look-alike site is never reached. **Earlier work:** Capstone I and step 24 still hold. **Outcome:** the contract and price per site-day committed before the first run.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Play the site's safety officer. Ask me for the four checks, the one part whose failure would stop everything and the proof that a person can always stop the line. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-25.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Rooms at minus twenty

> Isbre Lager in Narvik keeps fish for exporters in six freezer rooms, and a startup runs the site. Each room has a board with Wi-Fi and five tags that only send by Bluetooth. A gateway hears the 30 tags, and passes their readings to the boards and to the twin. Each tag sends one reading a minute.
>
> Each room has one door. Its frame has a weak heater that can run all day without harm. The room's board switches it by the reading of a tag on the frame. Without this heat, the rubber freezes, and after an hour nobody can push the door open from inside.
>
> **Constraints**
>
> 1. A day is good when no room is above minus 18 for more than 15 minutes in a row. The record must also have a reading from every tag at least every five minutes.
> 2. Readings count if they reach the twin within two days. The tags themselves keep nothing.
> 3. The gateway can store 45,000 readings. Alarms have a store of their own.

**1.** At 21:00 the gateway breaks down. The last reading from the frame of room 4 was plus 6 degrees. After ten minutes without a new one, what should the board do with the heater? *Choose one.*

- **A.** Switch it on until readings from the frame come again
- **B.** Leave it in the state that the last reading asked for
- **C.** Leave it to the twin, which has the longer record
- **D.** Switch it off until readings from the frame come again

**2.** The startup is paid for each good day. Its log for four days says:

```text
Day 1  link down 08:00 to 20:00, stored readings sent at 20:40
Day 2  gateway without power 11:00 to 11:20, rooms at -21 before and after
Day 3  room 2 at -17.5 from 14:00 to 14:12, and from 16:00 to 16:10
Day 4  room 5 at -17.9 from 02:00 to 02:20
```

Which days can it put on the bill? *Choose one.*

- **A.** Days 1, 2 and 3
- **B.** Days 1 and 3
- **C.** Day 3 only
- **D.** Days 2 and 3

**3.** Road works will cut the site's internet for 30 hours. The gateway itself stays on. How should it store the readings, so that all of this time can still be paid? *Choose one.*

- **A.** Every reading of three tags in each room, and none of the others
- **B.** One average for each tag and hour, from the first hour on
- **C.** Every reading, and the oldest ones are dropped when it is full
- **D.** Every second reading of each tag, from the first hour on

#### Case 2: Three shops, one cart

> Kargada Tool Hire in Tagum lends machines from three shops. A startup's worker reads the devices there, and hands out tools at night after a manager's approval.
>
> The harbour shop has 14 boards with Wi-Fi, each with its own link to the twin. The market shop has four such boards. The airport shop has three, and an old key cabinet. The cabinet only reads job files from a shared folder, and no computer stands beside it yet.
>
> At the harbour, a night handout moves two machines. The yard door opens in 25 seconds. A cart brings the tool to the counter in 40 seconds, on a path that never touches the door.
>
> **Constraints**
>
> 1. No shop has lost its internet in the last year.
> 2. The startup can pay for one gateway this year. The contract names every device in the three shops.
> 3. A night customer waits 60 seconds at most, from the approval until the tool is there and the door is open.
> 4. The twin raises its revision only when the desired state changes.

**4.** Where should the startup put its gateway? *Choose one.*

- **A.** In none of the shops
- **B.** At the market shop
- **C.** At the airport shop
- **D.** At the harbour shop

**5.** How should the handout job move the yard door and the cart? *Choose one.*

- **A.** Command the cart, and open the door after the cart's report
- **B.** Command both at once, and go on after 40 seconds
- **C.** Command the door, and send the cart after the door's report
- **D.** Command both at once, and go on after both have reported

**6.** The harbour's record of one night shows:

```text
23:02:10  approved  cart, bring tool 211, on revision 88, until 23:07
23:02:14  reported  yard door, battery 41 percent
23:02:19  reported  counter lamp, on
23:02:24  command   cart, bring tool 211, on revision 88
```

What should the twin do with the last line? *Choose one.*

- **A.** Pass it on under the approval that it has
- **B.** Pass it on, and let the manager confirm later
- **C.** Refuse it, and ask the manager once more
- **D.** Hold it until no device has news for a minute

#### Single questions

**7.** A startup watches ten cold stores for a chain in Cork. This costs it 1,800 euros in a month of 30 days. The chain pays for each good store-day and nothing for a bad one. In the pilot, nine of ten store-days were good. The startup wants its costs back and a fifth on top. What should a good store-day cost? *Choose one.*

- **A.** 8.00 euros
- **B.** 6.00 euros
- **C.** 6.70 euros
- **D.** 7.20 euros

**8.** A parking garage in Maribor has a board at the entrance and one on each of three floors. A floor board counts only its own cars, and no board can hear another one. A gateway hears all four. Its link to the twin fails for some minutes almost every day. The entrance sign must show FULL as soon as all three floors are full. Where should this rule run? *Choose one.*

- **A.** In the twin, which gets the counts of all floors
- **B.** On the entrance board, right beside the sign
- **C.** On the gateway, in a set of rules from the twin
- **D.** In the worker, which wakes up at each new count

**9.** A bus depot in Tartu has four checks. Its team sends 20 unsafe commands in the normal way. The gate refuses 12, the twin 5, the gateway 3 and the board none. On the same commit, each of the 20 was also sent straight to the board on a bench, and none ran. What is still to do for the board's check before the release? *Choose one.*

- **A.** Send all 20 commands straight to the board
- **B.** Nothing more, as far as the board's check goes
- **C.** Make one run with the gateway's check off
- **D.** Add commands until one gets as far as the board

**10.** A locker company in Leiria has a work order from its owner: "Tuesday: move lockers 5 to 8 from their own links to the gateway." On Tuesday afternoon, lockers 5, 6 and 8 work. For locker 7, the twin says: "Refused: the gateway sends readings of a device that is listed as direct." What should be done? *Choose one.*

- **A.** Put locker 7's own key on the gateway, and send with that
- **B.** Accept every locker of this site that the gateway speaks for
- **C.** List locker 7 in the twin as a device behind the gateway
- **D.** Keep refusing, until somebody finds out who moved locker 7

**11.** A courier depot in Lublin finds this in the notes of its MQTT broker:

```text
14 May  09:30  board of door 4 broken and taken down
14 May  11:00  new board for door 4, with user door-4b
20 May  02:10  user door-4   publish  door-5/commands   refused
20 May  02:11  user door-4b  publish  door-4/readings   accepted
```

What should the depot do first? *Choose one.*

- **A.** Forbid the user door-4 to use any topic of door 5
- **B.** Take the user door-4 out of the password file
- **C.** Take the board with the user door-4b off the network
- **D.** Correct the topic in the settings of the new board

**12.** A startup's worker runs a parcel depot in Gdynia at night. On the simulator, 40 of 40 nights were good. On the depot's floor, 7 of 9 were good. Both bad nights had one cause, and it was repaired this morning. The client asks how well the worker does on this floor. Which sentence should the answer have? *Choose one.*

- **A.** "About 78 percent of your nights will be good from now on."
- **B.** "47 of 49 nights were good, on the simulator and on your floor."
- **C.** "7 of 9 nights here were good, and with the repair it is 9 of 9."
- **D.** "7 of 9 nights here were good, and no night has tested the repair."

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** A cold frame can lock people in, and the weak heater does no harm when it runs all day. So for this device "on" is the safe state. (B) is right for a short gap. At plus 6 the heater may be off, and after an hour the door is frozen. (C) puts the rule where a lost link can stop it. The board must be safe alone, and the twin gets the tags' readings from the same dead gateway. (D) is right for a heater that can overheat without a reading. This one can't, but a cold frame shuts people in. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [Step 3, Key concepts](../step-03-actuators-with-limits/README.md#key-concepts)

**2. B.** The readings of day 1 came within two days, and day 3 has two short warm times of less than 15 minutes each. Day 2 has a gap of 20 minutes, because the tags keep nothing (constraints 1 and 2). On day 4, room 5 was above minus 18 for 20 minutes, which is too long. (A) is right if the rooms' values before and after a gap were enough. The contract asks for a reading every five minutes. (C) would be right if late readings didn't count. They count for two days. (D) treats the lost link as worse than the lost gateway. The gateway stored day 1, but nobody heard the tags on day 2. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome). Read:* [The brick: the many-device site](#the-brick-the-many-device-site)

**3. D.** 30 tags x 60 x 30 hours = 54,000 readings, and only 45,000 fit (constraint 3). Every second one makes 27,000, with a reading every two minutes from each tag. (A) makes 32,400 and fits too, but the record needs every tag (constraint 1). (B) fits easily, but the contract asks for a reading every five minutes (constraint 1). (C) is the usual rule for an outage that nobody expected. Here the store is full after 25 hours, and the first hours would lose their proof. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect). Read:* [Step 24, The architecture](../step-24-when-the-connection-is-weak/README.md#the-architecture)

**4. C.** The old cabinet needs a computer beside it to run its driver, and the contract names it (constraint 2). All other devices already reach the twin. (A) looks right, since no line fails and most boards have Wi-Fi. But one named device would stay out of reach. (B) is right for a first trial at a small place. It would connect nothing that isn't connected now. (D) is the next best place, as one link could replace 14. But these 14 work, and the cabinet can't be reached at all. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it). Read:* [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/)

**5. D.** One after the other takes 25 + 40 = 65 seconds, and the customer waits 60 at most (constraint 3). The two paths never meet, and each device still has only one command. (A) keeps the yard shut until the tool is there, but it takes 65 seconds too. (B) is as fast, but it trusts the clock. The cart may be stuck, and only its report shows that it has arrived. (C) is right when the cart has to pass the door. Here it only costs five seconds too many. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device). Read:* [Step 14, The brick: the line job](../step-14-a-small-line-robots-on-one-job/README.md#the-brick-the-line-job)

**6. A.** The two lines between are reports, and only a change of the desired state raises the revision (constraint 4). So the approval still fits: same device, same command, revision 88, before 23:07. (B) asks for a second yes that isn't needed. If it were needed, it would have to come before the cart moves. (C) is right when the desired state has changed since the approval. Here it has not, and the customer is waiting. (D) would keep the command waiting for no reason, as reports come all night. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [Step 12, The brick: approvals and the signed resume](../step-12-a-person-approves-what-matters/README.md#the-brick-approvals-and-the-signed-resume)

**7. A.** 1,800 euros and a fifth are 2,160. Of 300 store-days, 270 are good, and 2,160 / 270 = 8. (B) divides the costs by all 300 days, so it even misses the costs when one day in ten isn't paid. (C) brings back only the costs: 1,800 / 270. (D) divides 2,160 by all 300 days. That is right when bad days are paid too. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome). Read:* [Key concepts](#key-concepts)

**8. C.** The rule needs three counts, and only the gateway and the twin have them all. The link to the twin fails almost daily, so the rule runs on the gateway, as a site rule sent in advance. (A) has all the counts, and is right when the link holds. Here the sign would be wrong for minutes almost every day. (B) is the first choice for a rule that one device can decide alone. This board doesn't know the counts of the floors. (D) spends a model on a simple sum, and depends on the same link. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [Step 24, Key concepts](../step-24-when-the-connection-is-weak/README.md#key-concepts)

**9. B.** Each check must refuse alone. In the normal way, nothing reached the board, but the bench run has already shown that it refuses all 20. The twin and the gateway still need such a run of their own. (A) is just what is missing when only the first run exists. The bench run did it, on the same commit. (C) would let commands through to the board, which the bench has shown without weakening a site. (D) looks for a hole in three checks above the board. It says nothing new about the board. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent). Read:* [The rails](#the-rails)

**10. C.** The owner ordered this move, and three of the four entries were changed. The twin's list is what is out of date for locker 7. (A) makes the twin believe that locker 7 still has its own link, and the key leaves its device. (B) ends the message too, but then the gateway could speak for a device that nobody has moved. (D) is right when a device turns up behind a gateway and nobody has planned it. Here the owner's order names locker 7. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it). Read:* [Step 22, The rails](../step-22-the-gateway-on-a-raspberry-pi/README.md#the-rails)

**11. B.** The board of door 4 was taken down on 14 May, so on 20 May somebody else is using its old password. The new board has a user of its own. (A) adds nothing, as the broker refused this already. The old password would still open every topic of door 4. (C) is right when the new board tries to command door 5. It only sends its own readings. (D) is right for a board with a typing mistake. The new board writes to the right topic. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules). Read:* [Step 23, The brick: the site's device network](../step-23-devices-that-cant-use-wifi/README.md#the-brick-the-sites-device-network)

**12. D.** The client asks about this floor, where nine nights ran. The repair came after them, so nobody has seen it work yet. (A) makes a forecast from nine nights, and the cause of both bad ones has just changed. (B) mixes two kinds of evidence, and the simulator hides the problem that the floor has shown. (C) counts two bad nights as good because of a repair. No night has run with it yet. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome). Read:* [Step 20, Key concepts](../step-20-prove-it-works/README.md#key-concepts)

</details>

## Submission checklist

- [ ] `VERIFICATION.md` for the site at all four levels of [verification](../docs/agentic-app-verification.md), with its own oracle for the site's client
- [ ] `CAPSTONE.md` and `GATEWAY.md` complete, the outcome contract committed before the first run
- [ ] Every core requirement and at least one extra, each with evidence
- [ ] The site's reference day with the outage, the unsafe set and the evals all passing
- [ ] Capstone I and step 24 rerun and holding
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-25-done` and pushed to your fork.

## References

- [SUBMITTING.md, section 9: the capstone rubric](../SUBMITTING.md)
- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)
- [The Domain Switch Fork](https://github.com/panaversity/learn-ai-native-startup/blob/main/docs/domain-switch-fork.md)
- [Safety rules](../docs/safety-rules.md)

---

[← Step 24](../step-24-when-the-connection-is-weak/README.md) · [Roadmap](../README.md#roadmap) · [Step 26 →](../step-26-updates-you-can-trust/README.md)
