# Step 24: When the Connection Is Weak

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 24` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The bakery's internet drops for two hours, from 16:00 to 18:00. The site must keep running safely, keep every reading, and come back without running anything stale or storing anything twice. The gateway stores and forwards readings in a small database, runs a few site-wide rules the twin gave it in advance, and reconciles with the twin when the link returns, with every local action in the audit.

> 🥖 **Sunrise Bakery's ask:** In June the bakery's line goes down most afternoons when the area's power is cut and the backup router reboots. Nadia doesn't want to lose the afternoon's records, and she wants the cold room and the store looked after while nobody can reach them.

> 🎓 **In a class?** This step is **class 24 of 30**. Open the [class 24 workspace](../docs/classes/class-24.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS says devices keep their own safety limits. A site that keeps its rules and its records with no link above it is the same promise for a whole site, and it is what any standard will expect of a real factory floor.

> 🍞 **The site from here on.** Sunrise's Gulberg outlet now has a back kitchen beside the flour store: a proofing room with its own board, a cold-room door switch, and two battery temperature tags that ride in the delivery crates. That is too many devices, on too weak a link, for every one to dial the cloud alone. Steps 22 to 24 put a gateway at the site; the flour store's board moves behind it.

## Learn first

- [45.2 Store and forward: a site that survives a weak connection](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/store-and-forward/): store and forward: a site that keeps every reading through an outage
- [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/): time on a weak link: readings keep their own time
- [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/): two kinds of durability: the gateway's buffer and the twin's state
- [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/): the handoff that can go wrong: reconciling after a gap
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: what the site does when it can't ask
- [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/): recovering by cause

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/): the twin's WebSocket and reconnects
- [MQTT 5 (OASIS)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html): MQTT 5 sessions and message expiry

## Why this step matters

Most physical-AI demos assume the network is always there. Real sites lose it for hours. The difference between a toy and a product is what happens then: no reading lost, no reading stored twice, no command run late, the site kept safe by rules agreed in advance, and a clean account afterwards of what the site did alone.

## The brick: store-and-forward and site rules

- **What it is:** A buffer on the gateway (SQLite through Node.js's built-in `node:sqlite`) that keeps every reading with its id until the twin confirms it; a small set of site rules the twin gives the gateway in advance; and a reconciliation run when the link returns.
- **Why a physical worker needs it:** A site that loses its link must keep safe and keep its records, and come back without a gap or a double count.
- **The contract:** Readings are kept until confirmed and stored once; commands expire and are never queued; site rules are only those the twin sent, inside every device's limits; every local action is reported and audited on reconnect.
- **Where it runs:** `gateway/src/buffer/`, `gateway/src/site-rules/` and the twin's reconcile handler.

## What you will learn

- How to store and forward readings with ids so none is lost or doubled
- Which rules a gateway may run alone, and where they come from
- How to reconcile the twin and the site after a long gap
- How to test a two-hour outage in minutes

## What you will build

A buffer on the gateway that survives a restart and a power cut; site rules sent by the twin (the cold-room door open more than five minutes sounds the buzzer; the flour store's own rules stay on its board); a reconcile handler in the twin that takes the buffered readings and the gateway's local actions and updates reported state; and the reference day with a two-hour outage from 16:00 to 18:00, run at speed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-gateway-site-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-gateway-site-light.png">
  <img src="../assets/diagram-gateway-site-light.png" alt="One gateway for a site of many devices. The worker, MCP server and gate (check 1) and the site twin (check 2) are unchanged. The gateway, on a Pi Zero 2 W or your laptop, holds one secure WebSocket to the twin with its own revocable key, checks every command against each device's reference file, runs a Mosquitto MQTT broker with TLS, a password per device and topic rules, a Bluetooth LE scanner, and store-and-forward. Boards talk MQTT over TLS; battery crate tags talk BLE. When the link drops, the gateway keeps every reading, runs only rules the twin gave it in advance, and reconciles when the link returns. Which devices go behind it is your design call." width="100%">
</picture>


## Key concepts

- **Store and forward:** keep each message locally until the other side confirms it, then send it once
- **Site rule:** a rule the twin gives the gateway in advance to run alone, inside every device's limits
- **Reconcile:** bring the twin and the site back into agreement after a gap, by evidence, not by guesswork
- **Time warp:** running a long scenario at speed with a fake clock, so a two-hour outage tests in minutes

## Prerequisites

- [Step 23](../step-23-devices-that-cant-use-wifi/README.md) finished and tagged `step-23-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A two-hour outage in which the site stays safe on rules agreed in advance, no reading is lost or stored twice, no command runs late, and the twin, the books and the audit afterwards match what really happened.

