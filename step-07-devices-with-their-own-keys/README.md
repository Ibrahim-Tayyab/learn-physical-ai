# Step 07: Devices with Their Own Keys

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 07` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Every board gets its own identity. You issue a key per device in the cloud, provision it at the bench into the board's flash, and let the twin choose itself from the verified key, never from what the board says. Commands start to flow down the link, each with an id, an expiry and the revision it was decided on, and both the twin and the board drop any that are expired or stale, by a monotonic clock. Revoking a key ends a device's access on its next message.

> 🥖 **Sunrise Bakery's ask:** Shahid's old board was lost when the Gulberg outlet's shelf was moved. Nadia wants to be sure that whoever finds it can't send readings into her store, and that a vent command sent during a Wi-Fi drop doesn't run an hour later when nobody expects it.

> 🎓 **In a class?** This step is **class 7 of 30**. Open the [class 7 workspace](../docs/classes/class-07.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS says owners decide which agents connect and what they may ask. That starts with knowing exactly which device is which, and with commands that can't outlive the moment they were meant for.

> ⚠️ **What has been tested, and what is still owed.** On 17 December 2026 the maintainers ran the board side in Rust in QEMU on a Mac: `esp-idf-svc` 0.54.2 on ESP-IDF v5.5.5 opened a secure WebSocket with certificate checking on (ESP-IDF's certificate bundle), refused a server with the wrong certificate, reconnected with backoff after a 60-second drop, and held steady memory (about 44 KB for the TLS link). The Durable Object side was tried locally. Still owed: the board against a deployed Durable Object over the internet, in Wokwi, and on a real ESP32-S3, and QEMU on Windows. If the WebSocket won't hold on your board, use the fallback and record why in `NOTES.md`: **plain HTTPS polls to the same twin** (the board posts readings and asks for commands every few seconds, with the same envelopes, keys, expiries and certificate checks). It earns full marks; only the latency changes.

## Learn first

- [42.1 A secure link: one WebSocket per device, its own key, its certificate checked](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/a-secure-link/): a key per device, and why the twin is chosen from the verified key
- [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/): why every command carries an expiry
- [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/): who is calling: identity before authority
- [18.6 A token made for one door](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/a-token-made-for-one-door/): a credential made for one door, and only that door
- [20.14 Machines with no person](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/machines-with-no-person/): machines with no person behind them need their own identity and the least scope
- [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/): watching who did what: every key issued, used and revoked is audited

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html): storing the device key in flash at the bench
- [Durable Objects](https://developers.cloudflare.com/durable-objects/): the twin's storage for issued and revoked keys
- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): sending a header or a first message with the key over the link

## Why this step matters

A shared key means one lost board compromises every board, and a board that names its own site can name anyone's. Commands without an expiry are worse: a vent command sent at 14:03, during the drop, that runs at 14:10 acts on a store that has changed. Expiry by the board's monotonic clock, not its wall clock, keeps a wrong clock from reviving a dead command.

## The brick: device identity and command envelopes

- **What it is:** A key per device, issued, stored hashed and revocable in the cloud; the twin chosen from the verified key; commands carrying `id`, `expires_at` (as a lifetime the board turns into a monotonic deadline) and `revision`.
- **Why a physical worker needs it:** Each device is a separate door. If one is stolen, you close that door only. And a command must die when its moment passes.
- **The contract:** No key, no link; a revoked key is refused on its next message; the company and site come only from the key's record; every command has an id, a lifetime and a revision, and both the twin and the board drop expired or stale ones; nothing is queued while the board is offline.
- **Where it runs:** Issuing and revoking in `cloud/devices/`; checking in the twin; the key in the board's NVS; the command checks in the rules crate.

## What you will learn

- How to issue, store and revoke a key per device
- Why the twin's name must come from the verified key
- Why commands carry an id, an expiry and a revision, and who checks each
- Why the board measures expiry on a monotonic clock, not the time of day

## What you will build

A device registry in Neon (device id, company, site, key hash, status) with issue and revoke actions for the owner; a bench provisioning tool that writes a key into the board's NVS (or the laptop board's file); the twin chosen from the key on connect; a command path from the twin to the board with id, lifetime and revision, checked on both sides; and the 14:03 command expiring during the drop.

## Key concepts

- **Device key:** a secret issued to one device only, stored hashed in the cloud, which proves which device is speaking
- **Revocation:** marking a key as no longer valid, so the next message from it is refused
- **Monotonic clock:** a clock that only counts forward from boot and can't be set back or forward
- **Command lifetime:** how long a command is valid; the board turns it into a deadline on its monotonic clock when it arrives

## Prerequisites

- [Step 06](../step-06-the-site-twin/README.md) finished and tagged `step-06-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Each board proves who it is with its own key, the twin is chosen from that key alone, a revoked key is refused at once, and a command that has expired or was decided on an old revision never runs, on the twin or on the board.

