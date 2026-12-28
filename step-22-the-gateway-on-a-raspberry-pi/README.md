# Step 22: The Gateway on a Raspberry Pi

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 22` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

A site of many devices gets one gateway: a small TypeScript program on Node.js that runs on a Raspberry Pi Zero 2 W, or on your laptop on the Virtual track. It dials the same site twin with its own key, speaks for the devices behind it, and adds a check at the site, while nothing above it changes: the gate and the twin still decide. You also compare the three ways a site's machines are usually reached (OPC UA, MQTT and what MHS describes) and decide which belongs where.

> 🥖 **Sunrise Bakery's ask:** Sunrise's back kitchen adds a proofing room, a cold-room door and two crate tags. Nadia wants all of it watched like the flour store, on the same bakery internet, without paying for a connection per device.

> 🎓 **In a class?** This step is **class 22 of 30**. Open the [class 22 workspace](../docs/classes/class-22.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS drivers usually run on a computer beside the machine. A gateway is that computer: it is where an MHS driver for an older machine would live, and the main route to MHS for boards that never run it on the chip.

> 🍞 **The site from here on.** Sunrise's Gulberg outlet now has a back kitchen beside the flour store: a proofing room with its own board, a cold-room door switch, and two battery temperature tags that ride in the delivery crates. That is too many devices, on too weak a link, for every one to dial the cloud alone. Steps 22 to 24 put a gateway at the site; the flour store's board moves behind it.

## Learn first

- [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/): when a site needs a gateway, and what a gateway may never do
- [34.3 How work arrives](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/): how work arrives: many sources, one door
- [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/): choosing the right mechanism for each job
- [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/): who is calling: the gateway has its own identity
- [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/): least privilege for the gateway's key

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/): setting up the Pi Zero 2 W
- [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/): the twin's WebSocket, now with a gateway on the other end
- [OPC UA (OPC Foundation)](https://opcfoundation.org/about/opc-technologies/opc-ua/): OPC UA, for comparison
- [MQTT 5 (OASIS)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html): MQTT 5, for comparison

## Why this step matters

A board per device, each with a cloud connection, is fine for one store. A site with ten or a hundred devices, some on batteries and some with no Wi-Fi, needs one place on site that speaks for them. The risk is that the gateway becomes a back door that skips the checks. This step builds it so it can't: it has its own key, it can only forward what the twin allows, and it adds a check rather than replacing one.

## The brick: the site gateway

- **What it is:** `gateway/`: a TypeScript program on Node.js 24 that holds one secure WebSocket to the site twin with its own revocable key, keeps a list of the devices it speaks for, and checks every command against each device's reference file before passing it on.
- **Why a physical worker needs it:** Many devices, one weak link and devices that can't hold a cloud connection need one place at the site that speaks for them without becoming a way round the checks.
- **The contract:** The gateway is one more check, never a replacement: the gate and the twin still decide; the gateway refuses anything outside a device's limits and anything for a device it doesn't hold; it can't take commands from the local network.
- **Where it runs:** On a Raspberry Pi Zero 2 W at the bakery (Kit track) or on your laptop (Virtual track); `gateway/` in the step root.

## What you will learn

- When a site needs a gateway and when a board should dial the cloud itself
- How a gateway connects to the twin with its own key and speaks for devices
- How to keep the twin's check above the gateway and add a check at the site
- How OPC UA, MQTT and MHS differ, and which job each fits

## What you will build

A TypeScript gateway in `gateway/` that runs on a Pi Zero 2 W or your laptop, dials the site twin with its own key, registers the devices it speaks for, checks commands against their reference files and passes readings up; the twin learns which devices are behind a gateway; the flour store's board moves behind it on the Virtual track over a local link (MQTT comes in step 23, so this step uses a simple local WebSocket); and `GATEWAY.md` with a comparison of OPC UA, MQTT and MHS for this site.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-gateway-site-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-gateway-site-light.png">
  <img src="../assets/diagram-gateway-site-light.png" alt="One gateway for a site of many devices. The worker, MCP server and gate (check 1) and the site twin (check 2) are unchanged. The gateway, on a Pi Zero 2 W or your laptop, holds one secure WebSocket to the twin with its own revocable key, checks every command against each device's reference file, runs a Mosquitto MQTT broker with TLS, a password per device and topic rules, a Bluetooth LE scanner, and store-and-forward. Boards talk MQTT over TLS; battery crate tags talk BLE. When the link drops, the gateway keeps every reading, runs only rules the twin gave it in advance, and reconciles when the link returns. Which devices go behind it is your design call." width="100%">
</picture>


## Key concepts

- **Gateway:** a small computer at the site that speaks for several devices to the cloud, and adds its own check
- **Speaks for:** the twin accepts a device's readings through the gateway only if the gateway's key is allowed to carry that device
- **Check at the site:** the gateway refuses a command that breaks a device's limits before it reaches the device, as well as the gate and twin above it
- **OPC UA:** a published industrial standard in which machines describe their data and services in a model clients can browse

## Prerequisites

- [Step 21](../step-21-capstone-i-the-physical-factory/README.md) finished and tagged `step-21-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A gateway with its own revocable key that speaks only for the devices the twin allows, refuses any command outside a device's limits, takes no commands from the local network, and leaves the flour store's reference day and unsafe set holding with the board behind it.

