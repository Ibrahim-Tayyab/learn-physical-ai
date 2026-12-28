# Step 09: The Equipment Brick

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 09` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The twin goes behind a contract, the way Part III put the browser and the computer behind theirs. Commands become idempotent, so a retried command never runs twice. Readings taken while the link was down are buffered on the board with their ids and original times, sent on reconnect and stored once each. The twin reconciles desired and reported state after every gap, and Milestone 2 closes with the reference day checked through the twin.

> 🥖 **Sunrise Bakery's ask:** At 14:10, when the Wi-Fi comes back, Imran will want the ten readings from the gap for his humidity review, each once and with its real time. And Nadia wants the worker to use the store the way it uses the bank: through one contract that says what it may do, not through a tangle of special cases.

> 🎓 **In a class?** This step is **class 9 of 30**. Open the [class 9 workspace](../docs/classes/class-09.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. After it, submit milestone 2. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS will reach devices through its own drivers. Putting the twin behind one equipment contract now means the worker never changes when an MHS driver arrives; only what sits behind the contract does.

> ⚠️ **What has been tested, and what is still owed.** On 17 December 2026 the maintainers ran the board side in Rust in QEMU on a Mac: `esp-idf-svc` 0.54.2 on ESP-IDF v5.5.5 opened a secure WebSocket with certificate checking on (ESP-IDF's certificate bundle), refused a server with the wrong certificate, reconnected with backoff after a 60-second drop, and held steady memory (about 44 KB for the TLS link). The Durable Object side was tried locally. Still owed: the board against a deployed Durable Object over the internet, in Wokwi, and on a real ESP32-S3, and QEMU on Windows. If the WebSocket won't hold on your board, use the fallback and record why in `NOTES.md`: **plain HTTPS polls to the same twin** (the board posts readings and asks for commands every few seconds, with the same envelopes, keys, expiries and certificate checks). It earns full marks; only the latency changes.

## Learn first

- [42.2 The site twin: one Durable Object per site](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-site-twin/): what the twin refuses, and why a retried command never runs twice
- [Lab 42: A link, a twin, and a driver Claude wrote](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/lab/): a link, a twin and a driver Claude wrote, end to end in the book's lab
- [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/): the equipment contracts: browser, computer and now devices
- [40.1 A worker made of bricks](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/a-worker-made-of-bricks/): a worker made of bricks, each behind a contract
- [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/): the handoff that can go wrong: retries and duplicates
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/): test it the hard way: drops, repeats and reorderings

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Durable Objects](https://developers.cloudflare.com/durable-objects/): Durable Object storage and alarms for reconciliation
- [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html): buffering readings in flash on the board
- [Neon docs](https://neon.com/docs): inserting once with a unique key

## Why this step matters

A link that drops will drop in the middle of something. Without idempotence a retried command moves the vent twice; without a buffer the gap is a hole in Imran's records; without reconciliation the twin believes a desired state the board never reached. The equipment contract is what lets the worker treat a flaky store like any other dependable tool.

## The brick: the equipment brick for devices

- **What it is:** An `Equipment` contract (`describe`, `read`, `request`, `status`) implemented by the twin; idempotent requests keyed by command id; the board's offline buffer; reconciliation after reconnect.
- **Why a physical worker needs it:** The worker shouldn't know about WebSockets, revisions or buffers. It asks for an outcome through a contract and gets a clear answer: done, refused (why), pending or expired.
- **The contract:** Every request has an id and runs at most once; every answer is one of done, refused, pending or expired, with a reason; buffered readings arrive with their ids and original times and are stored once; after a gap the twin reconciles and records what it found.
- **Where it runs:** The contract in `contracts/equipment`; the implementation in the twin; the buffer in the rules crate with a flash-backed store on the board.

## What you will learn

- How Part III's equipment contracts extend to physical devices
- How an idempotency key makes a retried command safe
- How to buffer readings offline with a bounded store and send them on reconnect
- How a twin reconciles desired and reported state after a gap

## What you will build

The `Equipment` contract and the twin's implementation; request ids remembered so a repeat returns the first answer; a bounded offline buffer on the board (oldest dropped first, with a count of drops) sent on reconnect; reconciliation that compares desired and reported state and records the result; and `evals/reference-day.md` updated with 07:30 and 14:00 to 14:10 through the twin.

## Key concepts

- **Equipment contract:** a typed promise the worker uses for any device: describe, read, request and status, each with a fixed set of answers
- **Idempotent request:** one that has the same effect however many times it is sent, because its id is remembered
- **Offline buffer:** readings held on the board while the link is down, sent with their original ids and times on reconnect
- **Reconciliation:** after a gap, comparing what the cloud wanted with what the board reports, and recording what differs

## Prerequisites

- [Step 08](../step-08-the-device-describes-itself/README.md) finished and tagged `step-08-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

