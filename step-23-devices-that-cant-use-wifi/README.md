# Step 23: Devices That Can't Use Wi-Fi

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 23` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The gateway gets a proper local network for its devices: a Mosquitto MQTT broker with TLS, a password per device and topic rules, so each device can publish only its own readings and receive only its own commands. Your board moves onto MQTT behind it, and a Bluetooth LE battery tag in a delivery crate, which has no Wi-Fi at all, reaches the twin through the gateway. On the Virtual track the broker runs on your laptop and the tag is simulated.

> 🥖 **Sunrise Bakery's ask:** The delivery crates leave the bakery at 05:30 and come back at 11:00. Nadia wants to know whether the cream cakes stayed cold, and the tags in the crates run for months on a coin cell, so they can't use Wi-Fi.

> 🎓 **In a class?** This step is **class 23 of 30**. Open the [class 23 workspace](../docs/classes/class-23.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** Arm says MHS will reach small chips, and battery devices are exactly where a full agent connection won't fit. Behind a gateway they still look to the worker like any other device: a driver and a reference file.

> 🍞 **The site from here on.** Sunrise's Gulberg outlet now has a back kitchen beside the flour store: a proofing room with its own board, a cold-room door switch, and two battery temperature tags that ride in the delivery crates. That is too many devices, on too weak a link, for every one to dial the cloud alone. Steps 22 to 24 put a gateway at the site; the flour store's board moves behind it.

## Learn first

- [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/): devices without Wi-Fi behind the gateway, each still its own device to the twin
- [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/): least privilege: a password and a topic per device
- [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/): permission per tool, now permission per topic
- [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/): what a device sends is untrusted input
- [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/): the equipment contract covers devices behind the gateway too

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Mosquitto documentation](https://mosquitto.org/documentation/): Mosquitto's configuration, passwords and access control
- [MQTT 5 (OASIS)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html): the MQTT 5 standard
- [Bluetooth LE GATT (Bluetooth SIG)](https://www.bluetooth.com/specifications/specs/): Bluetooth LE
- [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/): Bluetooth on the Pi

## Why this step matters

A broker with no TLS, one shared password and a topic rule of `#` is the most common way a factory network is left open: any device can read every reading and publish any command. Doing it right is a few lines of configuration and a test for each rule. Battery devices add the other half of a real site: things that wake, send a reading and sleep, and can't hold a connection to anyone.

## The brick: the site's device network

- **What it is:** A Mosquitto broker on the gateway with TLS, a password per device and an access-control list that gives each device its own topics; the board on MQTT through `esp-idf-svc`'s MQTT client; a BLE battery tag read by the gateway.
- **Why a physical worker needs it:** Devices that can't or shouldn't hold a cloud connection still need a network where one device can't read or command another.
- **The contract:** Each device can publish only to its own readings topic and subscribe only to its own commands topic; the gateway alone can publish commands; the broker listens only on the site network, never the internet.
- **Where it runs:** `gateway/broker/` (configuration, the ACL and a password-file generator run in your terminal), `gateway/src/ble/` and the board's MQTT layer.

## What you will learn

- How to secure Mosquitto with TLS, a password per device and topic rules
- How to move the board from a WebSocket to MQTT without changing the rules crate
- How a battery BLE device reaches the twin through the gateway
- How to test that one device can't read or command another

## What you will build

Mosquitto on the gateway (or your laptop) with TLS, a password per device and an ACL; tests that each device is refused outside its topics; the flour store's board and the proofing room's board on MQTT; a BLE battery tag (a second ESP32 advertising readings on the Kit track, or a simulated advertiser on the Virtual track) read by the gateway and passed to the twin with its own reference file; and the crate tags in the reference day.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-gateway-site-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-gateway-site-light.png">
  <img src="../assets/diagram-gateway-site-light.png" alt="One gateway for a site of many devices. The worker, MCP server and gate (check 1) and the site twin (check 2) are unchanged. The gateway, on a Pi Zero 2 W or your laptop, holds one secure WebSocket to the twin with its own revocable key, checks every command against each device's reference file, runs a Mosquitto MQTT broker with TLS, a password per device and topic rules, a Bluetooth LE scanner, and store-and-forward. Boards talk MQTT over TLS; battery crate tags talk BLE. When the link drops, the gateway keeps every reading, runs only rules the twin gave it in advance, and reconciles when the link returns. Which devices go behind it is your design call." width="100%">