### The architecture

- `gateway/src/`: TypeScript on Node.js 24, Zod 4 for every message; one secure WebSocket to the twin (certificate checking on, backoff on reconnect), a device registry loaded from the twin, the reference files it checks against, and a local link to its devices.
- The twin: a new `gateway` role in its device registry; each device marked direct or behind a gateway; a gateway's key may carry only its own devices' readings and commands.
- The board: takes commands only from its gateway's local link when behind one, still checks its own limits and keeps its stop latch.
- Kit track: `gateway/deploy/` with a systemd unit for the Pi, a dedicated user with no sudo, and the key in a file only that user can read. Virtual track: the same program on your laptop.
- `GATEWAY.md`: why this site needs one, what it checks, what it can never do, and the OPC UA, MQTT and MHS comparison.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- The gateway adds a check; it never replaces the gate or the twin, and never approves anything.
- The gateway takes commands only from the twin, never from the local network or a local web page.
- The gateway's key can carry only its own devices; a device moved behind it is moved in the twin first.
- No Wi-Fi password, gateway key or device key in a file you commit, a chat or a photo of the Pi.

### Instructions

**1. Start the step.** Start a new session for step 22. Copy step 20 into `step-22-the-gateway-on-a-raspberry-pi/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-22`. Capstone I stays where it is.