The worker reaches the store only through an `Equipment` contract whose every answer is done, refused, pending or expired; no request runs twice; a ten-minute gap leaves no hole and no duplicate in Neon; and the twin reconciles after every reconnect.

### The architecture

- `contracts/equipment.ts`: `describe()`, `read(measure)`, `request({id, adjustable, value, lifetime_ms, revision})`, `status(id)`; results as a Zod discriminated union of `done`, `refused`, `pending`, `expired`, each with a reason.
- The twin: a table of recent request ids and their answers (in Durable Object storage, kept for at least the longest lifetime); a repeat returns the stored answer.
- The rules crate: a bounded ring buffer of readings with a drop counter; the board layer stores it in flash (NVS or a flash partition) so a reboot during a gap loses nothing.
- Reconnect: the board sends `hello` (firmware version, latch state, reference version), then the buffer oldest first; the twin stores each once, then reconciles.
- Reconciliation: for each adjustable, desired vs reported; differences recorded in the audit and shown by `status`. The twin never resends an expired command to close a gap.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- A request id runs at most once, on the twin and on the board.
- Reconciliation never resends an expired command; a difference is recorded and left for a fresh decision.
- The buffer is bounded; when full it drops the oldest and counts what it dropped, never blocking the rules.

### Instructions

**1. Start the step.** Start a new session for step 9. Copy step 8 into `step-09-the-equipment-brick/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-09`.

```text
This is step 09 of the Physical AI Workers bootcamp. Read AGENTS.md and step-09-the-equipment-brick/README.md first. Then copy step-08-the-device-describes-itself/ into step-09-the-equipment-brick/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-08 to pai-step-09; set compatibilityDate to today's date in UTC. Start step-09-the-equipment-brick/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the equipment contract in my Part III fork (../learn-composable-ai-workers/, lesson 40.7's brick) so the device contract matches its shape (direct entry through Step 00b: there is no Part III fork, so use the shape in instruction 3). Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How big should the offline buffer be, and what happens when it fills?** Choose the buffer's size (in readings and in bytes, given your free heap and flash from step 5) and what to drop when it fills (oldest, every other, or summaries). The sharp question for Claude: if the Wi-Fi is down for a whole night, what does Imran's humidity review see in the morning with your choice? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 09 in the Decisions table of step-09-the-equipment-brick/NOTES.md. The question is: How big should the offline buffer be, and what happens when it fills? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the contract first, as types, before any code uses it.

```text
Read the equipment contract in my Part III fork at ../learn-composable-ai-workers/ (find it and show me its path). If I came in directly through Step 00b and have no Part III fork, say so and use only the shape below. In contracts/equipment.ts, write a device Equipment contract with the same shape: describe(), read(measure), request({id, adjustable, value, lifetime_ms, revision}) and status(id), with results as a Zod discriminated union of done, refused, pending and expired, each with a reason. Show me the types and explain each answer before you implement anything.
```

**4.** Implement the contract in the twin, with idempotence.

```text
Implement the Equipment contract in the SiteTwin. Store each request id with its answer in Durable Object storage for at least the longest command lifetime; a repeated id returns the stored answer without sending anything to the board. Write Vitest tests: the same request sent three times reaches the board once; status(id) after an expiry says expired; a refused request stays refused on retry. Run them.
```

**5.** Add the offline buffer to the board.

```text
In the rules crate, write a bounded ring buffer of readings with the size and drop policy from my design call, and a drop counter, with cargo tests for filling, overflowing and draining in order. In board-esp32s3, back it with flash (read the pinned NVS docs first and tell me whether NVS or a raw partition fits my size); in board-host, with a file. A reboot during a gap must lose nothing.
```

**6.** Send the buffer on reconnect and store each reading once.

```text
On reconnect, have the board send hello (firmware version, latch state, reference file version) and then the buffer oldest first, each reading with its original id and taken_at. In the twin, store each once through the unique key. Run 14:00 to 14:10 on board-host and show me the ten readings in Neon with their original times and no duplicates; then send the buffer twice on purpose and show the count is still ten.
```

**7.** Reconcile after every gap.

```text
After hello, have the twin compare desired and reported state for each adjustable and record the result in the audit log (matched, or the difference). It must never resend an expired command. Write a Vitest test where desired says vent 45 from a command that expired during the gap and the board reports 90: the twin records the difference and does nothing else. Show me what status() reports.
```

**8.** Check the reference day through the twin and close Milestone 2's evidence.

```text
Run the reference day from 07:30 to 14:20 at 60x speed through the deployed twin, with the network cut from 14:00 to 14:10. Update evals/reference-day.md with rows for 07:30, 14:00, 14:03 and 14:10 (what must be true, what happened, held or failed, the log line) from the logs only, keeping the step 4 rows. Tell me which rows failed, if any.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-09-the-equipment-brick. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-09-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `contracts/equipment.ts` and the twin's implementation
- Tests for idempotence, expiry and reconciliation
- Neon rows for the 14:00 to 14:10 gap, ten readings, original times, no duplicates
- `evals/reference-day.md` with the twin's rows

