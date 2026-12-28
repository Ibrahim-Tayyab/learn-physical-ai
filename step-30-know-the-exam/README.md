# Step 30: Know the Exam

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 30` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The exam steps begin by turning the PCPAI-F blueprint into a map of your own work. You map every objective to the step, file and test in your fork that taught it, build a small TypeScript scorer (with tests) that marks a sitting and reports by domain, and sit a first timed diagnostic drawn from the practice questions, so you know where you stand before you revise.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk wants its builders certified before they go to a client's factory floor. Before you revise anything, find out what the exam asks and where you are weakest.

> 🎓 **In a class?** This step is **class 30 of 30**. Open the [class 30 workspace](../docs/classes/class-30.md) for the day's plan and the prompts. In class: instructions 1 to 4. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🧭 This step deploys nothing and adds no code to your store. It is graded pass or fail on the evidence in its `work/` folder, and it still keeps you building: a scorer, fault drills on your own store, and timed sittings.

> ⏱️ About 4 to 6 hours: 1 for the map, 2 to 3 for the scorer, 1 to 2 for the diagnostic and its review.

## Learn first

- [Part V. Physical AI Workers](https://agentfactory.panaversity.org/physical-ai-workers/overview/): the part of the book PCPAI-F draws on, chapter by chapter
- [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/): golden sets: a question bank is one
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): metrics you can defend: a score by domain
- [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/): the method, applied to your own revision

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

## Why this step matters

Revising without a map is reading everything again. The blueprint says what is tested and how much; your fork says where you learned it; the diagnostic says what you've kept. Put together, they tell you exactly what to revise in step 31.

## What you will learn

- What PCPAI-F tests, domain by domain and objective by objective
- Where in your own fork each objective was built
- How to score a sitting by domain with a tool you wrote and tested
- Where you are weakest before you revise

## What you will build

`work/objective-map.md` (every objective mapped to a step, a file and a test in your fork, with a confidence from 1 to 5), a TypeScript scorer in `work/scorer/` with Vitest tests that reads a sitting's answers and the answer key and reports the total, each domain and the readiness gate, and a first timed diagnostic of 35 practice questions with its scored report.

## Key concepts

- **Blueprint:** the exam's list of domains, objectives and question counts
- **Diagnostic:** a first timed sitting to find weak domains, not to pass
- **Readiness gate:** the scores you need on both mocks before you book: 56 of 70 and no domain below 65 percent

## Prerequisites

- [Step 29](../step-29-ready-for-production/README.md) finished and tagged `step-29-done`.
- The [PCPAI-F exam guide](../exam/pcpai-f-guide.md).

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder, in a **new session**, as in every step ([set up once](../docs/your-coding-agent-and-github-desktop.md)). Claude never commits or pushes; you review and commit in GitHub Desktop. In these steps Claude is a coach and a builder of tools, never the answer key: no prompt below lets it show you a mock question or an answer before you've sat it.

## Build it with Claude Code

**1. Start the step.** Start a new session and make the step's work folder.

```text
This is step 30 of the Physical AI Workers bootcamp. Read AGENTS.md, exam/pcpai-f-guide.md and step-30-know-the-exam/README.md. Create step-30-know-the-exam/work/ and a NOTES.md from docs/notes-template.md. Don't copy any earlier step's code, don't open step-32-timed-practice/mock-a/ or mock-b/, and don't commit or push.
```

**2. Map the objectives to your fork yourself first.** In `work/objective-map.md`, write one row per objective (41 rows): the step that taught it, a file in your fork where you built it, a test that proves it, and your confidence from 1 to 5. Commit it in GitHub Desktop before you ask Claude.

```text
I've written step-30-know-the-exam/work/objective-map.md myself. Check each row against my fork: does the file exist, does it do what the objective says, and does the test I named really test it? List rows where my evidence is weak or wrong, and objectives where my confidence looks too high for the evidence. Don't change my file.
```

**3. Build the scorer.** A small TypeScript program with Zod 4 for the input files and Vitest tests.

```text
In step-30-know-the-exam/work/scorer/, write a TypeScript scorer (Node.js 24, Zod 4, Vitest). Input: a sitting file (one line per question, like `12. B`; ignore any other line, such as a title, `Started:` and `Finished:`, and count a question without a line as wrong) and an answer key in the format the bootcamp's answers use, where each answer names its domain as "PCPAI-F Domain N". Output: the total out of the number of questions, the score and percentage for each domain, and whether the readiness gate in exam/pcpai-f-guide.md section 9 is met (56 of 70 and each domain's minimum, rounded up). Write tests first: a perfect sitting, an empty sitting, a sitting that passes the total but fails one domain, and a malformed key. Run them. Don't read any mock's answers to build it; make your own test keys.
```

**4. Sit the diagnostic.** Thirty-five practice questions, timed, from steps 1 to 29, chosen across all ten domains in the exam's proportions, with no AI and no notes. Half of the practice questions share a case, so the skill keeps the questions of a case together.

```text
Use the practice-questions skill to build me a 35-question timed diagnostic from the practice questions of steps 1 to 29, in the exam's domain proportions, mixed order. Ask them one at a time with no feedback, and time me for 60 minutes. When I've finished, write my answers to step-30-know-the-exam/work/diagnostic-sitting.md and the key to work/diagnostic-key.md, then run my scorer on them and save the report to work/diagnostic-report.md.
```

**5. Read the report and plan.** Write which three objectives you'll revise first in step 31, and why, in `NOTES.md`.

```text
Read my diagnostic report and my objective map. For each question I got wrong, tell me the objective it tests and whether my map rated that objective high. List objectives where I was confident and wrong; those come first. Don't give me any new questions.
```

**6. Reflect, commit and tag.** Write your three Reflection lines yourself, review the diff, commit, tag `step-30-done` and **Push origin** in GitHub Desktop.

### Evidence to commit

- `work/objective-map.md`, written by you first
- `work/scorer/` with passing tests
- The diagnostic sitting, key and report
- Your first three objectives to revise, and why, in `NOTES.md`


## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Choose one objective and ask me which step, file and test of mine proves it. Then ask me what my diagnostic told me that I didn't expect. Don't open the mocks. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-30.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten questions in the PCPAI-F style, from all ten domains, one from each. The first five are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other five stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Rooms under the hill

> Podhora Caves ripens cheese in a cave near Zlin. A board there runs a mist pump and a fan. An AI Worker reaches the board through a twin and keeps the humidity between 85 and 95 percent. The pump stops by itself at 95. The cheese suffers after 30 minutes under 85.
>
> Whenever somebody comes in, dry air follows. The humidity falls for up to 8 minutes, sometimes to 78 percent, and is then back above 90. On Thursdays from two to three, the walls are washed. The air stays at 100 percent until they are dry, about an hour later.
>
> The humidity sensor can measure from 0 to 100 percent. The twin's revision rises when a desired state changes, not with each reading.
>
> **Constraints**
>
> 1. Ilka and Marek may each clear a stop, at the button or with their own signing key. The board holds both public keys.
> 2. One command for more than 15 minutes of mist needs Ilka's approval.
> 3. Each command is valid for 90 seconds.

**1.** The worker was woken 31 times last week because of low humidity, and there was nothing to do. When should the twin wake it? *Choose one.*

- **A.** When the humidity falls under 80, and not already under 85
- **B.** When it falls under 85, and again only after it has passed 88
- **C.** When an hourly check finds that the humidity is under 85
- **D.** When the humidity has been under 85 for ten minutes in a row

**2.** On Thursday at 14:40, the sensor has sent exactly 100 percent for half an hour. What should the system do with these readings? *Choose one.*

- **A.** Reject them, as they are above the cave's range
- **B.** Keep them as good readings, and tell nobody about them
- **C.** Keep them, and tell Ilka that the pump has failed
- **D.** Reject them, as the sensor seems to be stuck

**3.** Ilka pressed the stop because of a leaking hose, repaired it, and told Marek so. Then Ilka drove to a market and can't be reached. Nobody is in the cave. The board gets this:

```text
resume from      Marek's key, signature valid
for              the cave's board
signed at        17:41:10, valid for 2 minutes
arrived at       17:42:30
one-time value   7F31
used before      7E02, 7F30
```

What should the board do? *Choose one.*

- **A.** Keep the stop until somebody is at the button
- **B.** Keep the stop until a new message is in time
- **C.** Clear the stop now, since Marek has signed it
- **D.** Clear the stop once Ilka has signed as well

**4.** The worker asks for five minutes of mist. The board's log shows:

```text
14:05:10   twin sends m-88: mist 5 min, decided on revision 52
14:05:15   twin: humidity is 84
14:05:35   somebody opens the door
14:05:40   fan reports "low", as desired since 14:01
14:05:55   twin: humidity is 82
14:06:05   m-88 reaches the board; latest revision there: 52
```

What should the board do with m-88? *Choose one.*

- **A.** Hold it until the door has been closed again
- **B.** Refuse it, as it has come too late to be valid
- **C.** Refuse it, as the cave has changed since 14:05:10
- **D.** Run it now, for the full five minutes

**5.** Ilka has approved 20 minutes of mist. Before the pump starts, new readings show that 12 minutes are enough. What should the worker do? *Choose one.*

- **A.** Request 12 minutes under the approval that Ilka has given
- **B.** Request 12 minutes, and ask Ilka to approve the new number
- **C.** Request the approved 20 minutes, and stop the pump after 12
- **D.** Request 12 minutes as a new command, without any approval

#### Single questions

**6.** A plant nursery near Nantes waters its beds through valves on boards. Only the AI Worker asks for water. A board has no calendar, and it closes its valve after ten minutes by itself. The owner now sells whole beds to photographers. On the days they have booked, a bed must stay dry, or the booking is lost. New bookings come in every day. Where should the rule about booked beds live? *Choose one.*

- **A.** In the twin, as the desired state of each valve
- **B.** In the owner's policy, which the gate reads
- **C.** In each board's rules, beside the ten minutes
- **D.** In the worker's instructions, as a list of days

**7.** An ice cream company in Porto has 30 shops with several freezers each. Staff of any shop may ask about the freezers of all the others. The sign-in token names the person and the company. A developer shows the inputs of the tool that finds devices:

```text
company      text, required
place        text, for example "window, Rua Alta"
capability   text, for example "measures temperature"
```

What should happen to these inputs before the release? *Choose one.*

- **A.** Remove the company and the place
- **B.** Keep the company, and remove the place
- **C.** Keep both, and check them against the token
- **D.** Remove the company, and keep the place

**8.** A butcher in Bruges has three curing rooms, each with a board that reaches the cloud over Wi-Fi. Each board can keep readings for eight hours. The internet fails about once a month, for three hours at most. Now six probes will go inside the hams. They only send short Bluetooth signals, which the boards can't receive. The owner wants to see every probe's readings the same day. What should be connected through a gateway? *Choose one.*

- **A.** Only the six ham probes
- **B.** The probes and the boards
- **C.** Nothing at this site
- **D.** The three boards only

**9.** A chocolate maker in Turin tests four versions of its worker's instructions. Each version gets 20 kinds of request, five times each. A version may go to the shop only when every kind is right all five times. The results:

```text
version     right answers     kinds with
            out of 100        a wrong answer