```text
This is step 22 of the Physical AI Workers bootcamp. Read AGENTS.md and step-22-the-gateway-on-a-raspberry-pi/README.md first. Then copy step-20-prove-it-works/ into step-22-the-gateway-on-a-raspberry-pi/ following "Copying a step" in AGENTS.md (step 21 is a capstone in its own folder, so the chain continues from step 20): skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-20 to pai-step-22; set compatibilityDate to today's date in UTC. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which devices go behind the gateway, and which keep dialling the cloud?** For the Gulberg site (the flour store's board, the proofing room's board, the cold-room door and the two crate tags), decide which devices go behind the gateway and which stay direct, and what happens to each if the gateway itself dies. The sharp question for Claude: which device, behind the gateway, becomes less safe than it was when it dialled the cloud alone? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 22 in the Decisions table of step-22-the-gateway-on-a-raspberry-pi/NOTES.md. The question is: Which devices go behind the gateway, and which keep dialling the cloud? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Set up the gateway machine.

```text
I'm on the <Kit track with a Raspberry Pi Zero 2 W | Virtual track on my laptop>. Give me the steps to prepare it: for the Pi, Raspberry Pi OS Lite flashed with Raspberry Pi Imager, SSH with a key and no password login, Node.js 24, a dedicated user pai-gateway with no sudo, and a systemd unit that restarts the gateway; for the laptop, Node.js 24 and a folder for the gateway's key. Tell me which steps I must do by hand and never ask me to paste a password or key into this chat.
```

**4.** Give the twin a gateway role.

```text
In cloud/, add a gateway role to the twin's device registry: each device is direct or behind one named gateway; a gateway's key may carry readings and commands only for its own devices; and moving a device behind a gateway is a command through the gate, recorded in the audit. Write tests: a gateway sending a reading for a device it doesn't hold is refused, and a revoked gateway key is refused at once. Run them.
```

**5.** Write the gateway.

```text
Write gateway/ in TypeScript with Zod 4: it opens one secure WebSocket to the twin with certificate checking on and backoff on reconnect, loads its devices and their reference files from the twin, passes readings up with their ids, and checks every command against the device's limits before passing it down, refusing and reporting anything outside them. It must not listen for commands on the local network. Write tests for each of those behaviours, and run them.
```

**6.** Issue the gateway's key in your own terminal.

```text
Write a script that issues a key for the gateway with the same process as the device keys in step 07, and tell me how to run it in my own terminal so the key goes straight to the gateway's key file and never into this chat or the repo. Then show me how to check that the twin accepts the gateway and that revoking its key cuts it off.
```

**7.** Move the flour store's board behind the gateway.

```text
Move the flour store's board behind the gateway on a local WebSocket (MQTT replaces it in step 23): the board takes commands only from the gateway, still checks its own limits and keeps its stop latch in flash. Then run the whole reference day with the board behind the gateway, and the unsafe set, and show me every row and every case with which check refused it: the gate, the twin, the gateway or the board.
```

**8.** Kill the gateway in the middle of the day.

```text
Stop the gateway at 12:35, five minutes before the 37.4 °C reading, and start it again at 12:50. Show me what the board did on its own, what the twin showed as each device's state, that the 12:40 close was still refused, and that no command was run late when the gateway came back.
```

**9. Go further (optional, not graded).** Compare OPC UA, MQTT and MHS for this site.

```text
I've written a first comparison in GATEWAY.md of OPC UA, MQTT and what MHS describes, for the Gulberg site. Check each claim against the official pages (the OPC Foundation, the MQTT 5 standard, and Anthropic's and Arm's MHS pages) and mark any claim I can't support. For MHS, mark what is published, described or guessed. Don't rewrite my table.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-22-the-gateway-on-a-raspberry-pi. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-22-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `gateway/` with its tests
- The twin's gateway role and its tests
- `GATEWAY.md`: devices behind it and why, what it checks, what it can never do, the comparison
- The reference day and the unsafe set run with the board behind the gateway
- The gateway kill test at 12:35 to 12:50
- On the Kit track, the systemd unit and a photo of the Pi running (no keys in view)

## Acceptance: tests and evals

**Gateway:** carries only its own devices; refuses commands outside limits; takes nothing from the local network; a revoked key is cut off at once. **Unsafe set:** 100% refused, now with which of the four checks refused it. **The reference day:** holds with the board behind the gateway, including the gateway kill. **Tenant isolation:** a gateway can't carry Crescent's devices.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what the gateway may decide for the site and what it may not. Then ask me what happens to every device if the gateway fails. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-22.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Water for the almond rows

> Remei grows almonds on dry land near Lleida. Acequia Loop plans a worker that waters the rows. In each of 14 rows there is a soil probe. The probes have a coin cell and Bluetooth, and each one can be heard in the barn. Three valve boards hang on the barn wall and use its Wi-Fi. The pump board stands by the river, two kilometres away, with a mobile link of its own.
>
> A gateway will run in the barn. Each probe signs its readings with its own key. The gateway passes the signatures on, and the twin checks them. Each valve board also has a key, which never leaves the board.
>
> The barn is on a mobile contract. It allows two open connections at a time, and the barn's office computer needs one of them.
>
> **Constraints**
>
> 1. Remei wants no device to depend on the gateway if it can work without it.
> 2. In each month, 5 MB of the contract are left for the probes. One probe reading takes 150 bytes.
> 3. Some rows dry out alone, when a pipe is blocked. The soil dries slowly, over many hours. But Remei wants readings as often as the contract allows.

**1.** Which devices should go behind the gateway? *Choose one.*

- **A.** The valve boards and the pump board
- **B.** All of the devices, with the pump board
- **C.** The probes and the valve boards
- **D.** The 14 probes, but none of the boards