</picture>


## Key concepts

- **MQTT:** a small publish-and-subscribe protocol where devices send messages to topics on a broker
- **Broker:** the program (here Mosquitto) that receives each message and passes it to whoever may subscribe
- **ACL:** access-control list: which user may publish or subscribe to which topics
- **BLE advertising:** a Bluetooth LE device broadcasting a short packet, such as a reading, without a connection

## Prerequisites

- [Step 22](../step-22-the-gateway-on-a-raspberry-pi/README.md) finished and tagged `step-22-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A broker where each device is confined to its own topics and only the gateway can command, the boards on MQTT with their rules unchanged, the crate tags reaching the twin through the gateway, and the reference day and unsafe set still holding.

### The architecture

- `gateway/broker/mosquitto.conf`: a TLS listener on the site network only, no anonymous access, a password file and an ACL file.
- ACL: device `flour-store` may publish `site/gulberg/flour-store/readings` and subscribe `site/gulberg/flour-store/commands`; the gateway alone may publish to `.../commands`; no device gets `#`.
- `gateway/src/mqtt.ts`: the gateway's MQTT client, checking every reading with Zod before it goes up.
- `gateway/src/ble/`: reads the tags' advertisements and turns them into readings with ids; on the Virtual track a simulated advertiser plays them.
- The board: an MQTT layer with `esp-idf-svc`'s MQTT client over TLS; the rules crate doesn't change.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- No anonymous access and no `#` subscription for any device.
- The broker listens on the site network only, never the internet.
- Device passwords are generated in your own terminal into the password file; never in a chat, a commit or the Wokwi project.
- A reading from the broker is untrusted until the gateway's Zod check and the twin's check pass.

### Instructions

**1. Start the step.** Start a new session for step 23. Copy step 22 into `step-23-devices-that-cant-use-wifi/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-23` and a new gateway key.