### The architecture

- `cloud/devices/`: the `devices` table (forced row-level security), issue (returns the key once) and revoke, both owner-only and audited.
- The board sends its key in its first message (or a header); the Worker hashes it, finds the record, and routes to `site:<orgId>:<siteId>` from the record.
- `contracts/command`: `id`, `device`, `action`, `args`, `lifetime_ms`, `revision`, `issued_at`.
- The twin refuses a command whose revision isn't its current one and drops one whose lifetime has passed; it keeps recent command ids to refuse repeats.
- The board, in the rules crate: on arrival it sets a deadline on its monotonic clock; past the deadline, or a repeated id, it refuses and reports why.
- Bench provisioning: a small command-line tool that writes the key over USB into NVS; the key never enters a chat, a repo or a Wokwi project.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Keys are shown once at issue, stored hashed, never logged, never committed and never pasted into a chat or a Wokwi project.
- The company and site come from the key's record, never from the board's words.
- Nothing is queued while the board is offline; an expired command is dropped and reported, not saved for later.

### Instructions

**1. Start the step.** Start a new session for step 7. Copy step 6 into `step-07-devices-with-their-own-keys/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-07`.

```text
This is step 07 of the Physical AI Workers bootcamp. Read AGENTS.md and step-07-devices-with-their-own-keys/README.md first. Then copy step-06-the-site-twin/ into step-07-devices-with-their-own-keys/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-06 to pai-step-07; set compatibilityDate to today's date in UTC. Start step-07-devices-with-their-own-keys/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How long should a vent command live?** Pick a lifetime for vent commands and one for buzzer commands, and say what Nadia sees when a command expires. The sharp question for Claude: with your lifetime, what happens to Nadia's 14:03 vent command if the Wi-Fi returns at 14:04 instead of 14:10? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 07 in the Decisions table of step-07-devices-with-their-own-keys/NOTES.md. The question is: How long should a vent command live? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the `devices` migration and the issue and revoke actions, owner-only and audited.

```text
Write a migration for a devices table: device_id, org_id, site_id, key_hash, status (active or revoked), issued_at, revoked_at, with forced row-level security. Add issue and revoke actions in cloud/devices/, callable only by an owner, both written to the audit log; issue returns the key once and stores only its hash. Make issue a script I run in my own terminal, so the key is printed there and never appears in this session. Show me the plan, then apply the migration to pai-step-07.
```

**4.** Build the bench provisioning tool and provision your board's key (Kit: over USB into NVS; laptop board: a git-ignored file; QEMU: into the emulated flash image; Wokwi: a key used only for the simulator, never a real one).

```text
Write a bench provisioning tool in firmware/tools/provision/ that takes a key from my terminal's standard input (never a command-line argument or a file in the repo) and writes it into NVS over USB for the Kit, into a git-ignored file for board-host, or into the QEMU flash image. Tell me how I paste the key in my own terminal so it never enters this chat. For Wokwi, issue a separate simulator-only key.
```

**5.** Change the twin's routing so the key alone chooses the twin; test that a board claiming another site in its envelope still reaches only its own.

```text
Change the Worker so the board sends its key in its first message, the Worker hashes it, looks up the device record, and routes to the twin named from the record's org and site only. Add a Vitest test where a board's envelope claims another site, and one with a revoked key. Run them.
```

**6.** Add the command envelope and the checks on the twin and in the rules crate, with `cargo test` cases for expiry, a repeated id and an old revision.

```text
Add a command envelope in contracts/ (id, device, action, args, lifetime_ms, revision, issued_at) in Zod and serde. In the twin, refuse a command whose revision isn't current and drop one past its lifetime, keeping recent ids to refuse repeats. In the rules crate, on arrival set a deadline on the monotonic clock and refuse expired, repeated or stale commands with a reason. Write cargo tests including a wall clock that jumps an hour. Use the lifetimes from my design call.
```

**7.** Play 14:00 to 14:10 with Nadia's 14:03 command: it expires, never runs, and the twin records why.

```text
Play 14:00 to 14:10 on board-host: cut the network at 14:00, have the twin receive Nadia's vent command at 14:03, restore the network at 14:10. Show me in the twin's log and serial.log that the command expired, never reached the board, and that nothing was queued.
```

**8.** Revoke the key and show the next message refused; issue a new one and reconnect.

```text
Revoke my board's key with the owner action and show the next message refused and the link closed. Then issue a new key, provision it, and show the board reconnecting. Check the audit log shows both.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-07-devices-with-their-own-keys. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-07-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The device registry and the provisioning tool
- `serial.log` with the 14:03 command expiring and a revoked key refused
- Tests for expiry, repeats and stale revisions on both sides