**2.** A month has 30 days. Which plan for the probe readings should Acequia Loop choose? *Choose one.*

- **A.** One reading from every probe, each ten minutes
- **B.** One reading from four probes, each ten minutes
- **C.** One average of all probes, each ten minutes
- **D.** One reading from every probe, each half hour

**3.** In August, somebody breaks into the barn and takes the gateway. The boards on the wall are still there. Which keys should Acequia Loop revoke? *Choose one.*

- **A.** The keys of the gateway and the valve boards
- **B.** The keys of the gateway and the 14 probes
- **C.** The key of the gateway, and no other
- **D.** The keys of all the devices at the site

#### Case 2: A computer in the ski room

> Refugi Pla Alt is a mountain lodge in Andorra with one keeper, Arnau. A gateway in the ski room speaks for all boards.
>
> After a power cut, the boards start by themselves, but the gateway doesn't always. Then Arnau starts it by hand. Arnau passes the ski room once an hour, day and night.
>
> The twin signs each command, and a board refuses one that was changed on the way. The boards have no clock. They count a command's time from its arrival.
>
> The drying vent got a stronger motor and version 4 of its reference file. On Monday, that motor went away for repair. The old one is back, and it breaks above 50 percent.
>
> **Constraints**
>
> 1. At 90 percent, a rule on the gateway closes the inlet of the water tank. If it stays open, the tank runs over 35 minutes later.
> 2. When the freezer door is open for five minutes, a rule on the gateway sounds a buzzer. The food stays safe for three hours.
> 3. At 70 percent humidity, a rule on the gateway opens the drying vent. Without it, wet clothes need a day longer.
> 4. The smoke hatch opens by a rule on its own board. The gateway has a copy.

**4.** The team has time to move one rule before winter. Which rule should go from the gateway to a board? *Choose one.*

- **A.** The rule for the drying vent
- **B.** The rule for the water inlet
- **C.** The rule for the freezer door
- **D.** The rule for the smoke hatch

**5.** The twin sends a signed command: "valve to 40", valid for 40 seconds. It reaches the gateway at once. But the valve's board is still finishing another move, and can take the next message only 25 seconds later. After that, it may need up to 30 seconds more before the valve can move. What should the gateway give out then? *Choose one.*

- **A.** The command, with its time still at 40 seconds
- **B.** Only a report, with the reason it was dropped
- **C.** The command, with the time of day when it ends
- **D.** The command, with its time cut to 15 seconds

**6.** On Thursday, Arnau asks for the drying vent to open to 60 percent, and nothing moves. The log shows:

```text
reference file of the vent
  twin       version 4   limit 80 %
  board      version 4   limit 80 %
  gateway    version 3   limit 50 %

gate      allowed    60 %
twin      allowed    60 %
gateway   refused    60 % is over the limit
```

What should the team do? *Choose one.*

- **A.** Let the twin tell the gateway which limit is the latest
- **B.** Take the limit check out of the gateway, as the twin has one
- **C.** Put the twin and the board back to version 3 of the file
- **D.** Load version 4 into the gateway, and let Arnau ask again

#### Single questions

**7.** A startup runs a boat crane in the harbour of Hvide Vig. Its own reference file says that a wind reading may be at most 60 seconds old. The gate and the twin refuse a lift when it is older. To practise for the Model Hardware Standard (MHS), the startup invents a specification. In it, a reference file has no place for such an age, and extra fields are not allowed. What should happen with the 60 seconds? *Choose one.*

- **A.** Keep them in its own file, out of the MHS file
- **B.** Take them out, so that both files say the same
- **C.** Add a field for them to the MHS file, in the adapter
- **D.** Put them into the description text of the MHS file

**8.** A boatyard in Pori has twelve sensor boards with Wi-Fi. Each has a direct link to the twin, and all of them work well. A new paint mixer arrives. It takes jobs only as files in a folder on a computer beside it. The founder has read about the Model Hardware Standard (MHS), and wants to be ready for it. Where should the drivers run? *Choose one.*

- **A.** The mixer's in the worker, the sensors' on their boards
- **B.** All on a gateway, as MHS needs a computer beside each device
- **C.** All as they are, until the specification of MHS is published
- **D.** The mixer's on a gateway beside it, the sensors' on their boards