## Acceptance: tests and evals

**Tests:** Vitest for the contract's four answers, idempotence and reconciliation; `cargo test` for the buffer (fill, overflow, order, reboot). **Cross-tenant:** a Sunrise request id reused by Crescent Sweets can't read or replay Sunrise's answer. **The reference day:** 07:30 and 14:00 to 14:10 hold through the twin, and every earlier row still holds.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what happens when the same command arrives twice, and what the device does with its readings when the link is down. Then ask me what the contract hides from the worker. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-09.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Nights in the drying hall

> Nordlin Laundry in Tromso dries hospital sheets in one large hall. A board measures the humidity there once a minute, and moves the roof vent by its own rules. The worker may ask for a change too. The board writes its readings to flash, and sends them to the site twin over the hall's Wi-Fi. The table in the cloud stores each reading once, under the reading's key.
>
> The building's owner switches the Wi-Fi off every night from 21:00 to 07:00. The board has room for 400 entries in flash. An entry is one line, with its key, its times and up to four values.
>
> **Constraints**
>
> 1. The hospital's record needs an entry for every ten minutes of the night. It must also show the highest humidity in them, even if that lasted only one minute.
> 2. The board restarts a few times a week, sometimes at night. Its counter then begins again at 1. Its clock has a battery of its own, and keeps the right time.
> 3. A request to the vent expires 120 seconds after it is made. When the board has run a request, it writes a note in flash, with the time.

**1.** What should the board write to flash during the night? *Choose one.*

- **A.** Every reading, and drop the oldest one when no room is left
- **B.** One line for each ten minutes, with the highest and lowest value
- **C.** Every reading, and stop saving new ones when no room is left
- **D.** Every second reading, with a count of the ones that were left out

**2.** The board has one sensor. From what should an entry's key be made, so that the cloud can store it once? *Choose one.*

- **A.** From the board's name and the time when it arrives
- **B.** From the board's name and a hash of its values
- **C.** From the board's name and the time on its own clock
- **D.** From the board's name and the number on its counter

**3.** The worker asked for the vent just before the Wi-Fi went off one evening. The logs show:

```text
20:59:52  twin    request r-71, vent to 60, sent to the board
21:00:00  twin    link lost, no answer to r-71
07:00:04  board   hello: vent at 20, last note is r-71, 20:59:58
```