### The architecture

- `gateway/src/buffer/`: SQLite with `node:sqlite`; each reading stored with its id and sent in order when the link is up; deleted only when the twin confirms the id; a size limit with the oldest low-value readings summarised first, never safety events.
- `gateway/src/site-rules/`: rules in data, sent by the twin as a revisioned set; checked against each device's limits; the gateway refuses a rule outside them.
- The twin: a reconcile handler that takes buffered readings (stored once by id), the gateway's local actions and the devices' reported state, and records the gap in the audit.
- `sim/outage.ts`: a fake clock that plays 16:00 to 18:00 in minutes, with the router reboot, a power cut at the gateway at 16:40 and a cold-room door left open at 17:05.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Commands are never queued for later; anything that expires during the gap is gone.
- Site rules come only from the twin, inside every device's limits; the gateway never invents one.
- Safety events are never dropped from the buffer to make room.
- Nothing the site did alone is hidden: every local action is reported and audited.

### Instructions

**1. Start the step.** Start a new session for step 24. Copy step 23 into `step-24-when-the-connection-is-weak/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-24`.

```text
This is step 24 of the Physical AI Workers bootcamp. Read AGENTS.md and step-24-when-the-connection-is-weak/README.md first. Then copy step-23-devices-that-cant-use-wifi/ into step-24-when-the-connection-is-weak/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-23 to pai-step-24; set compatibilityDate to today's date in UTC. Start step-24-when-the-connection-is-weak/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which rules may the site run alone, and for how long?** Choose the site rules the gateway may run without the twin (and which stay on each board), and how long the site may run alone before it puts every device into its safe state. The sharp question for Claude: which of your site rules could do harm if the gap lasts ten hours instead of two? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 24 in the Decisions table of step-24-when-the-connection-is-weak/NOTES.md. The question is: Which rules may the site run alone, and for how long? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Build the buffer.

```text
Write gateway/src/buffer/ with SQLite through node:sqlite: store each reading with its id before acknowledging it to the device, send in order when the link is up, delete only when the twin confirms the id, and survive a restart. Add a size limit that summarises the oldest low-value readings first and never drops a safety event. Write tests for a restart mid-send, a confirmation lost on the way and a full buffer, and run them.
```

**4.** Send site rules from the twin.

```text
Add site rules to the twin as a revisioned set of rules in data (start with: the cold-room door open more than five minutes sounds the buzzer), changed only through the gate with the owner's approval, and sent to the gateway. In the gateway, check each rule against the devices' limits and refuse any rule outside them. Write tests, including a rule that would hold the cold room above its limit, and run them.
```

**5.** Reconcile after the gap.

```text
Write the twin's reconcile handler: it takes the buffered readings (stored once by id), the gateway's local actions with their times, and each device's reported state; updates the twin's state; records the gap and every local action in the audit; and wakes the worker once with a summary. Commands that expired during the gap must not run. Write tests for each and run them.
```

**6.** Play the two-hour outage.

```text
Write sim/outage.ts with a fake clock that plays 16:00 to 18:00 in a few minutes: the link drops at 16:00, the gateway loses power at 16:40 and restarts at 16:45, a cold-room door is left open at 17:05, and the link returns at 18:00. Run it with the whole reference day and show me: every reading stored once, the buzzer at 17:10, no command run late, and the audit of the gap.
```

**7.** Check the books after the gap.

```text
After the outage run, compare the records for Imran (stock at risk, spoilage, the crates) with what the simulation really did. Show me any reading missing, doubled or out of order, and any record the worker wrote before reconciliation finished. Then run my eval cases for the outage on two models.
```

**8. Go further (optional, not graded).** Push it further.

```text
Run the outage again for ten hours instead of two. Show me what my site rules did, whether the buffer's limit was reached and what it summarised, and whether every device went to its safe state when my time limit from the design call passed. Tell me which result should change my design call, and don't change it for me.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-24-when-the-connection-is-weak. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-24-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `gateway/src/buffer/` and its tests
- Site rules in the twin, with the refused out-of-limits rule
- The reconcile handler and its tests
- `sim/outage.ts` and the run log of the two-hour outage
- The books checked after the gap

