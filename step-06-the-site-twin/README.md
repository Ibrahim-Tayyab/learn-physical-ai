# Step 06: The Site Twin

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 06` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The link gets a home. One Durable Object per site, the **site twin**, holds the board's WebSocket with the Hibernation API, so it costs nothing while the store is quiet, and answers pings without waking. It keeps two states, what the cloud wants (desired) and what the board says (reported), stores readings in Neon under row-level security, and becomes check 2 of the three.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk will run Sunrise's Gulberg store today and the Johar Town cold room next month, and Crescent Sweets wants the same for its Karachi store. Each site needs one place in the cloud that knows its state, holds its link and never mixes it up with another site.

> 🎓 **In a class?** This step is **class 6 of 30**. Open the [class 6 workspace](../docs/classes/class-06.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS lets agents discover devices and request actions while the device keeps its own limits. The twin is the cloud side of that bargain: one place that knows a device's state and checks every request before the device sees it.

> ⚠️ **What has been tested, and what is still owed.** On 17 December 2026 the maintainers ran the board side in Rust in QEMU on a Mac: `esp-idf-svc` 0.54.2 on ESP-IDF v5.5.5 opened a secure WebSocket with certificate checking on (ESP-IDF's certificate bundle), refused a server with the wrong certificate, reconnected with backoff after a 60-second drop, and held steady memory (about 44 KB for the TLS link). The Durable Object side was tried locally. Still owed: the board against a deployed Durable Object over the internet, in Wokwi, and on a real ESP32-S3, and QEMU on Windows. If the WebSocket won't hold on your board, use the fallback and record why in `NOTES.md`: **plain HTTPS polls to the same twin** (the board posts readings and asks for commands every few seconds, with the same envelopes, keys, expiries and certificate checks). It earns full marks; only the latency changes.

## Learn first

- [42.2 The site twin: one Durable Object per site](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-site-twin/): one Durable Object per site, holding what was reported and what was asked
- [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/): whose clock a reading uses, and what happens when the link comes back
- [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/): one Durable Object per conversation; here, one per site
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/): test it the hard way: hibernation, eviction and reconnect
- [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/): the business record lives in Neon, not in the object
- [18.9 What a tenant is](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/what-a-tenant-is/): what a tenant is, and why each site belongs to exactly one

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/): the Hibernation API, `acceptWebSocket` and `setWebSocketAutoResponse`
- [Durable Objects](https://developers.cloudflare.com/durable-objects/): Durable Objects: storage, alarms and limits
- [Neon docs](https://neon.com/docs): Neon and row-level security

## Why this step matters

A Worker forgets everything between requests, so it can't hold a board's link or remember what the vent was last told. A Durable Object can, and the Hibernation API lets it sleep between readings while the socket stays open. Splitting desired from reported state is what lets the twin answer "what is the vent doing?" truthfully when the board has been offline, and lets step 9 reconcile after a drop.

## The brick: the site twin

- **What it is:** A Durable Object per site (`site:<orgId>:<siteId>`) that holds the board's WebSocket, keeps desired and reported state with a revision number, and writes readings to Neon.
- **Why a physical worker needs it:** Agents must never talk to a board directly. The twin is where the cloud's view of a site lives, and where every command is checked against the site's real state.
- **The contract:** One twin per site, named only from verified IDs; desired and reported state with a revision that rises on every change; readings stored once in Neon with the company on every row; hibernates when quiet.
- **Where it runs:** `cloud/twin/`, bound in the same Worker as your MCP server.

## What you will learn

- How the Hibernation API keeps a WebSocket open while the Durable Object sleeps
- Why `setWebSocketAutoResponse` answers pings without waking the object, and what it saves
- How desired state, reported state and a revision make a twin honest
- How readings reach Neon under the same row-level security as the books

## What you will build

The `SiteTwin` Durable Object in your worker's Worker, reached at `/device`; desired and reported state with a revision in its storage; a `readings` table in Neon with `org_id`, `site_id` and the reading's own id, under forced row-level security; and a cross-tenant test with Crescent Sweets' look-alike store.

## Key concepts

- **Site twin:** the per-site Durable Object that holds the board's link and the cloud's view of the site's state
- **Desired state:** what the cloud wants a device to do (vent at 90°)
- **Reported state:** what the device last said it is doing, with when it said it
- **Revision:** a number that rises on every change of desired state, so a command decided on an old view can be spotted
- **Hibernation:** the Durable Object leaves memory while its WebSockets stay open, and wakes when a message arrives

## Prerequisites

- [Step 05](../step-05-devices-on-the-network/README.md) finished and tagged `step-05-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Each site has one twin that holds its board's link while sleeping between readings, knows desired and reported state with a revision, stores every reading once in Neon under row-level security, and never lets one company's board reach another's twin.