**9.** At a fish farm in Kavala, the gateway breaks. The keeper puts the spare one in its place. Minutes later, the twin shows:

```text
gateway A   key active    speaks for tags 1 to 6   offline
gateway B   key active    speaks for nothing       online

09:12   from B: reading of tag 3    refused
09:12   from B: reading of tag 5    refused
```

What should the farm's admin change? *Choose one.*

- **A.** Copy the key of A to the new gateway
- **B.** Issue a new key for the new gateway
- **C.** Allow every gateway key to carry any tag
- **D.** Move tags 1 to 6 from A to B in the twin

**10.** At a salt works near Trapani, the owner made a rule: "No moves of the sea gate after 18:00." An open gate had once flooded the salt pans at night. Now the pans often have to fill until 19:00 or later. Then the tide table, which only the cloud has, asks for the gate to be closed. The audit is full of refused requests to close it. Nobody is on site after 18:00. What should the owner change? *Choose one.*

- **A.** Allow closing at any hour, and keep the rule for opening
- **B.** Let the supervisor on site approve each move after 18:00
- **C.** Allow the worker any move of the gate, but no one else
- **D.** Keep the rule, and let the worker close it before 18:00

**11.** A small oyster farm near Cancale has two boards. Both reach the twin over the farm's Wi-Fi. Each board takes one reading a minute, and its memory holds 600 readings. The internet is often down, and the longest gap in three years was seven hours. The owner has read about gateways, and asks for one. What should the startup advise? *Choose one.*

- **A.** No gateway, but more memory on both of the boards
- **B.** One gateway, but only for one of the two boards
- **C.** No gateway, because the boards can bridge such gaps
- **D.** One gateway, so that the readings survive the gaps

**12.** A pack house in Hood Vale has one gateway. Tonight it was dead from 02:00 to 05:00. Four boards with Wi-Fi are built to open their own link to the twin when the gateway is silent. Six Bluetooth tags broadcast a reading every minute and keep none. The manager must sign a record of the night. Which hours are missing in it? *Choose one.*

- **A.** None, as the tags send them later
- **B.** Three hours of the four boards
- **C.** Three hours of the six tags
- **D.** Three hours of all ten devices

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** The probes can't reach the cloud alone. Beside the office computer, the barn has one connection left, so the three valve boards must share it through the gateway. The pump has its own link. (A) forgets the probes. They have only Bluetooth, and nothing else in the barn listens to them. (B) makes one tidy list. The pump works without the gateway today, and would stop hearing the worker with it. (D) follows Remei's wish most closely. But three valve boards would need three connections, and one is left. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it). Read:* [The brick: the site gateway](#the-brick-the-site-gateway)

**2. D.** 14 probes x 48 readings x 30 days x 150 bytes are about 3 MB, which fits into the 5 MB. Each row stays visible, and the soil changes slowly. (A) would be better for Remei, but it takes three times as much, about 9 MB. (B) fits, with 2.6 MB. But ten rows would have no readings, and any row can dry out alone (constraint 3). (C) needs very little data. But one dry row disappears in an average of 14. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it). Read:* [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/)