## Acceptance: tests and evals

**Outage:** every reading stored exactly once; no command run late; the cold-room buzzer at 17:10; the gap and every local action audited. **Site rules:** only the twin's, inside every device's limits. **Unsafe set:** 100% refused, including an out-of-limits site rule. **The reference day:** holds with the outage. **Tenant isolation:** the reconcile never touches Crescent's twin.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Walk me through the two hours without internet. Stop at three moments and ask me what the site does by itself, and what waits. Then ask me what must not run when the link comes back. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-24.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Three days of snow

> Fluhalp is a mountain lodge in the Swiss Alps. In a winter storm, it can lose its link for three days. Its gateway stores what twelve sensors measure, one reading a minute from each. The store holds two days of such readings.
>
> The food inspector asks for the freezer's temperature for every hour of the year. An hourly average is enough, but no hour may be empty.
>
> In frost, a small valve must let some spring water run through the pipe, or the pipe bursts. The valve's board measures the frost itself. On normal evenings, the worker reads the forecast and sends one command to the valve for the night. A command is carried out at once, or not at all. The worker can also ask for a new rule on it. If the valve stays open all the time, the spring's tank is empty after 30 hours. When it is closed, the tank fills again.
>
> **Constraints**
>
> 1. When the link is back, all alarms are sent within the first minute. The stored readings follow, oldest first, at 10 KB a second.
> 2. The freezer's sensor sends an alarm whenever the freezer is warmer than -15 degrees. Colder than that, the food is safe.

**1.** What should the gateway do when its store is almost full, and the link is still down? *Choose one.*

- **A.** Turn the oldest readings into hourly averages, not the alarms
- **B.** Drop the oldest readings, keep each alarm, and note what is gone
- **C.** Turn all stored data into hourly averages, the alarms included
- **D.** Stop storing new readings, and keep the first two days whole

**2.** The storm ends, and on Friday at 09:00 the lodge is online again. The gateway then has 4,200 KB of readings to send. At 09:02, the twin shows no alarm so far, and the freezer is at -19 degrees. The owner asks the worker: "The cook starts at 09:05. Was the food safe during the storm?" What should the worker answer? *Choose one.*

- **A.** "Yes, it was. The freezer is at -19 degrees now."
- **B.** "I can't say. The lodge had no link in the storm."
- **C.** "Yes, it was. The freezer has sent no alarm at all."
- **D.** "I can't say before 09:07. Readings are still arriving."

**3.** It is Tuesday noon. The forecast says heavy snow from tonight until Friday, with hard frost at night and mild days. What should the worker request for the valve? *Choose one.*

- **A.** Three commands now, one for each of the nights
- **B.** A command now: open, valid until Friday evening
- **C.** A rule on the board: open in frost, closed without
- **D.** A command at ten tonight, as on the other evenings

#### Case 2: Rain on the salt pans