At 07:01, the worker calls `status` for r-71. What should it get? *Choose one.*

- **A.** Refused, with the vent at 20 as the reason
- **B.** Done, with the time in the note as the reason
- **C.** Pending, until the vent has been looked at
- **D.** Expired, with the lost link as the reason

#### Case 2: Two windows in the spa

> The Hotel Verano in Cadiz has a spa with a steam room and a pool hall. Each room has a roof window with a board of its own. The two boards can't hear each other. Both are linked to the hotel's one site twin.
>
> The hotel's worker looks at the spa every twenty minutes, and asks for changes through the equipment contract. The twin stores each request's id with its answer. When an id comes a second time, the worker gets the stored answer back, and nothing is sent to a board.
>
> **Constraints**
>
> 1. The windows must not both be open, because guests complain about the cold draught. It is not a danger, and a minute's delay does no harm.
> 2. A window needs about three minutes to open. A switch at the end of its way tells the board that it is fully open.
> 3. The steam room's board refuses to open its window while the room is hotter than 45 degrees.
> 4. The worker is sometimes down for an hour when it is updated. The windows can also be moved by hand, at the wall.

**4.** At 10:00 the steam room was at 47 degrees. The worker asked for its window as w-10, and the board got the request. The worker then restarted, and never saw the answer. At 10:20 the room is at 41 degrees, and the worker still wants the window open. What should it send? *Choose one.*

- **A.** Nothing, until `status` says that w-10 has expired
- **B.** A request with a new id, based on the twin's state now
- **C.** A request with a new id, based on the state at 10:00
- **D.** The same request again, still under the id w-10

**5.** The worker has asked for the pool hall's window. The log shows:

```text
11:00:01  twin    both windows reported shut
11:00:02  board   request accepted, motor on
11:00:42  board   switch closed, motor off
```

At 11:01, the worker calls `status`. What should the tool's text say about the window? *Choose one.*

- **A.** It is still on its way, and will be fully open at 11:03
- **B.** The switch reports it open, but somebody should look
- **C.** It is still shut, since the board has not run the request
- **D.** It is fully open, since the switch at its end has closed

**6.** On another day, the pool hall's window is shut. The steam room is at 47 degrees, and its window has been open since 10:40. At 11:20, the worker asks for the pool hall's window to be opened. What should happen to this request? *Choose one.*

- **A.** The hotel's site twin turns it down
- **B.** The pool hall's board turns it down
- **C.** The steam room's board turns it down
- **D.** The pool hall's board runs it at once

#### Single questions

**7.** An apartment block in Oran has a water tank on its roof. People use 3,000 litres between 07:00 and 09:00, and 150 an hour after that. At 06:10, the worker asks for a refill for the morning. The link is down, and the request expires. At 08:55 the link is back, and the tank holds 2,500 litres. It fills by itself at 22:00 every day, when water costs half as much. What should the worker do now? *Choose one.*

- **A.** Record the gap, and make no new request today
- **B.** Ask for the refill again, on the tank's state now
- **C.** Call the caretaker, to open the fill valve by hand
- **D.** Send the 06:10 request once more, under its old id

**8.** A firm in Porto runs three laundry shops with nine boards. Two shops stand side by side, each with its own address and Wi-Fi. They take hot water from one tank, which can feed only two machines at a time. The third shop is across the city, with a tank of its own. How many site twins should the team set up? *Choose one.*

- **A.** Three: every shop gets one of its own
- **B.** Two: the shops side by side share one
- **C.** Nine: every board gets one of its own
- **D.** One: the firm's nine boards all share it

**9.** A school in Mendoza has a pool with one board. The caretaker switches the link off from Friday 18:00 to Monday 06:00. The board can keep 64,000 bytes in flash, and 5,000 of them are for alarms. Each reading takes 100 bytes. The school wants as many readings as possible, but none may be lost. How often should the board save one at weekends? *Choose one.*

- **A.** Every 10 minutes
- **B.** Every 6 minutes
- **C.** Every 5 minutes
- **D.** Every 8 minutes