**3. C.** The gateway holds only its own key. The probes sign for themselves, and the valve keys never leave their boards. So nothing else has been stolen. (A) is right when the thief also took the boards. They still hang on the wall, and their keys never left them. (B) is right when the gateway checks the signatures itself and holds the probes' keys. Here the twin does that. (D) is a safe habit after a theft. But it cuts off 18 devices whose keys the thief doesn't have, and even the pump. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [Step 7, The brick: device identity and command envelopes](../step-07-devices-with-their-own-keys/README.md#the-brick-device-identity-and-command-envelopes)

**4. B.** The gateway can be off for up to an hour before Arnau comes by. The tank runs over after 35 minutes (constraint 1), and the other two rules can wait an hour. (A) can fail for an hour with nothing worse than damp clothes. (C) guards something of value. But the food is safe for three hours, and Arnau restarts the gateway long before that. (D) is about people, and it is the right question to ask first. But the board already runs this rule itself. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [Step 4, The brick: the reflexes](../step-04-rules-that-need-no-model/README.md#the-brick-the-reflexes)

**5. B.** The board would count 40 seconds from the arrival, so the command would live for 65, and the valve could move after 55. The gateway can't correct that, because the board refuses a changed command. So this one is dropped and reported, and the worker can ask again. (A) is right when the gateway passes a command on at once. Here the valve could still move 15 seconds after the command's real end. (C) needs a board with a clock, and these have none. It is also a change to a signed command. (D) is the right sum, and right when the gateway may write the time itself. Here the change breaks the twin's signature, and the board refuses. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [Step 7, The rails](../step-07-devices-with-their-own-keys/README.md#the-rails)

**6. C.** The old motor is back, and it breaks above 50 percent. Version 3 fits it, so the gateway is the only one with the right limit. The twin and the board have to follow the motor. (A) is a tidy way to keep the files equal. But the twin has version 4, so it would spread the wrong limit. (B) removes the only check that protects the old motor today. (D) is right while the stronger motor is in place. At 60 percent, the old one would break. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it). Read:* [Step 8, The rails](../step-08-the-device-describes-itself/README.md#the-rails)

**7. A.** The startup's own reference file is what the gate and the twin read, so they go on refusing old readings. The adapter passes on only what the other format can hold. (B) is right when no check uses the value. Here two checks would lose their limit. (C) is right when the specification allows extra fields. This one doesn't, so such a file would break its rules. (D) helps a person who reads the file. But a description is only text, and no check acts on it. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [42.5 Where the standard plugs in, and the AI writes the adapter](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-ai-writes-the-adapter/)

**8. D.** The mixer can't run a driver, so it needs a computer beside it. Nothing published asks for a gateway in front of small boards, and Anthropic says that MHS can also run on small chips. (A) puts the mixer behind the internet link. The folder is on a computer at the yard. (B) moves twelve working links for a rule that nobody has published. (C) leaves the mixer without any driver, and nobody has given a date for the specification. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/)

**9. D.** B has a valid key, and the twin knows it. It is refused only because the twin still says that the tags belong to A. (A) would work within a minute. But two machines would share a key, and A could never be cut off alone. (B) is right for a gateway that the twin doesn't know. B's key is active and was accepted. (C) makes the next swap easy, and lets one stolen gateway speak for everything. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [The rails](#the-rails)

**10. A.** The rule should stop open gates at night, and it also stops the move that makes the pans safe. Closing does no harm, and nobody has to be there for it. (B) is a good rule while someone is there. After 18:00 the site is empty, and each request would run out. (C) also lets the worker open the gate at night, which the rule was made to prevent. (D) is safe, and right when the pans are full by 18:00. Often they still have to fill for an hour or more. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it). Read:* [Step 11, Key concepts](../step-11-owners-agents-and-the-gate/README.md#key-concepts)

**11. C.** 600 readings are ten hours, and the longest gap was seven. Both boards have Wi-Fi, so a gateway would only be one more thing that can fail. (A) sounds modest, but the memory already holds three hours more than was ever needed. (B) adds the machine, and still solves nothing that is a problem today. (D) is right when gaps last longer than the boards' memory. Seven hours need 420 readings of the 600. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it). Read:* [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/)

**12. C.** The boards spoke to the twin directly. The tags kept broadcasting, but nobody heard them, and they keep nothing to send again. (A) is right for tags that store their readings. These keep none. (B) has it the wrong way round. The boards are the ones that can reach the twin alone. (D) is right when the boards can speak only to the gateway. These have a second way. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it). Read:* [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/)

</details>

## Submission checklist

- [ ] `gateway/` with its own key, tests passing
- [ ] The twin's gateway role, with tests
- [ ] `GATEWAY.md` with the comparison
- [ ] The gateway kill test logged
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-22-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [Kit and costs](../docs/kit-and-costs.md)
- [What MHS is today](../docs/what-mhs-is-today.md)

---

[← Step 21](../step-21-capstone-i-the-physical-factory/README.md) · [Roadmap](../README.md#roadmap) · [Step 23 →](../step-23-devices-that-cant-use-wifi/README.md)