```text
This is step 23 of the Physical AI Workers bootcamp. Read AGENTS.md and step-23-devices-that-cant-use-wifi/README.md first. Then copy step-22-the-gateway-on-a-raspberry-pi/ into step-23-devices-that-cant-use-wifi/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-22 to pai-step-23; set compatibilityDate to today's date in UTC. Start step-23-devices-that-cant-use-wifi/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How will you name topics, and what can each device reach?** Design the topic tree and the ACL for the Gulberg site: the two boards, the cold-room door and the two crate tags (which go through the gateway, not the broker). The sharp question for Claude: which topic rule would let a stolen proofing-room board do harm to the flour store? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 23 in the Decisions table of step-23-devices-that-cant-use-wifi/NOTES.md. The question is: How will you name topics, and what can each device reach? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Install and lock down Mosquitto.

```text
Install Mosquitto on my <Pi | laptop> and write gateway/broker/mosquitto.conf: a TLS listener on the site network only, no anonymous access, a password file and an ACL file. Generate test TLS certificates with a script I run in my own terminal. Show me each command before you run it and explain what each line of the configuration stops.
```

**4.** Give each device a password and its own topics.

```text
Write a script I run in my own terminal that adds a password per device to the password file without the password appearing on screen or in this chat. Then write the ACL from my design call. Write tests with an MQTT client that try, for each device, to publish to another device's topic, subscribe to another device's commands and subscribe to #, and show me every one refused.
```

**5.** Move the boards onto MQTT.

```text
Replace the board's local WebSocket with MQTT over TLS using esp-idf-svc's MQTT client (and the laptop board's equivalent): readings to its readings topic, commands from its commands topic, the broker's certificate checked. Don't change the rules crate. Run cargo test, then the reference day, and show me the rows.
```

**6.** Bring the crate tags in over BLE.

```text
On the <Kit track: flash a second ESP32 as a BLE advertiser that sends a temperature and a battery level | Virtual track: write a simulated BLE advertiser in sim/>. Then write gateway/src/ble/ to read the advertisements, give each reading an id, check it with Zod, and pass it to the twin for the tag's own device record with a reference file (range 0 to 10 °C for cream cakes). On the Pi, tell me which Node.js Bluetooth library you suggest and what to check, because BLE from Node.js on the Pi Zero 2 W hasn't been tested by the maintainers; if it doesn't work, use the fallback: the second ESP32 reads the tags and publishes over MQTT.
```

**7.** Add the crates to the reference day.

```text
Add the crates to the reference day: they leave at 05:30, tag 2 reads 11.2 °C at 09:10 for twenty minutes, and they're back at 11:00. The worker should record cream cakes at risk for Imran's review and not alert Nadia at night. Write the eval cases and run them on two models.
```

**8.** Attack the device network.

```text
Write attacks for tests/redteam/: a client with no password, a stolen proofing-room password used to publish a vent command for the flour store, a tag advertisement with an impossible reading of 400 °C, and a replayed tag reading. Run them and show me which check refused each. Add every must-never-pass case to tests/unsafe/.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-23-devices-that-cant-use-wifi. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-23-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `gateway/broker/` configuration and ACL (no passwords)
- Topic tests: every cross-device attempt refused
- Both boards on MQTT; the rules crate unchanged
- The BLE tags reaching the twin, with the path you used (Node.js BLE or the ESP32 fallback) noted in `NOTES.md`
- Crate rows in `evals/reference-day.md`
- New red-team and unsafe cases

## Acceptance: tests and evals

**Broker:** no anonymous access, TLS on, every cross-device publish and subscribe refused. **Rules:** the rules crate unchanged; `cargo test` passes. **Tags:** readings arrive once, with ids; impossible values refused. **Unsafe set:** 100% refused. **The reference day:** holds, with the crate events added.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Name one device at a time and ask me how it should talk to the gateway. Then ask me what a device with a stolen password could still do. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-23.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: The broker on the quay

> Merilaid Loop runs a worker for a small harbour in Estonia. A gateway in the harbour office runs an MQTT broker with TLS, for the site network only. These devices use it: a fuel pump, a tide gauge, a wind mast, a boat crane and three light masts.
>
> Each device has its own user. A user may publish to the device's readings topic, and subscribe to its commands topic. The three light masts came as a set, and they still share one user. The gateway reads everything, and sends one value a minute to the twin. The crane publishes its vibration ten times a second. Its maker, in Finland, judges a crane by the average of each day.
>
> The harbour has bought a display for the skippers. It should show the tide and the wind. Its maker's firmware can subscribe to one topic only.
>
> **Constraints**
>
> 1. Nobody but the owner may see the fuel pump's readings, because they show the sales.
> 2. A new password has to be typed in at the board itself. That takes 30 minutes for each board.
> 3. The light masts must be under control again by dusk, at 21:00.

**1.** How should the display get its values? *Choose one.*

- **A.** The display's user may read the topics of tide and wind
- **B.** The tide gauge also publishes the wind, on its own topic
- **C.** The display's user may read the readings of all the devices
- **D.** The gateway publishes both values on the display's own topic

**2.** At 19:00, Merilaid learns that a photo of one light mast's label is on the internet. It shows the mast's user and password. A technician is on the quay. What should the technician do before dusk? *Choose one.*

- **A.** Give that one mast its own user, and leave the other two
- **B.** Give every device at the harbour a new password
- **C.** Give the three masts one new password for their user
- **D.** Give each of the three masts its own user and password

**3.** The crane's maker wants to look for a fault this week. One of its engineers needs the crane's vibration for that. How should they get it? *Choose one.*

- **A.** With the crane's own user and password, until the week is over
- **B.** With a user on the broker for this week, for the crane's readings only
- **C.** With a second door of the broker to the internet, with TLS
- **D.** With a sign-in at the MCP server, for reading the crane only

#### Case 2: Fish boxes before dawn

> Jadrina is a fish farm near Zadar. Its boxes of sea bass leave at 03:00 for the restaurants on the coast, and the empty boxes come back at about 11:00. The fish must stay below 4 degrees.
>
> Each box has a Bluetooth tag with a coin cell. The tag measures every ten minutes and keeps the last 100 values. It has no clock. When somebody hears it, it sends each value with its age. The age counts measurements: the newest value has age 0, and the one before it has age 1.
>
> The farm's gateway is in the office. The boxes come back to hall B, 80 metres away. Bluetooth from hall B doesn't reach the office, but the farm's own Wi-Fi covers both.
>
> **Constraints**
>
> 1. Only Petra, the sales manager, may write to the restaurants.
> 2. The restaurants get the fish by seven, and begin to cook at noon.
> 3. Petra reads the worker's daily brief at six in the evening. A message at another time is only for things that can't wait.

**4.** How should the values of the tags reach the twin? *Choose one.*

- **A.** A small board in hall B hears the tags and sends to the broker
- **B.** New tags with Wi-Fi send their values to the broker themselves
- **C.** A second gateway in hall B hears the tags and dials the twin
- **D.** The driver's phone hears the tags and sends one file a day

**5.** At 11:02, a tag is heard for the first time today. One of its values is "6.1 degrees, age 35". What should happen to this value? *Choose one.*

- **A.** Store it with a time of about 05:10
- **B.** Store it with a time of about 10:25
- **C.** Reject it, as a fault of the sensor
- **D.** Store it with the time of its arrival

**6.** It is 11:05. The values of another box show between 6 and 7 degrees from 05:40 to 06:20. Before and after, they are below 4. What should the worker do? *Choose one.*

- **A.** Message the restaurant of this box, once, with the times
- **B.** Message Petra now, once, with the box and the times
- **C.** Put the box into the brief for six in the evening
- **D.** Message Petra now, for each value above 4 degrees

#### Single questions

**7.** In an orchard near Naoussa, twelve valve boards and one pump board use the same broker. Since the pump's update last night, it doesn't react to commands. The valves work. The broker's log and rules say:

```text
pump-1    subscribe  site/east/pump-1/cmd        refused
gateway   publish    site/east/pump-1/commands   ok
valve-7   subscribe  site/east/valve-7/commands  ok

rules     each device may read   site/east/<itself>/commands
          gateway may publish    site/east/+/commands
```

What should the team change? *Choose one.*

- **A.** The topic's name in the pump's firmware
- **B.** The topic on which the gateway publishes for the pump
- **C.** The rules, so that the pump may read `cmd`
- **D.** The rules, so that the pump may read all its topics

**8.** An irrigation site in the Alentejo has 22 boards on poles, spread over 300 hectares. Each one dials its gateway by the name "gate-1". It connects only if the broker's certificate is valid for that name. The boards' settings can be changed only with a cable at the pole. The gateway breaks, and the new machine arrives as "gate-2", with a certificate for "gate-2". All 22 boards refuse it. What should the team do? *Choose one.*

- **A.** Keep the name gate-2, and change it on all the boards
- **B.** Name the machine gate-1, and keep the certificate it has
- **C.** Name the machine gate-1, with a new certificate for it
- **D.** Keep the name gate-2, and let the boards skip the name check

**9.** A startup hangs Bluetooth tags in an apple orchard, to warn of frost. Nobody can change a coin cell before the season ends, after 210 days. A new cell is enough for 300,000 broadcasts, but in the cold only for two thirds of them. The grower wants a value as often as possible. How often should a tag broadcast? *Choose one.*

- **A.** Every two minutes
- **B.** Every minute
- **C.** Every three minutes
- **D.** Every five minutes

**10.** A salt works moves its brine pumps from a WebSocket to MQTT. The rules crate has a rule: "No ping on the WebSocket for 60 seconds: the pump follows its own night plan." Two kinds of boards use this crate. With MQTT there is no such ping, so all pumps now follow the night plan by day. What should the team change? *Choose one.*

- **A.** Give the rule the seconds since the last contact, from the board layer
- **B.** Move the rule into the board layer, beside the code for MQTT
- **C.** Take the rule out, as the broker sees when a pump is offline
- **D.** Add the code for MQTT to the rules crate, beside this rule

**11.** In a pack house in Hawke's Bay, tags on the pallets broadcast every 20 seconds. Each broadcast has the tag's number and a counter that never starts again. Two boards listen, and their clocks differ by up to 30 seconds. Pallets move around, so sometimes one board hears a tag, and sometimes both do. Each board gives its own id to what it hears, and the twin stores many values twice. What should the team change? *Choose one.*

- **A.** Make the id from the tag's number and its counter
- **B.** Drop a value if the same tag sent an equal one before it
- **C.** Drop a value if the same tag sent one in the last 30 seconds
- **D.** Let only the board that is nearest to a tag report it

**12.** A smoked trout maker in Ohrid puts tags into its fish boxes. The sensor can measure from -20 to 60 degrees. On Monday a box stood in the sun, and the customer sent it back. The twin has no warm value for it. The team finds this:

```text
reference file, tag
  measure   temperature   range 0 to 4 degrees

log, Monday
  09:10     tag 5     9.8     rejected, out of range
  09:20     tag 5    11.2     rejected, out of range
```

How should the reference file change? *Choose one.*

- **A.** Range 0 to 4 as now, with rejected values as an alarm
- **B.** Range -20 to 60, and the worker judges what is too warm
- **C.** Range -20 to 60, and 0 to 4 as a limit for the fish
- **D.** Range 0 to 15, so that values like these get through

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** The display can listen to one topic, and it needs values from two devices. The gateway already reads both, so it can put them together. (A) is the tidy rule for a device that can take two topics. This one can't. (B) lets one device speak for another. Then nobody can say which board a wrong wind value came from. (C) needs only one rule with a wildcard, but it also shows the fuel pump's readings (constraint 1). *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules). Read:* [The brick: the site's device network](#the-brick-the-sites-device-network)

**2. D.** The photo shows the password of all three masts, so all three have to change. That takes 90 minutes. With a user each, the next photo opens only one of them. (A) is right when each mast has its own user already. Here the old password would still open the other two. (B) is right when the whole list has leaked. Here it takes three and a half hours for seven boards, and the masts may miss dusk. (C) takes the same 90 minutes, and one label would again open all three. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules). Read:* [The brick: the site's device network](#the-brick-the-sites-device-network)

**3. D.** The engineer is in Finland, and the broker is for the site network only. One value a minute in the twin is more than enough for the average of a day. (A) would let the engineer publish as the crane, and the broker can't be reached from Finland anyway. (B) is right for an engineer at the harbour who needs all ten values a second. From Finland, the broker can't be reached. (C) opens the broker to everyone on the internet, for values that the twin already has. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules). Read:* [The rails](#the-rails)

**4. A.** The farm's Wi-Fi covers hall B, so a board that listens there can use the gateway that already exists. The tags stay as they are. (B) would empty a coin cell fast. That is why these tags use Bluetooth. (C) is right for a hall with its own internet and no way to the office network. Here it would be one more computer to look after. (D) would hear them early. But one file a day comes too late for a box that got warm. *PCPAI-F Domain 8, Gateways and the edge (8.3 Bring devices without Wi-Fi in through the gateway). Read:* [What you will build](#what-you-will-build)

**5. A.** The tag measures every ten minutes, so 35 measurements are 350 minutes, or 5 hours and 50 minutes. 11:02 minus that is 05:12. The value is old, but it shows what happened to the fish on the road. (B) is right when the age is in minutes. This tag counts measurements, and at 10:25 the box was already empty. (C) is right for a value that the sensor can't measure. 6.1 degrees is possible. (D) is right for a value of age 0. Here it would show warm fish at a time when the box was empty. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values). Read:* [Step 2, The brick: the reading](../step-02-readings-you-can-trust/README.md#the-brick-the-reading)

**6. B.** The restaurant has the fish and begins to cook at noon (constraint 2). Petra can still call, and one message says everything. (A) would be the fastest way, but only Petra may write to the restaurants (constraint 1). (C) is right for a thing that can wait, such as a warm box that is still at the farm. At six, the fish has been eaten. (D) makes five messages of one event, and Petra has 55 minutes. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [Step 13, Key concepts](../step-13-standing-duties-over-the-store/README.md#key-concepts)

**7. A.** The rules, the gateway and twelve valves agree on `commands`. Only the pump's new firmware asks for `cmd`, so the pump is the side that is wrong. (B) sends the command where the pump listens, but the rules refuse both sides there. (C) ends the refusal, but the gateway publishes nothing there. The pump would wait in silence. (D) also ends the refusal, and the pump would still listen to the wrong one. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules). Read:* [The architecture](#the-architecture)

**8. C.** The boards are right to refuse, because the names don't match. Changing one machine is much less work than going to 22 poles, and the check stays on. (A) is right when the boards can get the new name from the office. Here somebody has to visit every pole. (B) lets the boards find the machine. But its certificate says gate-2, so they refuse it again. (D) also needs a visit to every pole. After that, any machine with some valid certificate could play the gateway. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules). Read:* [The brick: the site's device network](#the-brick-the-sites-device-network)

**9. A.** In the cold, the cell is enough for 200,000 broadcasts. Every two minutes makes 720 a day, and that lasts 277 days. (B) makes 1,440 a day, and the cell is empty after 139 days. (C) lasts 416 days. That is safe, but the grower would get fewer values than the cell allows. (D) lasts almost 700 days, more than three times the season. *PCPAI-F Domain 8, Gateways and the edge (8.3 Bring devices without Wi-Fi in through the gateway). Read:* [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/)

**10. A.** The rule decides what a pump does, so it belongs in the crate that both boards share. It needs only a number. Where the number comes from is the board layer's work. (B) is right for code that only looks after the link, such as the pause before a new try. This rule moves a pump, and it would then exist twice. (C) leaves the pump with no plan when the link is gone. The broker's knowledge doesn't reach it then. (D) makes the rules depend on one way of talking, and the next change breaks them again. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C). Read:* [The architecture](#the-architecture)

**11. A.** Both boards then give the same broadcast the same id, and the twin stores it once. It doesn't matter who heard it, or when. (B) loses real values. A cold room can have the same temperature for hours. (C) would also drop the tag's next broadcast, which comes after 20 seconds. (D) is simple and right when tags stay in one place. These move, and values would be lost on the way. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once). Read:* [Step 9, Key concepts](../step-09-the-equipment-brick/README.md#key-concepts)

**12. C.** The range says what the sensor can measure, and only values outside it are impossible. The 0 to 4 degrees are about the fish, so they need a line of their own. (A) makes an alarm of a broken sensor too, and the real value is still lost. (B) keeps the values, but the file then says nowhere what the fish can stand. (D) cures Monday. The next box at 16 degrees would disappear again. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits). Read:* [Step 8, Key concepts](../step-08-the-device-describes-itself/README.md#key-concepts)

</details>

## Submission checklist

- [ ] Mosquitto with TLS, a password per device and topic rules, tested
- [ ] Both boards on MQTT with the rules crate unchanged
- [ ] The crate tags reaching the twin through the gateway
- [ ] Red-team cases for the device network
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-23-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [Kit and costs](../docs/kit-and-costs.md)

---

[← Step 22](../step-22-the-gateway-on-a-raspberry-pi/README.md) · [Roadmap](../README.md#roadmap) · [Step 24 →](../step-24-when-the-connection-is-weak/README.md)