## Acceptance: tests and evals

**Tests:** Vitest for routing by key, revocation and the twin's command checks; `cargo test` for the board's monotonic deadline, repeats and revisions, including a board clock that jumps an hour. **Cross-tenant:** a Crescent Sweets key can't reach a Sunrise twin, even when its envelope names Sunrise's site. **The reference day:** 14:00 to 14:10 holds.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Tell me that one board has been stolen. Ask me what I do, what the thief can still use and what happens to a command that arrives late. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-07.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Medicine after closing time

> Sakala Apteek in Viljandi has a cupboard in its outer wall, with 12 small hatches. No switch shows whether a hatch is open. At night, a customer comes to the cupboard and calls the pharmacist, who is at home. The pharmacist says yes on a screen, and the twin sends a command to open one hatch.
>
> The cupboard's board can't keep a link open. It asks the twin for commands every 12 seconds, and a message takes up to ten seconds on its way. The board counts time from its own start.
>
> **Constraints**
>
> 1. A hatch must not open more than 45 seconds after the pharmacist's yes, because the customer may have left.
> 2. Each command has a lifetime. The twin counts it from the pharmacist's yes, and doesn't send the command after that. The board counts the full lifetime again from the command's arrival. In a sister shop with the same board, a lifetime is 20 seconds.
> 3. The board runs an ID only once. It marks an ID as run just before it sends power to the latch. It refuses a command that was decided on an older revision than the newest one it knows. It reports each result with its reason.

**1.** What is the longest lifetime that keeps the pharmacy's rule? *Choose one.*

- **A.** 10 seconds
- **B.** 15 seconds
- **C.** 45 seconds
- **D.** 30 seconds

**2.** This is the queue of the board in the sister shop. The board's own counter is in seconds since its start.

```text
newest revision known: 52       last ID run: 79

ID    revision    arrived    its turn comes
79    52          4,009      4,014
81    52          4,010      4,017
82    51          4,011      4,020
83    52          4,012      4,023

4,016: time service sets the time of day one hour ahead
```

Which commands should the board run? *Choose one.*

- **A.** 81 and 83
- **B.** 81, 82 and 83
- **C.** None at all
- **D.** Only ID 81

**3.** The network is bad tonight. The twin's log for hatch 7 shows:

```text
22:10:00   pharmacist says yes      ID 90
22:10:02   sent to the board        ID 90
22:10:14   sent once more           ID 90
22:10:22   answer from the board    ID 90, refused:
                                    this ID has run
```