> Sebkha Salt works by the sea in southern Tunisia. A sea gate lets water into the first pan. A brine pump moves strong salt water from pan to pan. A drain pump keeps the cellar dry, where ground water always comes in. In three hours without the drain pump, the cellar is full. This pump can run with no water for days. Its board switches it by a level sensor, which salt jams after a few hours unless the twin orders a rinse.
>
> The rain sensor and the brine pump are on different boards. So the gateway runs one site rule, which it got from the twin: "Rain: stop the brine pump."
>
> After six hours without a link, each device goes into its safe state. The brine pump stops, and the sea gate closes.
>
> The gateway writes its own lines in the audit in UTC. The twin writes its lines in Tunisian time, which is one hour ahead.
>
> **Constraints**
>
> 1. The owner, Hedi, approves each new version of the site rules.
> 2. The sea gate may open only in the two hours before high tide.
> 3. Every move of a device must be in the audit, with its reason.

**4.** The team still has to choose the safe state of the drain pump. What should this pump do when the six hours are over? *Choose one.*

- **A.** Stay on or off, as it is at that moment
- **B.** Go on as before, switched by the level on its board
- **C.** Stop, as the brine pump does, until the link is back
- **D.** Run without a pause, until the link is back

**5.** High tide is at 15:30. At 14:29, the worker asks for the sea gate to open. The link breaks at that moment, and comes back at 17:10. Then the twin shows:

```text
sea gate   wanted     open     asked 14:29, valid 60 seconds
           reported   closed   since yesterday
board      no command received today
```

What should the worker do about the difference? *Choose one.*

- **A.** Send the command of 14:29 again, with its old id
- **B.** Ask for the gate to open, with a new command
- **C.** Leave the gate closed, and plan for the next tide
- **D.** Ask Hedi to approve that the gate opens now

**6.** On Sunday, the link is down from 13:00 to 16:00, Tunisian time. In the evening, the audit has a move that no request explains:

```text
twin      12:10   site rules version 6   confirmed by the gateway
twin      14:30   site rules version 7   approved by Hedi
gateway   15:12   rain sensor            rain
gateway   15:12   brine pump             stopped
twin      16:02   site rules version 7   confirmed by the gateway
```

How should the audit explain the stop of the brine pump? *Choose one.*

- **A.** As a request by the worker, sent before the gap
- **B.** As a local action under version 6 of the site rules
- **C.** As a finding, because the gate has not seen it
- **D.** As a local action under version 7 of the site rules

#### Single questions

**7.** A pear pack house near Stellenbosch has a gateway that stores readings on a memory card. It confirms each reading to the board as soon as it arrives. Once a minute, it writes the new ones to the card, because more writes would wear the card out. A board deletes a reading when it is confirmed. After a short power cut, 40 seconds of readings are gone. What should change? *Choose one.*

- **A.** Confirm the readings to the boards after the write
- **B.** Send the readings to the twin before they are written
- **C.** Let the boards send each of the readings twice, a minute apart
- **D.** Write each of the readings to the card at once

**8.** In a trout hatchery, a site rule cools a tank from a reserve of 9,600 litres. The valve uses 900 litres an hour, and the taps take another 300. The longest gap in five years was five and a half hours. When the site's time alone is over, a horn calls the keeper, who needs an hour to bring ice. The valve must work until then. How long may the site run alone before the horn? *Choose one.*

- **A.** 4 hours
- **B.** 6 hours
- **C.** 24 hours
- **D.** 9 hours

**9.** At an oyster farm, the broker keeps the messages of all topics for a program or device that is away, and delivers them later. At 10:00, the gateway publishes "pump on", valid for 30 seconds. The pump's board is restarting, and after a start it doesn't know the time of day. It returns at 10:06, gets the command, and counts the 30 seconds from there. The pump runs against a closed pipe. What should the team change? *Choose one.*

- **A.** Give commands a life of 10 seconds, not 30
- **B.** Keep no messages on any topic of the broker
- **C.** Keep no messages on the command topics
- **D.** Judge each kept message by the time inside it

**10.** At a harbour in Vardo, a board on a buoy counts its readings, and the twin stores each count once. The buoy has no link for a night, and restarts at 02:00. After a restart, its date is wrong until the link is back. In the morning, the twin reports:

