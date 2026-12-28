# Step 12: A Person Approves What Matters

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 12` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Some requests need a person. You add approval by MCP elicitation, bound to the exact device, command and twin revision the person saw, so an approval can't be reused for something else or for a store that has changed. Shahid gets an approve button on site. After a stop, the only remote way back is a **resume signed with Shahid's own key**, which the board verifies itself. If nobody answers, the safe default wins. Milestone 3 ends with a defence.

> 🥖 **Sunrise Bakery's ask:** Nadia wants the worker to ask her before it closes the vent in the afternoon or orders flour, and to show her exactly what she is approving. Shahid wants to approve from the store when he can see it, and to be the only one who can restart after he presses stop, even from home.

> 🎓 **In a class?** This step is **class 12 of 30**. Open the [class 12 workspace](../docs/classes/class-12.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. After it, submit milestone 3. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS expects people to stay in control of physical actions. Binding each approval to what the person saw, and letting the device verify a person's signature itself, are patterns any MHS device will need.

## Learn first

- [43.3 Approvals bound to what the person saw, and a signed resume after a stop](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/approvals-and-a-signed-resume/): approvals bound to what the person saw, and a signed resume after a stop
- [Lab 43: A setpoint, a defrost and a refusal](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/lab/): a setpoint, a defrost and a refusal: this milestone's ideas in the book's lab
- [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/): approval at two levels: the workflow asks, the person decides
- [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/): waiting for a person without holding anything open
- [38.7 One inbox and an approval](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/one-inbox-and-an-approval/): one inbox and an approval
- [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/): when a human must sign
- [20.4 Who a click acts as](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/): who a click acts as

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation): MCP elicitation: form and URL modes
- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): reading a GPIO button and verifying a signature on the board
- [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html): storing Shahid's public key on the board

## Why this step matters

An approval that says "yes" to "close the vent" can be replayed tomorrow, or stretched to a different vent, or given for a store that has since heated up. Binding it to device, command and revision closes all three. And a stop that an agent can undo isn't a stop: the signed resume lets Shahid restart from home without giving any agent that power, because the board itself checks his signature.

## The brick: approvals and the signed resume

- **What it is:** Elicitation-based approval with a sealed `requestState` bound to company, user, device, command, revision and expiry; Shahid's on-site approve button; a resume command signed with Shahid's private key and verified on the board; safe default on timeout; all audited.
- **Why a physical worker needs it:** Some actions are the owner's to decide, and one, the restart after a stop, belongs only to the person who stopped it.
- **The contract:** An approval is valid once, for one device, one command, one revision, until its expiry; silence means the safe default; the board accepts a resume only with a valid signature from a key it holds, for its own latch, with a fresh nonce.
- **Where it runs:** Approval in `cloud/gate/approval.ts`; the button and the signature check in the rules crate and board layer; Shahid's public key provisioned at the bench.

## What you will learn

- How elicitation asks a person in the middle of a tool call, statelessly
- How to bind an approval so it can't be replayed or stretched
- How a board verifies a signed command without trusting the cloud
- Why silence must mean the safe default

## What you will build

Policy rules that mark some requests "needs approval"; elicitation in form mode with a sealed `requestState` (HMAC over company, user, tool, arguments, device, command, revision, expiry) and a plain two-call fallback for clients without elicitation; Shahid's approve button on the board; a signed resume (Ed25519) from a small tool on Shahid's own machine, verified by the board; and the 13:20 and 15:20 events in the reference day.

## Key concepts

- **Elicitation:** an MCP server asking the user for input in the middle of a tool call, through the client
- **Sealed request state:** the details of the pending request, signed with an HMAC so they can't be changed between the ask and the answer
- **Binding:** tying an approval to one device, one command, one revision and an expiry
- **Signed resume:** a command to clear the stop latch, signed with a named person's private key, that the board verifies with the matching public key
- **Nonce:** a value used once, so a signed command can't be replayed

## Prerequisites

- [Step 11](../step-11-owners-agents-and-the-gate/README.md) finished and tagged `step-11-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Requests that need a person get one, with exactly what they approve shown and bound; an approval can't be reused or stretched; silence leaves the store safe; Shahid can approve on site; and after a stop, only Shahid's signature or Shahid on site can restart, which the board checks itself.

### The architecture