**10.** A gym in Tartu has a board that reads the air once a minute. After a gap in the link, the log shows:

```text
last confirmed reading           00:51
link lost                        01:00
link back                        03:00
dropped by the board             0
sent after the gap               128 readings, 00:52 to 02:59
new rows in the table            120 readings, 01:00 to 02:59
ids that had a row already       8 readings, 00:52 to 00:59
```

What should the team do about the eight readings? *Choose one.*

- **A.** Leave them, since the night's record is complete
- **B.** Send all 128 again, until 128 new rows are there
- **C.** Give them new ids, and let the board send them again
- **D.** Mark 00:52 to 00:59 as a gap in the night's record

**11.** At 16:30, a swimming teacher in Izmir asks the worker: "Is it warm enough for the small children?" Water changes slowly, so each measure has its own longest age. `read` returns:

```text
measure      value    taken    counts for
pool water   29.5     16:06    30 minutes
hall air     27.0     16:25     3 minutes
```

What should the worker answer? *Choose one.*

- **A.** The water is at 29.5, and there is no fresh value for the air
- **B.** The air was at 27.0, and there is no fresh value for the water
- **C.** There is no fresh value for the water, and none for the air
- **D.** The water is at 29.5, and the hall's air is at 27.0 degrees

**12.** A startup in Accra runs one worker for forty small car washes, and each is a company of its own. The worker builds a request's id from the duty and the hour, such as `foam-0900`. So it can send the same request again after a crash. All requests go into one table with a unique id. At nine, only one car wash gets its row, and the other 39 fail. What should the startup change? *Choose one.*