### The architecture

- `cloud/twin/site-twin.ts`: the Durable Object; `acceptWebSocket` with tags, `setWebSocketAutoResponse` for ping and pong, `webSocketMessage` validating every envelope with Zod.
- State in Durable Object storage: `desired`, `reported` (each with `at`), `revision`.
- `cloud/db/`: a migration for `readings` (`org_id`, `site_id`, `reading_id`, `measure`, `value`, `unit`, `taken_at`), unique on `(org_id, reading_id)`, row-level security forced.
- Naming: the twin's name comes from the tenant helper (`site:<orgId>:<siteId>`). For now the board's company and site come from a bench-provisioned test token; step 7 replaces it with a per-device key.
- Nothing in the twin calls a model.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- The twin's name is built from verified IDs, never from anything the board or a tool sends.
- No business data kept only in the twin: readings go to Neon, which is the source of truth.
- The twin calls no model; it checks and records.

### Instructions

**1. Start the step.** Start a new session for step 6. Copy step 5 into `step-06-the-site-twin/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-06` from step 5's branch. Have Claude read the Durable Objects WebSocket Hibernation page before it writes the twin.

```text
This is step 06 of the Physical AI Workers bootcamp. Read AGENTS.md and step-06-the-site-twin/README.md first. Then copy step-05-devices-on-the-network/ into step-06-the-site-twin/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-05 to pai-step-06; set compatibilityDate to today's date in UTC. Start step-06-the-site-twin/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which state does the twin keep, and which goes to Neon?** List everything the twin knows (the link, desired and reported state, the revision, the latest reading, the stop latch as reported, recent command ids) and say for each whether it lives in the Durable Object's storage, in Neon or in both, and why. The sharp question for Claude: if the Durable Object's storage were wiped tonight, what would Nadia lose? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 06 in the Decisions table of step-06-the-site-twin/NOTES.md. The question is: Which state does the twin keep, and which goes to Neon? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the `readings` migration with forced row-level security and apply it to the `pai-step-06` branch.

```text
In cloud/db/, write a migration for a readings table: org_id, site_id, reading_id, measure, value, unit, taken_at, received_at; unique on (org_id, reading_id); row-level security enabled and forced, with USING and WITH CHECK on current_setting('app.tenant_id', true), the same pattern as my books tables. Show me the SQL, then apply it to the Neon branch pai-step-06 and show the result. Don't touch any other branch.
```

**4.** Build the twin: accept the board's WebSocket with hibernation, auto-respond to pings, validate envelopes, update reported state, store readings in Neon once each.

```text
Read the Cloudflare Durable Objects WebSocket Hibernation page. In cloud/twin/site-twin.ts, write a SiteTwin Durable Object: accept the board's WebSocket with ctx.acceptWebSocket, set setWebSocketAutoResponse for my ping and pong messages, validate each message with the Zod envelope in webSocketMessage, update reported state with its time, and store each reading in Neon once through my tenant helper. Bind it in the same Worker as my MCP server. Show me the plan first.
```

**5.** Add desired state and the revision, with a test that each change raises the revision by exactly one.

```text
Add desired state and a revision to the twin's storage, and a setDesired method that raises the revision by exactly one per change. Write Vitest tests in the Workers runtime: the revision rises by one, a duplicate reading is stored once, and the twin's name can't be built from anything the board sends. Run them.
```

**6.** Point the board at `/device` and play the reference day from 07:30 to 12:40; check Neon has one row per reading.

```text
Point board-host at /device on my step 6 Worker (deploy with cf after showing me the command) and play the reference day from 07:30 to 12:40 at 60x speed. Then query Neon on pai-step-06 and show me one row per reading, with units and times, and no duplicates.
```

**7. Go further (optional, not graded).** Prove hibernation: leave the store quiet and show in the logs that pings were answered without the object waking.

```text
Show me that hibernation works: leave the twin quiet for five minutes with the board connected and pinging. Tell me which log or metric shows the pings were answered without the object waking, and show it to me.
```

**8.** Write the cross-tenant test: Crescent Sweets' look-alike board and twin, and no reading crosses either way.

```text
Write the cross-tenant suite in cloud/tests/cross-tenant/: a Crescent Sweets look-alike site with its own board and twin, both boards sending readings at once, and assertions that no reading, state or revision crosses either way, in Neon or in either twin. Run it and show me the result.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-06-the-site-twin. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-06-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The twin and the migration
- Neon rows for the 07:30 to 12:40 readings, one per reading
- The cross-tenant suite passing