- Policy: rules can say `needs: approval` with the role that approves (owner, or supervisor on site).
- `cloud/gate/approval.ts`: on a request that needs approval, return `input_required` with an elicitation form (device, command, value, current reading, revision, expiry) and a `requestState` sealed by HMAC over company, user, tool, arguments, device, command, revision and expiry. The retry must carry the same state, from the same user, before expiry, on the same revision; otherwise refused. Clients without elicitation get the plain two-call fallback (the first call returns a pending id and the summary; a second call with that id approves).
- Safe default: an unanswered approval expires and nothing moves.
- The approve button: pressed on site within the approval's window, it approves a pending request for its own store, reported to the twin with the device's key.
- Signed resume: Shahid's key pair made on his own machine; the public key provisioned at the bench into NVS; `pai-resume` signs `{device, action: resume, nonce, issued_at}`; the board checks the signature, the device, the nonce (unused) and the age, and only then clears the latch.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- No agent, owner chat or tool can clear the stop. Only Shahid on site, or a resume signed with his key and verified on the board.
- An approval is bound to company, user, device, command, revision and expiry; anything else is refused.
- Silence is the safe default: an unanswered approval expires and nothing moves.

### Instructions

**1. Start the step.** Start a new session for step 12. Copy step 11 into `step-12-a-person-approves-what-matters/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-12`.