- **A.** Give each of the forty car washes a database of its own
- **B.** Let the worker write the car wash's name at the start of the id
- **C.** Build each id from a random number, so that no two are the same
- **D.** Make the company, from the verified sign-in, part of the table's key

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** The night has 600 minutes, and there is room for 400 entries. Sixty lines cover the whole night, and each one still shows a peak of one minute (constraint 1). (A) is the usual rule for a full buffer, and it fits a gap of up to 400 minutes. Here the first 200 minutes of every night would be lost. (C) keeps the start of the night, but loses everything after about 03:40. (D) fits, with 300 entries. But a peak that lasts one minute may fall into a reading that was left out (constraint 1). *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once). Read:* [Instructions](#instructions)

**2. C.** The board's clock stays right through a restart (constraint 2). So the time is new for each entry, and it is the same when the entry is sent twice. (A) changes when the same entry is sent a second time, so it would be stored twice. (B) is the same for two entries with equal values, and one of them would be lost. On a quiet night, that is common. (D) is the simple way when the counter never goes back. Here it begins again at 1, so new entries would get old keys and be thrown away (constraint 2). *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once). Read:* [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/)

**3. B.** The board writes its note when it has run a request, and r-71 has one, six seconds after it was made (constraint 3). Only the answer was lost. Since then, the board has moved the vent by its own rules. (A) is for a request that a check has turned down. Nothing turned this one down. (C) is right while the request can still run. This one has run, and the vent's place in the morning can't change that. (D) is right when the board has no note of r-71. The link was lost only after the board had run it. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [The brick: the equipment brick for devices](#the-brick-the-equipment-brick-for-devices)

**4. B.** At 47 degrees, the board refused w-10 (constraint 3). That answer is stored, so the old id can only bring the refusal back. This is a fresh decision on the state at 10:20. (A) waits for something that never comes. The answer to w-10 is a refusal, and it stays one. (C) names an old revision, and the twin refuses a request that was decided on an old picture. (D) is the usual way when an answer was lost, because nothing can run twice. Here it would only return the stored refusal. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [The architecture](#the-architecture)

**5. B.** A window needs about three minutes, and this switch closed after 40 seconds (constraint 2). The report can't be true as it stands, so the text says what was reported and that it is not proved. (A) is right while the motor runs. The log shows that it went off at 11:00:42. (C) is right when the motor never started. This one ran for 40 seconds, so nobody knows where the window stands. (D) is right when the switch closes after about three minutes. Here it closed far too early, so the switch may be faulty. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [Step 2, What good looks like](../step-02-readings-you-can-trust/README.md#what-good-looks-like)

**6. A.** The two windows must not both be open (constraint 1). Only the twin knows the state of both, because the boards can't hear each other. (B) is right for a limit of the pool hall's own window. This board can't know that the other window is open. (C) never hears of the request, because it goes to another board. Its limit of 45 degrees is only about its own window. (D) is right when the other window is shut. Here guests would sit in a draught. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [Step 6, The brick: the site twin](../step-06-the-site-twin/README.md#the-brick-the-site-twin)

**7. A.** The refill was for the morning, and the morning is over. Until 22:00 people need about 2,100 litres, so the 2,500 in the tank are enough. Then it fills at half the price. (B) is right when the reason for a request still holds after the gap. Here it is gone. (C) is right when the tank would run dry before the link is back. The link is back, and there is water enough. (D) would run a decision that is almost three hours old. An expired request is never sent again. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands). Read:* [The rails](#the-rails)

**8. B.** A twin must see everything that decides whether a command is safe. The two shops use the same tank, so one twin has to count their machines together. (A) is right when nothing in one shop touches another. Here, two twins could each allow two machines, and four would draw from the tank. (C) leaves no place that knows how many machines are drawing hot water. (D) would join a shop that shares nothing with the others, so trouble there would touch all three. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state). Read:* [42.2 The site twin: one Durable Object per site](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-site-twin/)

**9. D.** The gap is 60 hours, or 3,600 minutes. Every 8 minutes gives 450 readings, which take 45,000 of the 59,000 bytes that are free for readings. (A) is safe too, with 36,000 bytes. But it gives only 360 readings, and every 8 minutes gives 90 more. (B) gives 600 readings, or 60,000 bytes. That fits into the whole flash, but not beside the alarms. (C) gives 720 readings, or 72,000 bytes, and that is more than the board has. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once). Read:* [Key concepts](#key-concepts)

**10. A.** The eight have rows with the same times, so they had arrived before the link broke. Only the confirmation was lost, and the board was right to send them again. (B) can never give 128 new rows, because every reading is stored once under its id. (C) is right when an old id is used for a new reading. These rows hold the same eight minutes, so new ids would store them twice. (D) would report a hole where there is none. The table has a row for each of these minutes. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once). Read:* [Instructions](#instructions)

**11. A.** The water's reading is 24 minutes old and counts for 30. The air's is five minutes old and counts for only three, so it says nothing about now. (B) looks only at which reading is newer. What counts is each measure's own limit. (C) is right when one short limit holds for everything. Here water has a longer one, for a good reason. (D) is right when both ages are inside their limits. The air's reading is two minutes past its own. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [Step 2, Key concepts](../step-02-readings-you-can-trust/README.md#key-concepts)

**12. D.** The same id is fine in two companies, as long as the company belongs to the key. It comes from the sign-in, so no caller can choose it. (A) is right for a customer who must be kept apart by contract. For forty small ones, one more column in the key does the job. (B) trusts a text that the worker writes. With a wrong name, it would reach another company's request. (C) ends the clash. But after a crash, the worker would make a new id, and the request would run twice. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart). Read:* [Step 6, The architecture](../step-06-the-site-twin/README.md#the-architecture)

</details>

## Submission checklist

- [ ] The `Equipment` contract in `contracts/` with four answers
- [ ] Idempotent requests on the twin, with tests
- [ ] A bounded, flash-backed offline buffer with a drop counter
- [ ] Reconciliation recorded after every reconnect, never resending an expired command
- [ ] `evals/reference-day.md` with 07:30 and 14:00 to 14:10 through the twin
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-09-done` and pushed to your fork.

## References

- [Book lesson 40.7: the equipment contracts](https://agentfactory.panaversity.org/)
- [The reference day](../docs/reference-day.md)

---

[← Step 08](../step-08-the-device-describes-itself/README.md) · [Roadmap](../README.md#roadmap) · [Step 10 →](../step-10-devices-on-the-mcp-server/README.md)