## Acceptance: tests and evals

**Tests:** Vitest in the Workers runtime covers envelope validation, revision rises, a duplicate reading stored once, and the twin's name refusing input from the board. **Cross-tenant:** passes. **The reference day:** 07:30 stored with units and time; 12:30 reported by the board and recorded by the twin.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what the twin says when the worker asked for "open" and the vent is still shut. Then ask me which of the two you should believe, and why. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-06.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Two doors and a clean room

> Farmacia Jacaranda in Pelotas mixes medicines in a clean room. Between the clean room and the corridor is a small lobby with an outer door and an inner door. Each door has a low-voltage latch and a board of its own. A board knows only its own door, and reports what the switch on the latch shows.
>
> The company has a second pharmacy across the river. It has two boards, one on a vaccine fridge and one on the door of its store room. A worker in the cloud passes on what the staff ask for.
>
> **Constraints**
>
> 1. Only one of the lobby's two doors may be unlocked at a time. A wire between the latches enforces this. But each blocked try counts as a fault, and then the room stands still for 20 minutes. So the cloud has to refuse such a request before it reaches a board.
> 2. A latch needs at most eight seconds to move.
> 3. The internet at the second pharmacy often fails. The clean room must not notice this.
> 4. The revision goes up by one when a request is accepted. A reading doesn't change it.

**1.** How many site twins does the company need, and for what? *Choose one.*

- **A.** One: a twin for the company, which sees all four boards at once
- **B.** Four: one for each board, so that no board can disturb another one
- **C.** Two: one for the clean room's two boards, one for the other pharmacy
- **D.** Two: one for the boards on doors, one for the board on the fridge

**2.** At 10:15:16, a pharmacist asks the worker whether the inner door is locked. The twin holds:

```text
                desired              reported
inner door      locked               unlocked
time            10:15:00             10:15:14
link to board   open
```

What should the worker answer? *Choose one.*

- **A.** "It was told to lock, but it is still unlocked. Please look at the latch."
- **B.** "It is being locked at this moment. Please ask me again in a few seconds."
- **C.** "I can't say. The two states differ, so the board needs a restart first."
- **D.** "It is locked. The request was accepted, and the link to the board is open."

**3.** A delivery waits in the corridor. The twin's log shows:

```text
11:00:00  worker reads: revision 30, both doors locked
11:00:03  reading: both doors locked, 21.4 degrees
11:00:04  pharmacist asks: unlock inner door
11:00:04  refused: pharmacist's sign-in has ended
11:00:06  worker asks: unlock outer door
          (decided on revision 30, valid until 11:00:30)
```

What should the twin do with the worker's request? *Choose one.*

- **A.** Hold it until the pharmacist has signed in
- **B.** Send it on to the board of the outer door
- **C.** Refuse it, because the inner door is wanted
- **D.** Refuse it, because its view is out of date

#### Case 2: Forty sample freezers

> Malabar Diagnostics in Kochi keeps blood samples in 40 freezers. One room holds them all, and each freezer has a board with a link to the site twin. The twin sleeps between messages, and the laboratory pays each time it wakes. The boards' pings are answered without waking it.
>
> A screen on the wall shows the reported state of every freezer. All readings go to Neon, and so does every request with its answer. An auditor comes every quarter, and asks which requests were refused, and why.
>
> **Constraints**
>
> 1. Each freezer needs one temperature a minute in the records.
> 2. A board that has gone silent must be noticed within two minutes.
> 3. When a link comes back, the screen must be right within five seconds. The board sends the readings of the gap within two seconds, the oldest first and the newest last. It sends the state of its stop button only when somebody presses or resets it.

**4.** For the whole room, the twin's log counts these events in an hour:

```text
pings, one every 20 s from each board          7,200
temperatures, one a minute from each board     2,400
other messages (door, power, fan, light)         600
twin's own timer, looks for silent boards      3,600
```

Which change saves the most wakes? *Choose one.*

- **A.** Temperatures come in fives, every five minutes
- **B.** The timer looks once a minute instead
- **C.** All values of a minute share one message
- **D.** Each board pings only once a minute

**5.** The link of freezer 12 was gone from 09:04 to 09:30. Then its board sends the 26 temperatures that it has saved. What should the twin do with each of them? *Choose one.*

- **A.** Store it with its own time, and leave the reported state as it is
- **B.** Store it with its own time, and set the reported state to it
- **C.** Store it only if it was too warm, and leave the reported state
- **D.** Store it with the time of arrival, and set the reported state to it