The pharmacist sees "refused" and asks what has happened. What should the worker say? *Choose one.*

- **A.** "The hatch has opened, once. Only the second copy was refused."
- **B.** "The hatch is still shut. You can say yes again for a new ID."
- **C.** "The hatch has opened twice. Please check that it is empty."
- **D.** "It isn't known yet. Please ask the customer to look at the hatch."

#### Case 2: Boards on loan

> Phewa Dental Supply in Pokhara lends fridges for dental materials to practices. Each fridge has a board on a network cable. The board proves who it is with a key, and the cloud's list says which practice the key belongs to.
>
> The technician, Binod, once prepared three boards for the Lakeside practice. To save time, Binod copied the memory of the first board onto the other two, so all three have the same key. Last week, on the owner's written order, Binod moved the board with key 0418 from the Baidam practice to Damside.
>
> **Constraints**
>
> 1. Every board keeps its fridge within the limits by itself, and sounds its own alarm. It saves the readings of five days while it has no link.
> 2. Binod writes a new key over USB, at the fridge or at the bench. The next visit to Lakeside can be tomorrow morning. The road to the Damside practice is closed until next week.
> 3. Only the owner changes the cloud's list: they issue a key, move it to another practice or revoke it. When a broken board comes to the bench, they revoke its key the same day. The key is the only secret on a board, and the memory is not encrypted.

**4.** On Monday evening, one of the three boards at Lakeside is stolen. What should the owner do? *Choose one.*

- **A.** Revoke the shared key tonight, and give the other two new keys tomorrow
- **B.** Keep the shared key, and let the twin drop readings that look impossible
- **C.** Revoke the key of the stolen board tonight, and keep the other two linked
- **D.** Give the other two boards new keys tomorrow, and then revoke the shared one

**5.** On Wednesday, the Damside practice sees no readings from its fridge. The records say:

```text
cloud's list    key 0418 -> Baidam practice
board's words   "I am at Damside"
readings        all of last night's, stored under Baidam
```

What should the owner do today? *Choose one.*

- **A.** Move key 0418 in the list from Baidam to Damside
- **B.** Issue a new key for Damside, and revoke key 0418
- **C.** Let the twin of Damside accept boards that name it
- **D.** Revoke key 0418, and treat the board as a stolen one

**6.** Every board has its own key now. Last week one fell into water, and Binod brought it to the bench. It doesn't start, and its USB port is broken. The maker of the chip wants to have it, to look for the fault. What should the owner do today? *Choose one.*

- **A.** Keep it, and send the maker only a report on the fault
- **B.** Keep it until Binod has erased the key, and then send it
- **C.** Send it as it is, with a note on what happened to it
- **D.** Take out the memory with the key, and send the rest

#### Single questions

**7.** A company in Merida runs boards on 200 vaccine fridges in small clinics. A copy of its device list gets into the wrong hands. For each board, the list has the name of the clinic, and a hash of a long random key. A new key can only be written on the spot, so 200 visits would take three months. What should the company do about the keys? *Choose one.*

- **A.** Keep the keys that the boards have, and write no new ones
- **B.** Make new hashes of the same keys, in a new list
- **C.** Revoke all the keys now, and then start the visits
- **D.** Give every board a new key, clinic by clinic

**8.** A blood bank in Gaborone has two boards. The one with the sticker "7" was stolen on Sunday, and it was taken from a shelf. The board with the sticker "8" is on the fridge. On Monday, the twin shows:

```text
key 7    4.1 degrees, every minute, from the blood bank's network
key 8    23.8 degrees, every minute, from an unknown network

thermometer in the fridge, read by a nurse: 4 degrees
```

Which key should be revoked? *Choose one.*

- **A.** Neither key
- **B.** Only key 7
- **C.** Only key 8
- **D.** Both keys

**9.** In a laboratory in Namur, a worker asks the twin for small changes of a fan. It needs about 20 seconds to decide. Since last week, readings come every ten seconds, and most requests are refused. The board itself refuses every fan speed that doesn't fit the temperature.