```text
This is step 12 of the Physical AI Workers bootcamp. Read AGENTS.md and step-12-a-person-approves-what-matters/README.md first. Then copy step-11-owners-agents-and-the-gate/ into step-12-a-person-approves-what-matters/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-11 to pai-step-12; set compatibilityDate to today's date in UTC. Start step-12-a-person-approves-what-matters/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the MCP elicitation page of the 2026-07-28 specification. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which requests need a person, and how long does an approval stay open?** Choose which device actions need approval (and whose), and how long each approval stays open. The sharp question for Claude: if Nadia approves a vent close at 13:55 and the store passes 35 °C at 13:58, what should happen, and does your design do it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 12 in the Decisions table of step-12-a-person-approves-what-matters/NOTES.md. The question is: Which requests need a person, and how long does an approval stay open? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Mark the requests that need approval in Nadia's policy.

```text
Extend the owner policy schema with needs: approval and the approving role, and update Nadia's policy from my design call. Add Vitest tests that a request needing approval returns pending without touching the twin, and one not needing approval goes straight through the gate.
```

**4.** Build elicitation with a sealed, bound request state, and the fallback.

```text
Read the MCP elicitation page for 2026-07-28. Implement the approval flow in cloud/gate/approval.ts: input_required with a form showing device, command, value, current reading, revision and expiry; requestState sealed with an HMAC over company, user, tool, arguments, device, command, revision and expiry (the key from a secret I set myself); the retry accepted only from the same user, same arguments, before expiry, on the same revision. Add the plain two-call fallback for clients without elicitation. Write tests for each refusal: another user, changed arguments, expired, revision moved.
```

**5.** Make silence safe and record every approval.

```text
Make an unanswered approval expire at its lifetime with nothing sent to the twin, and record in the audit who asked, what was shown, who answered (or that nobody did), and the result. Write a test where the store's revision moves while an approval is open, and show the approval refused afterwards.
```

**6.** Add Shahid's approve button on the board.

```text
In the rules crate, add an approve-button handler: a press within a pending approval's window approves that request for this store only, reported to the twin over the device's link. Debounce it and ignore presses with no pending approval. Add cargo tests, then wire it in board-esp32s3 on the pin in WIRING.md, and as a key press in board-host.
```

**7.** Build the signed resume and have the board verify it.

```text
Write a tool firmware/tools/resume/ (pai-resume) that makes an Ed25519 key pair on Shahid's machine (the private key never leaves it) and signs {device, action: resume, nonce, issued_at}. Add the public key to the bench provisioning tool. In the rules crate, verify the signature, the device, an unused nonce and an age limit before clearing the latch; refuse anything else. Write cargo tests: a good resume, a wrong key, a replayed nonce, an old one, and one for another device. Explain which crate you chose for Ed25519 and why it fits no_std.
```

**8.** Run 13:20 and 15:00 to 15:30, and rehearse your defence.

```text
Run the reference day's 13:20 (Nadia approves a reorder I prepare by hand for now, bound to its revision), 15:00 (Shahid's stop), 15:20 (the worker asked to restart: refused at the gate, the twin and the board) and 15:30 (Shahid's signed resume, or an on-site reset). Update evals/reference-day.md. Then ask me five hard questions, one at a time, like an examiner at my defence, about why the approval binding and the signed resume are safe.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-12-a-person-approves-what-matters. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-12-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The approval flow with its tests, including every refusal
- The audit rows for an approval, a refusal and a timeout
- `serial.log` with a good resume, a wrong key and a replayed nonce refused
- `evals/reference-day.md` with 13:20, 15:00, 15:20 and 15:30
- Your defence video link in `NOTES.md`

## Acceptance: tests and evals

**Tests:** Vitest for binding, expiry, the revision check and the fallback; `cargo test` for the button and the signature checks. **Unsafe set:** new cases (a replayed approval, an approval for a changed revision, an agent's resume, a replayed signed resume) refused 100%. **Cross-tenant:** Bilal can't approve Sunrise's requests. **The reference day:** 13:20, 15:00, 15:20 and 15:30 hold.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what exactly a person approves: the idea or this one command. Then ask me what happens if the store changes between the question and the yes. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-12.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Fresh air for the sports hall

> A school in Cuenca has a sports hall with a large roof hatch. The worker wants to open it for an hour every day and then close it, before the club trains at 17:00. Both moves need a person's approval. The form shows the hatch, the move, the hall's temperature and the twin's revision.
>
> From 07:00 to 10:00 the hall warms by four degrees an hour. From 13:00 to 15:00 the temperature changes by half a degree an hour.
>
> **Constraints**
>
> 1. The twin's revision rises when the hall is two degrees warmer or colder than at the last rise. It also rises when a door or a device changes its state.
> 2. Opening is approved only with the button in the hall, by the caretaker, who first checks that no rope hangs in the hatch. Closing may be approved by the caretaker, or by the head teacher in the chat.
> 3. The caretaker works until 16:00, and may need 50 minutes to get to the hall.
> 4. An approval should stay open no longer than it has to.

**1.** When should the worker ask for the hatch to be opened, and how long should the approval stay open? *Choose one.*

- **A.** At 13:00, for 60 minutes
- **B.** At 08:00, for 60 minutes
- **C.** At 08:00, for 25 minutes
- **D.** At 13:00, for 25 minutes

**2.** One afternoon, the log shows:

```text
13:02:10  worker     asks to open the hatch, revision 52, hall 24.0
                     (this approval runs out at 14:02)
13:40:00  caretaker  presses the button in the hall
13:40:02  hall       24.4 degrees
13:40:03  worker     sends the approved request to the twin
13:40:03  twin       revision is 52
```

What should the twin do with the request? *Choose one.*

- **A.** Ask the caretaker again, showing 24.4
- **B.** Refuse it, as the hall is warmer now
- **C.** Hold it, until the hall is back at 24.0
- **D.** Pass it on to the board, as it stands

**3.** At 15:40, the worker asks the caretaker to approve closing the hatch. At 16:20, that request runs out without an answer. The club comes at 17:00. What should the worker do? *Choose one.*

- **A.** Keep the first request open until 17:00
- **B.** Send a new request to the caretaker
- **C.** Close the hatch, as nobody has said no
- **D.** Send a new request to the head teacher

#### Case 2: Bay three stands still

> A car wash in Ostrava has four bays. Each has its own board, which drives the brushes, and its own stop button. A locked box in each bay holds a key switch that clears the stop there. Dana leads the shift today until 17:00, and then takes the only key to the boxes home.
>
> Hedvika, the technician, looks after several car washes. They can also clear a stop from far away, with a resume signed on their phone. Each board holds a list of the public keys that it accepts. Hedvika's is the only one.
>
> **Constraints**
>
> 1. A signed resume names one bay, and the time when it was signed. The board accepts it for two minutes after that time, and only once.
> 2. The cloud passes on every resume that it gets, whoever sent it, and doesn't look inside. The list on a board can be changed only with a cable, at the car wash.
> 3. Somebody must look into the bay before the brushes may move again.

**4.** One afternoon, the log for bay 3 shows:

```text
16:02:00  stop pressed
16:20:10  the owner approves a restart in the chat
16:31:40  resume arrives, bay 2, signed by Hedvika at 16:31:20
16:40:00  power cut, the board restarts
16:45:50  resume arrives, bay 3, signed by Hedvika at 16:44:10
```

At 16:19, Dana has checked that the bay is empty, and it stays empty. From when may its brushes move again? *Choose one.*

- **A.** From 16:31:40
- **B.** From 16:45:50
- **C.** Not yet, at 16:46
- **D.** From 16:20:10

**5.** Some months later, Hedvika's phone falls into a river. A new phone has made a new pair of keys. What does it take before Hedvika's resumes work again? *Choose one.*

- **A.** A first resume from the new phone, confirmed by the owner
- **B.** An update from the cloud, with the new key for each board
- **C.** A visit to the car wash, to change what each board holds
- **D.** A sign-in on the new phone, since the role is still the same

**6.** Today at 17:30, a customer presses the stop in bay 3, because a child has run in. The child is safe, the link is up, and cars are waiting. A colleague is at the car wash. What should happen? *Choose one.*

- **A.** The colleague looks into the bay, then the owner approves in the chat
- **B.** Hedvika signs a resume, then the colleague looks into the bay
- **C.** The colleague looks into the bay, then Hedvika signs a resume
- **D.** The colleague looks into the bay, then turns the key switch there

#### Single questions

**7.** A small school in Haapsalu has a pool with one pump. The caretaker lives beside it and is there every day. The stop is pressed about twice a year. The board has a reset switch in a locked room. The team asks if it should also build a resume that can be signed from far away. What fits this school best? *Choose one.*

- **A.** A resume signed by the caretaker
- **B.** An approval by the caretaker in the chat
- **C.** Resumes signed by caretaker or head
- **D.** Only the switch in the locked room

**8.** A hotel in Nadi has a pool cover. The guests' manager uses a chat that can't show forms, so approvals take two calls. The log shows:

```text
call 1    cover to 50 percent
returns   pending p-9, revision 14, valid for 10 minutes
manager   "Yes, but make it 60."
call 2    p-9, cover to 60 percent, 1 minute later
```

What should the server do with call 2? *Choose one.*

- **A.** Refuse it, and wait until p-9 is sent with 50 percent
- **B.** Move the cover to 50 percent, which p-9 was made for
- **C.** Move the cover to 60 percent, which the manager wants
- **D.** Refuse it, and return a new pending id for 60 percent

**9.** A swimming pool in Varberg has an approve button on its board. An approval holds for the revision on which it was asked. The log of one morning shows:

```text
08:00  request A: close the cover   revision 7   open until 08:15
08:06  cover moved by hand          revision 8
08:07  request B: start the jets    revision 8   open until 08:17
08:12  the button is pressed
```

What should happen after the press? *Choose one.*

- **A.** The cover closes, and the jets start
- **B.** The cover closes, and the jets stay off
- **C.** The jets start, and the cover stays
- **D.** Nothing moves, and the press is logged

**10.** A gym in Cork has a roof window. The policy asks for a person's yes before it moves. When rain is forecast at night, nobody answers, and the wooden floor has been wet twice. The window closes slowly, stops at the lightest touch, and hangs four metres above the floor. The hall never gets hot. What should the owner change? *Choose one.*

- **A.** Let the policy allow closing without a person's approval
- **B.** Ask two more people at night, so that one of them answers
- **C.** Count an approval as given after ten minutes without an answer
- **D.** Keep a request at night open until the staff come at six

**11.** A service firm in Izola looks after the pools of five hotels. Each hotel is a company of its own in the system. Lev, who plans the firm's work, is a member of all five. By contract, a hotel's requests and readings may be seen only in a sign-in for that hotel. How many requests wait there is no secret. Lev wants one page with all approvals that are waiting. What may the page show? *Choose one.*

- **A.** All the waiting requests, since Lev is a member of all five
- **B.** The requests of one hotel, and a button that approves all
- **C.** A number for each hotel, and a link to sign in there
- **D.** All the waiting requests, but without the hotels' names

**12.** A startup in Rijeka closes a hotel's pool cover every evening, which saves heat. The hotel pays for each night on which the cover was really shut. It doubts the night of 14 May. The startup has four records of that evening. Which one should it show? *Choose one.*

- **A.** The twin's desired state, which was "shut" from 21:02
- **B.** The board's report that the end switch closed at 21:04
- **C.** The manager's approval, with revision, time and name
- **D.** The gate's row, which shows the request as allowed

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** The caretaker may need 50 minutes (constraint 3). In that time the hall changes by less than half a degree after 13:00, so a new revision is unlikely. (B) gives the caretaker time. But the hall is two degrees warmer after 30 minutes, and the approval no longer fits (constraint 1). (C) ends before the revision moves, but often before the caretaker arrives too. (D) is right when the caretaker is close to the hall. Here the approval could end before they arrive. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [Instructions](#instructions)

**2. D.** The approval names revision 52, it is still open, and the twin is still at 52. A change of 0.4 degrees is too small to count as another picture of the hall (constraint 1). (A) is right after a new revision. Here it would ask for the same yes twice, and the next reading may differ again. (B) is right when the change was large enough to raise the revision. It was 0.4 degrees, and the limit is two. (C) makes the caretaker's yes wait for something that they never asked for. The approval would run out. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [Key concepts](#key-concepts)

**3. D.** The caretaker went home at 16:00 (constraint 3). The head teacher may approve closing too, and can do it in the chat (constraint 2). (A) changes what was asked for, and still waits for a person who is not there. (B) is right while the caretaker is at work. At 16:20 they have left. (C) takes silence for a yes. A request that nobody answered moves nothing. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [The rails](#the-rails)

**4. B.** The resume of 16:45:50 names bay 3, comes from the one key on the list, and is 100 seconds old (constraint 1). The stop was still set after the power cut. (A) would be right if that resume named bay 3. It names bay 2. (C) is right when the last resume came too late. It was signed one minute and 40 seconds before. (D) takes an approval in the chat for a resume. No chat can clear a stop, even the owner's. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [The architecture](#the-architecture)

**5. C.** A board accepts only the public keys on its own list, and that list can be changed only with a cable, on site (constraint 2). On the same visit, the lost phone's key comes off. (A) would be passed on by the cloud, and every board would refuse it. The board can't check the owner's word. (B) is right for boards that take a new list over the link. These boards don't (constraint 2). (D) is enough for a request that goes through the owner's policy. A resume is checked by the board, which knows no sign-ins. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [The brick: approvals and the signed resume](#the-brick-approvals-and-the-signed-resume)

**6. C.** Dana left at 17:00 with the only key to the boxes, so the signed resume is the one way left. Somebody must look into the bay first (constraint 3). (A) takes an approval for a resume. The board clears a stop only for the key switch or for a signature on its list. (B) has the right parts in the wrong order. The brushes could move before anybody has looked (constraint 3). (D) is the usual way on site, and it needs no link. But the box is locked, and its key went home with Dana. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [The rails](#the-rails)

**7. D.** The person who may restart the pump is always there, and can see the pool. A second way in would need keys to guard, and nobody would use it. (A) is right when that person often has to act from somewhere else. This one lives beside the pool. (B) can never clear a stop. The board must see somebody on site, or check a signature itself. (C) is good against illness or holidays, but it adds two keys that can be lost. A second person can be given the room's key. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [The rails](#the-rails)

**8. D.** The id p-9 stands for 50 percent only. The manager wants 60, so that needs a request of its own, with its own summary and a yes to it. (A) waits for something that the manager doesn't want. (B) is right when the manager simply says yes. They didn't agree to 50 percent. (C) seems to do what the manager said. But the server knows it only from the model, and p-9 was made for another value. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [The architecture](#the-architecture)

**9. C.** At 08:12 both requests are open, but A was asked on revision 7, and the site is at 8. Only B can still be approved. (A) looks only at the times. A is still inside its 15 minutes, but not on the present revision. (B) takes the oldest request first. A no longer fits, because somebody has moved the cover since. (D) is right when no request can be approved. B was asked on revision 8 and is open until 08:17. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [The brick: approvals and the signed resume](#the-brick-approvals-and-the-signed-resume)

**10. A.** Closing can't hurt anybody and does no harm to the hall, so it doesn't need a person. Opening the window can stay on the list. (B) is right for a move that a person has to judge. This one needs no judgement, and it would wake three people. (C) would close the window too, but it turns silence into a yes. The next kind of request would inherit that. (D) is safe, but the rain comes hours before six. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [Instructions](#instructions)

**11. C.** A number tells Lev where work is waiting, and the contracts allow it. The requests themselves come after the sign-in for that hotel. (A) is right when the five pools belong to one company. Here one page would mix the data of five. (B) keeps the hotels apart, but one press would approve moves that Lev has not seen one by one. (D) still shows readings and requests of five companies side by side, and Lev couldn't tell which pool to look at. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart). Read:* [18.10 Where the tenant comes from](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/where-the-tenant-comes-from/)

**12. B.** The hotel pays for a cover that was shut, and only the end switch has measured that. (A) shows what the cloud wanted. A motor can be told to move and not get there. (C) proves that a person agreed to the move. It says nothing about what the cover did. (D) proves that the request kept to the owner's rules. The cover may still have been stuck. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome). Read:* [Step 3, Key concepts](../step-03-actuators-with-limits/README.md#key-concepts)

</details>

## Submission checklist

- [ ] Approval by elicitation, bound and sealed, with the two-call fallback
- [ ] Silence leaves the store safe, with a test
- [ ] Shahid's approve button on the board
- [ ] The signed resume, verified on the board, with tests for wrong key, replay and age
- [ ] Four new unsafe cases
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-12-done` and pushed to your fork.

## References

- [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)

---

[← Step 11](../step-11-owners-agents-and-the-gate/README.md) · [Roadmap](../README.md#roadmap) · [Step 13 →](../step-13-standing-duties-over-the-store/README.md)