**6.** The team decides what may live only in the twin's own storage. Suppose that storage is lost one night, while all links stay open. Which of these would still be missing the next morning? *Choose one.*

- **A.** The newest temperature that each board has sent
- **B.** The state of the stop button on each freezer
- **C.** The list of the boards that are silent right now
- **D.** The refused requests, each with its reason

#### Single questions

**7.** An optician in Vaasa has a board on a lens store. It sends a reading every ten minutes, and it pings every 20 seconds. The runtime answers the pings, so the twin sleeps. The staff's page shows "offline" when the twin has had no reading for two minutes. It shows "offline" nearly all day. The staff want to know within half an hour when the board is really gone. What should change? *Choose one.*

- **A.** Show "online" for as long as the socket is still open
- **B.** Let the twin itself answer each ping, and note the time
- **C.** Send a reading every minute, and keep the two minutes
- **D.** Show "offline" after 25 minutes without a reading

**8.** A blood bank in Entebbe shows the average of a fridge's last ten readings. A reading comes every five minutes. The twin's code keeps the ten numbers in an ordinary variable. On the test bench, with a reading every second, the average was right. At the blood bank, it is always equal to the newest reading. What should the team change? *Choose one.*

- **A.** Wake the twin every second with a timer
- **B.** Send all pings to the twin's own code
- **C.** Keep the numbers in the twin's storage
- **D.** Ask the board for a reading every minute

**9.** A dental workshop in Tacna moves to another street, and takes along its only board. In the contract, each address is a site. The health office wants the temperature records of each address kept apart. How should the maker of the system handle the move? *Choose one.*

- **A.** A new site with its own twin, and the old readings stay with the old one
- **B.** The same site and twin, with the new address written over the old one
- **C.** The same site and twin, since the workshop still has the same board
- **D.** A new site with its own twin, and the old readings move over to it

**10.** In a laboratory in Batumi, everyone who opens the enzyme freezer types a reason on a small screen, in their own words. The door opens in any case. The head of the laboratory wants to know each evening which reasons don't fit the rules. Who should judge the reasons? *Choose one.*

- **A.** The board, which keeps the door shut in doubt
- **B.** The twin, with a list of the words that are allowed
- **C.** The worker, once a day, from the stored list
- **D.** The twin, with a model call for each reason

**11.** A service in Verona watches fridges for opticians. Each shop has two boards, and one twin holds both. Two companies complain that they see each other's fridges. The log shows:

```text
board of Ottica Adige     company 14   site shop-1
    -> twin "shop-1"
board of Lenti Scala      company 31   site shop-1
    -> twin "shop-1"
both shops are in the same shopping centre
```

From what should the twin's name be made? *Choose one.*

- **A.** From the serial number of the board, as the records give it
- **B.** From company and site, as the board gives them in its first message
- **C.** From company and site, as the service's own records give them
- **D.** From the site and the street address, as the contracts give them

**12.** Two pharmacies in Annaba belong to different companies, and each has one board. A test lets both boards send at the same time. The report says:

```text
                                   Pharmacy A   Pharmacy B
readings sent, IDs 1 to 100           100          100
rows in Neon                           63           37
rows that show the other's data         0            0

rule in the table: a reading's ID may appear only once
```

What should the team change? *Choose one.*

- **A.** Let the table take every row, and remove repeats at night
- **B.** Let the boards send one after the other, not at one time
- **C.** Let each ID appear once for each company, not once in all
- **D.** Let the table show each company its own rows, and no others

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** To refuse a second open door, one twin has to see both doors (constraint 1). The other pharmacy is a site of its own, and its failures stay there (constraint 3). (A) sees both doors too. But it puts both pharmacies into one object, and the clean room would share the other one's trouble. (B) is right when each board stands at a site of its own. Here the twin of one door would not know about the other door. (D) sorts the boards by what they do. The store room's door across the river would then share a twin with the clean room, which must not notice that pharmacy's failures (constraint 3). *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state). Read:* [The brick: the site twin](#the-brick-the-site-twin)