plain       97                3
stepwise    95                1
short       96                4
strict      94                2
```

Which version is closest to the shop? *Choose one.*

- **A.** The plain version
- **B.** The strict version
- **C.** The short version
- **D.** The stepwise version

**10.** A maker of soft drinks in Oaxaca updates the board of its sugar mixer at night. The log shows:

```text
18:40   stop pressed by Lucio, mixer in its safe state
02:00   version 4.2 written: signed, newer, right board
02:01   restart into 4.2, on trial
02:01   sensors read, limits loaded
02:01   stop: set, by Lucio, 18:40
02:02   twin reached
```

What should the board do at 02:02? *Choose one.*

- **A.** Mark 4.2 as good, and keep the stop set
- **B.** Stay on trial until Lucio clears the stop
- **C.** Mark 4.2 as good, and clear the stop
- **D.** Go back to 4.1, and keep the stop set

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** A visit is over after 8 minutes, so ten minutes in a row leaves the visits out. It still leaves 20 of the 30 minutes in which the cheese is safe. (A) leaves out small dips, but visits go down to 78. It would also miss an evening at 82, which harms the cheese. (B) is the cure when a value moves up and down around one line. Here each visit takes it down to 78 and back above 90, so every visit would still wake the worker. (C) makes fewer events, but a fault just after a check could last almost an hour. The cheese suffers after 30 minutes. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [Step 13, Key concepts](../step-13-standing-duties-over-the-store/README.md#key-concepts)

**2. B.** The walls are being washed at that hour, so 100 percent is what the air really holds. The sensor can measure it, and it will last until about four. (A) mixes up two ranges. The range up to 95 is what the cheese needs, and the sensor can measure up to 100. (C) would fit a rise that the pump caused. The pump stops at 95, and the water comes from the washing. (D) is right when a value stays the same and nothing explains it. The washing explains this one. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values). Read:* [Step 2, The brick: the reading](../step-02-readings-you-can-trust/README.md#the-brick-the-reading)

**3. C.** Marek may clear a stop too (constraint 1). The signature is valid, the message is 80 seconds old, and its one-time value is new. (A) is right when there is no signed message that counts. The rule allows the button or a key (constraint 1). (B) is right for a message that is too old. This one took 80 seconds and was valid for 120. (D) is right where only the person who pressed the stop may clear it, as in the bootcamp's store. Here either of the two may do it alone (constraint 1). *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [Step 12, The architecture](../step-12-a-person-approves-what-matters/README.md#the-architecture)

**4. D.** The command is 55 seconds old and lives for 90 (constraint 3). No desired state has changed, so revision 52 is still the current one. (A) keeps a command for later, and then it runs on an old picture. A board runs a command now or refuses it. (B) would be right after 14:06:40. The command has 35 seconds left. (C) is right when the revision has risen. Readings, an open door and a report from the fan don't raise it. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [Step 7, The brick: device identity and command envelopes](../step-07-devices-with-their-own-keys/README.md#the-brick-device-identity-and-command-envelopes)

**5. D.** Only a command for more than 15 minutes needs an approval (constraint 2). So 12 minutes is an ordinary request, and the approval for 20 is left unused. (A) stretches a yes to another command. An approval counts for exactly the command that the person saw. (B) is right for any new number above 15. For 12 minutes, it asks Ilka for something that nobody needs. (C) depends on a second command that must arrive in time. If the link fails, the cave gets 20 minutes. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [Step 12, Key concepts](../step-12-a-person-approves-what-matters/README.md#key-concepts)

**6. B.** All water is asked for through the gate, so a check there sees every request. The days change daily, and the gate can read them as data. (A) says what a valve should do now. The next request would simply change it. (C) is the place for a rule that must hold with no network, like the ten minutes. Without a request no valve opens, and the board doesn't know the date. (D) tells the model what is wanted, but a model can overlook a line. Nothing would then refuse the request. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [Step 11, Key concepts](../step-11-owners-agents-and-the-gate/README.md#key-concepts)

**7. D.** The token already names the company, so the model must not supply it. It doesn't say which of the 30 shops is meant, and place only narrows the search inside the company. (A) goes one step too far here. Without a place, the worker can't tell the freezers of 30 shops apart. (B) turns it round: the company would come from the model's words, and the useful filter would be gone. (C) looks strict, but the token knows no place. And an input that may only repeat the token has no use. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [Step 10, The brick: device tools](../step-10-devices-on-the-mcp-server/README.md#the-brick-device-tools)

**8. A.** The probes need something at the site that hears Bluetooth and speaks to the cloud. The boards have their own links, and their eight hours cover the longest failure. (B) would be tidy, but the three rooms would then depend on one more machine. They gain nothing from it. (C) was right until now. With the probes, nobody could see their readings. (D) solves an outage that the boards already survive, and leaves the probes unheard. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it). Read:* [Step 22, Key concepts](../step-22-the-gateway-on-a-raspberry-pi/README.md#key-concepts)

**9. D.** Nineteen of its 20 kinds were right all five times, so pass^5 is 95 percent. One kind of request holds all of its errors, and only that one is left to repair. (A) is right when the share of right answers decides. Here three kinds still fail the rule. (B) has two kinds that still fail the rule, and the fewest right answers. (C) has nearly the best total, but four kinds still fail the rule. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k). Read:* [Step 20, Key concepts](../step-20-prove-it-works/README.md#key-concepts)

**10. A.** The self-test asks if the stop came through the update unchanged, and it did. Everything else passed too, so 4.2 is good. The stop is still Lucio's. (B) leaves the update open for hours, though nothing is left to test. (C) takes a good update for a reset. Only a person who may do so clears a stop. (D) is right when a check fails. A stop that is still set after the restart is a check that has passed. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback). Read:* [Step 26, The brick: signed updates with rollback](../step-26-updates-you-can-trust/README.md#the-brick-signed-updates-with-rollback)

</details>

## Submission checklist

- [ ] `work/objective-map.md` with all 41 objectives mapped to your fork
- [ ] The scorer with tests passing
- [ ] A timed diagnostic of 35 questions, scored by domain
- [ ] Your three first objectives to revise, with reasons
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-30-done` and pushed to your fork.

## References

- [PCPAI-F exam guide](../exam/pcpai-f-guide.md)
- [The practice-questions skill](../docs/practice-questions.md)

---

[← Step 29](../step-29-ready-for-production/README.md) · [Roadmap](../README.md#roadmap) · [Step 31 →](../step-31-revise-weak-domains/README.md)