```text
09:00:00   worker reads the state       revision 112
09:00:04   reading, 21.3 degrees        revision 113
09:00:14   reading, 21.3 degrees        revision 114
09:00:20   worker's request, made on 112: refused, old revision
```

What should the team change? *Choose one.*

- **A.** The worker reads the state and decides again after a refusal
- **B.** The twin accepts requests that are up to three revisions old
- **C.** The boards go back to one reading in every minute
- **D.** The revision goes up only when a request changes something

**10.** An optician in Coimbra has a washing bath with a small pump for lenses. The pump's board stops it by itself after two minutes. The owner, who is at home, asks the worker to start it. A request lives for five minutes. The twin shows:

```text
08:00:00   board offline
08:01:10   request: start the pump
08:01:10   refused: board offline, request closed
08:03:30   board online
```

What should the worker do at 08:03:30? *Choose one.*

- **A.** Tell the owner it didn't start, and ask if it still should
- **B.** Send the request now, because it lives until 08:06:10
- **C.** Tell the owner that the pump has started, a bit late
- **D.** Make a new request that lives for five minutes from 08:03:30

**11.** A company in Durban has 14 pharmacies. Each has a night manager. Boards have been stolen three times, always after midnight. Only the owner can issue and revoke keys, and the owner sleeps then. A wrong revoke costs a technician's visit the next morning, and no stock is in danger. The owner may pass on single rights. Which right should a night manager get? *Choose one.*

- **A.** None: the manager writes to the owner, who acts in the morning
- **B.** To revoke keys in their own pharmacy, but not to issue any
- **C.** To revoke keys in all 14 pharmacies, but not to issue any
- **D.** To revoke and to issue keys, but only in their own pharmacy

**12.** A clinic in Bariloche gets a board for its vaccine fridge by post. The board has its program, but no key. The fridge goes into use on Friday, in three days. The maker's bench is 900 km away, and a parcel takes two days. The next technician comes in three weeks. The clinic's only computer is shared by all the staff. How should the board get its key? *Choose one.*

- **A.** The bench sends another board, with its key already inside
- **B.** The technician issues it at the fridge, on their own laptop
- **C.** The clinic's staff write the key, which comes to them by mail
- **D.** The board asks the cloud for its key when it first starts

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** In the worst case, the lifetime is counted twice, with ten seconds on the way in between: 15 + 10 + 15 makes 40 seconds. That is within 45 (constraints 1 and 2). (A) keeps the rule too, but it isn't the longest. The board asks only every 12 seconds, so some commands would never reach it. (C) would be right if the twin and the board counted one lifetime together, and the way took no time. Here it can add up to 100 seconds. (D) can add up to 30 + 10 + 30, which makes 70 seconds. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [Key concepts](#key-concepts)