**2. A.** The board's report came 14 seconds after the request, and a latch needs at most eight (constraint 2). So something holds the latch, and a person has to look. (B) is right in the first eight seconds after a request. They were over before the last report came. (C) gives up a fact that the twin has: the switch on the latch shows "unlocked". A restart wouldn't free a latch that is stuck. (D) takes the wish for the fact. An accepted request says what the cloud wants, not what the latch has done. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state). Read:* [Key concepts](#key-concepts)

**3. B.** The one request in between was refused, and a reading doesn't count. So the revision is still 30 (constraint 4), and both doors are locked. (A) gives a refused request a place in the queue. The delivery would wait for something that nobody may do now. (C) is right when the inner door has been unlocked, or is about to be. That request was refused. (D) is right when another request was accepted after 11:00:00. Then the revision would be 31. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [Key concepts](#key-concepts)

**4. B.** The timer wakes the twin 3,600 times an hour. Once a minute makes 60, which saves 3,540 and still finds a silent board in time (constraint 2). (A) saves 1,920 wakes. The records stay complete, but the screen falls behind. (C) is worth doing as well, but it saves at most the 600 other messages. (D) changes nothing in the bill, because pings don't wake the twin. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state). Read:* [Key concepts](#key-concepts)

**5. B.** The newest temperature comes last, after two seconds at most. So the reported state ends on the right value, and the screen is right in time (constraint 3). (A) is right when the board sends its newest reading first, and the gap after that. Here the screen would go on showing the temperature of 09:04. (C) leaves holes in the records. They need every minute (constraint 1). (D) makes 26 readings look as if they were all taken at 09:30. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once). Read:* [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/)

**6. B.** A board sends its stop button only when somebody presses or resets it (constraint 3). Until then, nothing tells the twin again, so this state has to be kept in Neon as well. (A) comes back with the next message from each board, and it is in Neon too. (C) can be made again within two minutes, from the boards that report and those that don't. (D) would be missing if the twin alone kept them. Here every request goes to Neon with its answer, and the auditor can read it there. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state). Read:* [The rails](#the-rails)

**7. D.** In 25 minutes, two readings have failed to come. That is within the half hour, and the twin can go on sleeping. (A) trusts a socket that can stay open for a while after the board has lost its power. (B) is right when the staff must know within a minute. It would wake the twin about 4,300 times a day. (C) gives a right page too, but with ten times as many wakes, for a store that changes slowly. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state). Read:* [Key concepts](#key-concepts)

**8. C.** Between readings the twin goes to sleep and leaves memory, and the variable is empty when it wakes. Its storage stays. (A) may keep the variable alive, but the blood bank pays for it day and night. A new version of the code would still empty it. (B) has the same effect and the same price: the twin stays awake, just to remember ten numbers. (D) is right when the average has to follow the fridge more closely. The twin would still sleep between two readings. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state). Read:* [Key concepts](#key-concepts)

**9. A.** A twin belongs to a site, not to a board, and here a site is an address. The old readings were taken at the old one. (B) would show years of readings under an address where they were never taken. (C) is right when the workshop stays, and only the parts change. A board can come and go without a new twin. (D) looks tidy, but then the old address has no records left for the health office. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state). Read:* [The brick: the site twin](#the-brick-the-site-twin)

**10. C.** To judge free text is work for a model, and the answer has time until the evening. So the worker does it, away from the path of the readings. (A) would change the rule, because the door opens in any case. And the board can't understand the words. (B) is right when people pick from a fixed list. In free text, the same reason comes in a hundred forms. (D) would get answers sooner, but nobody needs them sooner. The twin should check and record with plain code, and never wait for a model. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [The rails](#the-rails)

**11. C.** Two companies may use the same name for a site, so the company belongs in the twin's name. The records are verified, and a board's words are not. (A) keeps the companies apart, because no two boards share a serial number. But it gives each shop two twins, one for each board. (B) has the right parts, but a board could then name another company, and reach its twin. (D) works for most shops. These two have the same address, so their boards would still meet. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart). Read:* [The rails](#the-rails)

**12. C.** Both boards count from 1. For each ID, the first row wins, and the other pharmacy's row is thrown away. So the company belongs in that rule. (A) can't tell a real repeat from another company's row. It would throw away the same rows, only later. (B) makes it worse. The IDs of the first board stay in the table, so all rows of the second would be refused. (D) is right when a company sees rows of another one. The report shows none, so this wall already stands. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart). Read:* [The architecture](#the-architecture)

</details>

## Submission checklist

- [ ] The `SiteTwin` Durable Object with hibernation and auto-response
- [ ] Desired and reported state with a revision, and tests
- [ ] The `readings` table with forced row-level security, unique on the reading id
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-06-done` and pushed to your fork.

## References

- [Durable Objects: WebSockets](https://developers.cloudflare.com/durable-objects/best-practices/websockets/)
- [The reference day](../docs/reference-day.md)

---

[← Step 05](../step-05-devices-on-the-network/README.md) · [Roadmap](../README.md#roadmap) · [Step 07 →](../step-07-devices-with-their-own-keys/README.md)