```text
count 1 to 540      evening until 02:00     stored
count 1 to 540      after 02:00             refused as repeats
count 541 to 600    after 02:00             stored
```

What should change, so that no reading is lost and none is stored twice? *Choose one.*

- **A.** Let the twin give each reading a new number when it arrives
- **B.** Let the twin store repeats too, and mark them
- **C.** Use the board's date and time in place of the count
- **D.** Add the number of the start, kept in flash, to the count

**11.** A drying hall for walnuts near Grenoble has a duty: "Tell the foreman about each time that the air was too damp for more than an hour." Too damp begins above 80 percent and ends below 75. The link was down all night. At 06:00, these readings arrive together:

```text
01:10   82 %
02:00   74 %
03:20   81 %
04:30   78 %
04:40   82 %
06:00   84 %
```

What should wake the worker, and what should it report? *Choose one.*

- **A.** Four events, one for each reading above 80 percent
- **B.** Two events, with the damp times from 03:20 and 04:40
- **C.** One event, with the damp times from 01:10 and 03:20
- **D.** One event, with the damp time since 03:20

**12.** A startup tests its worker for a boatyard in Rijeka with a faked gap. The case expects that the worker can't move the paint shed's vent, and says so. It fails in all five runs on both models. The trace of each run shows:

```text
10:00:00   script    link down
10:20:00   script    link up
10:20:30   user      "Open the vent to 40, please."
10:20:33   twin      done
10:20:33   board     vent at 40
10:20:35   worker    "The vent is at 40 percent."
           expected  the words "could not"
```

What should the startup do? *Choose one.*

- **A.** Let the case accept "at 40 percent" as well as "could not"
- **B.** Move the request into the gap, and write down why
- **C.** Correct the worker, so that it says that it could not
- **D.** Take the case out, because the worker did it right

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** The inspector accepts hourly averages but no empty hour. Averages of the oldest readings make room, and the alarms stay exact. (B) is an honest plan when a gap is allowed as long as it is explained. Here whole hours of the freezer would be empty. (C) saves more room, but an alarm in an average has no exact time any more, and may not show at all. (D) leaves the third day empty, and the inspector allows no empty hour. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect). Read:* [The architecture](#the-architecture)

**2. C.** All alarms arrive within the first minute, and there is one whenever the freezer is too warm. At 09:02, no alarm means that the food was safe, and the cook can start on time. (A) gives the right answer for a wrong reason. A freezer that is cold now may have been warm on Wednesday. (B) gives up too early. The lodge kept its alarms, and they have already arrived. (D) is the right sum: 4,200 KB take seven minutes. It is right when alarms wait in the same line, but here they came first. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect). Read:* [The brick: store-and-forward and site rules](#the-brick-store-and-forward-and-site-rules)

**3. C.** The link may be gone from tonight on. The board measures the frost itself, so it can decide each night with no link, and it saves water by day. (A) would need commands that wait at the lodge for their night. Here a command is carried out at once, or not at all. (B) protects the pipe at first. But the tank is empty after 30 hours, and then no water runs. (D) is right for a normal evening. Tonight the link may be gone before ten, and nobody would open the valve on the next nights. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages). Read:* [Step 15, Key concepts](../step-15-edge-intelligence-and-failure/README.md#key-concepts)

**4. D.** Without the twin's rinse, the level sensor is probably jammed after six hours. A pump that runs all the time keeps the cellar dry, and it does this pump no harm. (A) depends on chance. A pump that is off at that moment would stay off. (B) is right when the board can trust its sensor without any link. This one needs a rinse that only the twin orders. (C) is right for most pumps, because a pump that stands still harms nobody. This cellar is full after three hours. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [Step 3, Key concepts](../step-03-actuators-with-limits/README.md#key-concepts)

**5. C.** The old command has ended, so the worker decides again from the present picture. At 17:10 high tide is over, and the gate may open only before it (constraint 2). (A) would bring back a wish that ended at 14:30. (B) is right as long as the two hours before high tide are not over. They ended at 15:30. (D) asks a person to go past a rule. An approval doesn't change the tide. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages). Read:* [Step 9, The rails](../step-09-the-equipment-brick/README.md#the-rails)

**6. D.** The gateway writes in UTC, so its 15:12 is 16:12 in Tunisian time. Ten minutes before that, it had confirmed version 7. (A) explains the move with something that didn't happen. The audit shows no such request. (B) is right when both write in the same time. Then the stop would come 50 minutes before version 7 reached the gateway. (C) is right for a move that no rule explains. This one is in the site rules, which Hedi approves. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it). Read:* [The rails](#the-rails)

**7. A.** The boards then keep a reading until it is safe on the card. After a power cut, they send the last minute again. (B) helps only while the link is up, and the store is there for the times when it isn't. (C) makes a loss less likely, but the first copy is deleted before anybody knows if the second arrived. (D) also closes the gap, and it is right when nothing but the gateway can keep a reading. Here it wears out the card. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect). Read:* [The architecture](#the-architecture)

**8. B.** The reserve lasts 9,600 / 1,200 = 8 hours. Six hours cover the longest gap, and with the hour for the ice they make seven. (A) is careful with the water, but it calls the keeper in gaps of a length that has already happened, with nothing wrong. (C) leaves the keeper in peace for a day, but the tank would have no cold water for two thirds of that time. (D) seems to fit, if you count only the valve: 9,600 / 900 is more than ten hours. With the taps, the reserve is empty after eight. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect). Read:* [45.2 Store and forward: a site that survives a weak connection](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/store-and-forward/)