**2. A.** 81 waits seven seconds and 83 waits eleven, and both may wait 20 (constraint 2). Both have a new ID and the newest revision. The jump of one hour changes the time of day, and not the count since the start. (B) overlooks that 82 was decided on revision 51, which is out of date. (C) is what happens when the board measures a lifetime by the time of day. Then all of them look an hour old. (D) would be right with a lifetime of ten seconds. Here 83 still has nine seconds left. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [The architecture](#the-architecture)

**3. D.** The board marks an ID as run before the latch gets power (constraint 3), and no switch shows what the hatch did. So the first copy arrived, but only someone at the cupboard can see the result. (A) is right when the board marks an ID only after it has seen the hatch open. This board marks it before, and the latch may have stuck. (B) reads only the word "refused". The first copy may well have opened the hatch, and a new ID could open it again later. (C) would be right for a board that runs each copy. This one refuses an ID that it has marked. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [The architecture](#the-architecture)

**4. A.** The thief is out at once. The other two lose only their link for a night, and they guard their fridges and save their readings meanwhile (constraints 1 and 2). (B) stops wild values. A thief can also send readings that look normal. (C) is how it should be, and it would work with a key for each board. These three share one. (D) is the right order when a board without a link leaves its stock in danger. Here it would leave the thief a night for nothing. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [Why this step matters](#why-this-step-matters)

**5. A.** The board was moved on the owner's order, so it is where it should be, and the list is out of date. The owner can correct the list today, and the board's words still decide nothing. (B) is a clean start when Binod can reach the board. The road is closed until next week, and until then the board would have no link at all (constraint 2). (C) would bring the readings back today. But then any board could name Damside, and reach its twin. (D) is right when a board names another place, and nobody has moved it. Here the owner has ordered the move. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [The rails](#the-rails)

**6. C.** Its key was revoked on the day when it came to the bench, and that key was the only secret on it (constraint 3). Someone may still read it from the chip, but it opens nothing. (A) is right when a board holds secrets that nobody can replace. This one holds none, and the maker can't look for a fault in a report. (B) is a good habit when the board can still be reached. This one doesn't start, its USB port is broken, and its key opens nothing any more. (D) is right when the memory holds a secret that still works. This key is dead, and the maker may need the memory to find the fault. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [Key concepts](#key-concepts)

**7. A.** Nobody can get a long random key back from its hash. The list tells a stranger where the fridges are, but it opens no door. (B) sounds like a clean start. But the old hashes were harmless, so new ones change nothing. (C) would cut 200 fridges off for weeks, and no key has been lost. (D) is right when the list holds the keys themselves. Here three months of visits would close a door that isn't open. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [Key concepts](#key-concepts)

**8. C.** Key 7 sends the fridge's temperature from the blood bank, so it is on the fridge. Key 8 is somewhere else. The stickers were mixed up. (A) is right when no key is used from outside. Here one of them is. (B) trusts the sticker. It would cut off the fridge, and the thief's board would stay. (D) shuts the thief out too. But the fridge would lose its link, though all the signs say that its key is in the right place. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [The brick: device identity and command envelopes](#the-brick-device-identity-and-command-envelopes)

**9. D.** The revision should show that somebody has asked for something else since. A reading asks for nothing, so here the rule stops good requests. (A) takes another 20 seconds, and two more readings come in that time. So the next request is refused as well. (B) lets the worker through. But it also accepts a request made before another person's change. (C) makes the refusals rarer, and it gives up the closer view that the laboratory wanted. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [Step 6, Key concepts](../step-06-the-site-twin/README.md#key-concepts)

**10. A.** The request was refused and closed at 08:01:10, and nothing waits for a board that is offline. Whether the pump should still start is a new decision. (B) treats the lifetime as a waiting time. It limits a command that was sent, and this one never was. (C) would be right if the board had reported a start. The log has no such line. (D) puts the old wish into a new command. Nobody knows what has been laid in the bath since. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [The rails](#the-rails)

**11. B.** The need is to shut a stolen board out at night, in one's own shop. That takes one right, for one place, and a mistake with it costs little. (A) is right when the owner can be reached at once. Here a stolen board would stay linked until the morning. (C) has the right action, but for 13 pharmacies where the manager doesn't work. (D) adds a right that the night doesn't need. The technician comes the next morning, and a new key can wait until then. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need). Read:* [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/)

**12. A.** The first key has to be written by someone trusted, on a machine that is trusted. Only the bench can do that before Friday. (B) is a good way too, and it needs no parcel. But the fridge would run for weeks before the visit. (C) leaves the key in a mailbox, and on a computer that all the staff use. (D) is quick. But a board without a key can't prove who it is, so anyone's board could ask for one. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [The architecture](#the-architecture)

</details>

## Submission checklist

- [ ] A key per device, issued, stored hashed and revocable, with audit
- [ ] The twin chosen from the verified key only, with a test
- [ ] Commands with id, lifetime and revision, checked on the twin and the board, with tests
- [ ] The 14:03 command expiring in `serial.log`
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-07-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [ESP-IDF NVS](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html)

---

[← Step 06](../step-06-the-site-twin/README.md) · [Roadmap](../README.md#roadmap) · [Step 08 →](../step-08-the-device-describes-itself/README.md)