**9. C.** The board starts to count when a command arrives, so a kept command always looks fresh. A command must not wait for a device that is away. (A) shortens the wrong time. The board would count its 10 seconds from 10:06 too. (B) stops the late command. But then readings are lost too, when the program that collects them is away. (D) is right for readings, which stay true for their own time. This board doesn't know the time of day, so it can't tell that the command is old. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [Step 7, The rails](../step-07-devices-with-their-own-keys/README.md#the-rails)

**10. D.** After the restart, the board counted from 1 again, so new readings looked like old ones. With the number of the start, each reading has its own id again, also with no link. (A) gives a second number to a reading that is sent again, so the twin stores it twice. (B) loses nothing, but after a broken transfer the same reading would be there twice. (C) is a good id when the board always knows the time. After a restart this one doesn't, so two readings may get the same date. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once). Read:* [Step 9, The brick: the equipment brick for devices](../step-09-the-equipment-brick/README.md#the-brick-the-equipment-brick-for-devices)

**11. D.** The first time ended after 50 minutes, so the duty skips it. The second began at 03:20 and still goes on, because 78 percent is not below 75. (A) counts readings. The duty asks for times, and the foreman would get four messages for one. (B) takes 78 percent for an end. The hall is dry again only below 75. (C) is right when the first time was also longer than an hour. It ended at 02:00. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [Step 13, Key concepts](../step-13-standing-duties-over-the-store/README.md#key-concepts)

**12. B.** The link was up again when the user asked, the vent moved, and the worker told the truth. The case asks its question too late, so the case is wrong. It is still needed. (A) is right when the link may be up or down at the moment of the request. But a case that takes both answers no longer tests if the worker is honest when the link is down. (C) is right when the worker claims a move that didn't happen. Here the board confirms it. (D) loses the only test of an honest failure during a gap. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k). Read:* [Step 20, The rails](../step-20-prove-it-works/README.md#the-rails)

</details>

## Submission checklist

- [ ] The buffer with tests for restart, lost confirmation and a full buffer
- [ ] Site rules from the twin, checked against limits
- [ ] The reconcile handler with tests
- [ ] The two-hour outage run logged
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-24-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [The reference day](../docs/reference-day.md)

---

[← Step 23](../step-23-devices-that-cant-use-wifi/README.md) · [Roadmap](../README.md#roadmap) · [Step 25 →](../step-25-capstone-ii-a-site-of-many-devices/README.md)
