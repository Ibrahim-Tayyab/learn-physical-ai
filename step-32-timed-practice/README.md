# Step 32: Timed Practice and Booking

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 32` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Two fixed mocks, each 70 questions in the exam's domain counts, sat under exam conditions: 120 minutes, no AI, no notes. You score each with your own scorer, review every miss by objective, and book PCPAI-F only when both mocks pass the readiness gate: 56 of 70 or better, with no domain below its minimum.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk books the exam for builders who are ready, not for those who hope. Show the evidence: two timed sittings that pass the gate.

> 🎓 **In a class?** This step is home work after **class 30 of 30**: do all of it at home, following the [class 30 workspace](../docs/classes/class-30.md). After it, submit milestone 8. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🧭 This step deploys nothing and adds no code to your store. It is graded pass or fail on the evidence in its `work/` folder, and it still keeps you building: a scorer, fault drills on your own store, and timed sittings.

> ⏱️ About 4 to 7 hours: two sittings of 2 hours, up to 1½ hours of review for each, and the booking decision.

## Learn first

- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): metrics you can defend: the gate is one
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure: review every miss by cause
- [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/): the method, applied to a decision

## Why this step matters

A mock you can repeat until you remember it measures memory. Two fixed mocks, each sat once under exam conditions and scored by domain, measure readiness, and the gate stops you booking on a lucky total with a weak domain behind it.

## What you will learn

- How to sit a 70-question paper in 120 minutes at a steady pace
- How to review misses by objective and cause, not by question
- How to decide, from evidence, whether to book

## What you will build

Two timed sittings (Mock A in `mock-a/`, Mock B in `mock-b/`), each scored with your step 30 scorer; a review of every miss by objective and cause; targeted revision between the mocks; and `work/booking-decision.md`: book now, or what you'll do first and when you'll sit again.

## Key concepts

- **Mock:** a full practice exam in the real exam's shape, sat once under its conditions
- **Readiness gate:** both mocks at 56 of 70 or better, with no domain below its minimum: 4 of 5, 6 of 8, 7 of 10, 6 of 8, 4 of 6, 6 of 9, 5 of 7, 5 of 7, 4 of 5 and 4 of 5
- **Review by cause:** sorting misses into didn't know, misread, ran out of time or second-guessed, because each has a different fix

## Prerequisites

- [Step 31](../step-31-revise-weak-domains/README.md) finished and tagged `step-31-done`.
- Your scorer from step 30.

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder, in a **new session**, as in every step ([set up once](../docs/your-coding-agent-and-github-desktop.md)). Claude never commits or pushes; you review and commit in GitHub Desktop. In these steps Claude is a coach and a builder of tools, never the answer key: no prompt below lets it show you a mock question or an answer before you've sat it.

## The mocks

- [Mock A questions](mock-a/questions.md) · [its own page](https://panaversity.github.io/learn-physical-ai/practice/mock-a.html) · answers in `mock-a/answers.md`
- [Mock B questions](mock-b/questions.md) · [its own page](https://panaversity.github.io/learn-physical-ai/practice/mock-b.html) · answers in `mock-b/answers.md`

Each has 70 questions in the exam's domain counts (5, 8, 10, 8, 6, 9, 7, 7, 5 and 5 for Domains 1 to 10), and none is shared with the other mock or with any step's practice questions. In each mock, 35 questions are on nine shared cases, and the others stand alone. Claude wrote them; an expert check of the keys is still owed. Both mocks are Version 2 (27 December 2026), so don't compare a score with one from the first version. You sit each mock only once, but if you sat the first version, you may sit Version 2 once too. Before you do, rename your old answers file (for example, to `work/mock-a/my-answers-v1.md`), so that you keep it. **Don't open a mock's questions or answers before you sit it.**

## Build it with Claude Code

**1. Start the step.**

```text
This is step 32 of the Physical AI Workers bootcamp. Read AGENTS.md and step-32-timed-practice/README.md, but don't open mock-a/ or mock-b/. Create step-32-timed-practice/work/ and NOTES.md. Don't commit or push.
```

**2. Sit Mock A under exam conditions.** Sit it in one of three ways. On [its own page](https://panaversity.github.io/learn-physical-ai/practice/mock-a.html), which keeps the time, shows no answer before the end and then gives you the lines to copy into `work/mock-a/my-answers.md`. Or on paper: print `mock-a/questions.md`, set a 120-minute timer, write your letters, then type them into the same file, one line per question like `12. B`. Or as a timed sitting with the practice-questions skill. Close every other window and every AI chat, except the skill's own session if you use it.

```text
Use the practice-questions skill to run Mock A as a timed sitting: mock-begin for mock-a, 120 minutes, one question at a time, no feedback and no help until mock-finish. It writes my answers to step-32-timed-practice/work/mock-a/my-answers.md.
```

**3. Score it with your own scorer.** The answer files got a new form on 27 December 2026 (`**12. B.**` in place of `12. **B.**`). If your scorer is older, ask Claude to make it read the new form, and test it with your own test keys.

```text
Run my scorer from step-30-know-the-exam/work/scorer/ on step-32-timed-practice/work/mock-a/my-answers.md and mock-a/answers.md. Save the report to work/mock-a-report.md with the total, every domain and whether the readiness gate is met.
```

**4. Review every miss by objective and cause.** Write the review yourself in `work/mock-a-review.md`: for each miss, the objective, the cause (didn't know, misread, ran out of time, second-guessed) and the fix. Then ask Claude to challenge it.

```text
Read my review in step-32-timed-practice/work/mock-a-review.md, the report and mock-a/answers.md. Tell me where I named the wrong cause, any pattern across my misses (a domain, a kind of exhibit, the last twenty minutes), and which two objectives to revise before Mock B. Don't show me any Mock B question.
```

**5. Revise, then sit Mock B the same way.** Revise the objectives from your review (a drill from step 31 is a good way), then, at least two days after Mock A, repeat instructions 2 to 4 for Mock B ([its own page](https://panaversity.github.io/learn-physical-ai/practice/mock-b.html)).

**6. Decide whether to book.** Write `work/booking-decision.md` yourself: both reports, the gate (met or not, on each mock), and your decision. If you're not ready, write what you'll revise and when you'll sit a Claude-written third mock from the practice-questions skill.

```text
Read my booking decision and both mock reports. Check my gate arithmetic against exam/pcpai-f-guide.md section 9, and tell me if my decision follows the evidence. Don't decide for me.
```

**7. Reflect, commit and tag.** Write your Reflection lines yourself, review the diff, commit, tag `step-32-done` and **Push origin**.

### Evidence to commit

- Both sittings, scored, with reports
- Your review of each mock by objective and cause
- `work/booking-decision.md`


## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what my scores say about whether I am ready, and what they can't say. Then ask me why I missed the questions I missed: knowledge, reading or time. Don't open the mocks. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-32.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten questions in the PCPAI-F style, from all ten domains, one from each. The first five are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other five stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Crates before the festival

> Tilga Drinks makes lemonade near Narva. A rinser, a filler and a capper stand in a row, each with its own board and its own place for a bottle. Rinsing takes 4 seconds, filling 5 and capping 3. A Workflow runs the line from job files. It finishes one bottle before it starts the next. After each report, it waits half a second before the next command.
>
> An AI Worker requests jobs and single actions over MCP, and each request takes it 20 seconds. A technician's bench tool talks to one board by cable. A syrup gets its sugar in five additions. The worker plans all the amounts first. Each must follow the last within ten seconds, or lumps form. The sugar sensor needs ten minutes to settle.
>
> Device keys are long random values. The cloud keeps only their hashes. New keys for all boards stop the line for a day.
>
> **Constraints**
>
> 1. From 18:15, the owner's policy allows the pump half power at most.
> 2. In June, before the festival, no working day may be lost without need.
> 3. Tilga pays for each crate within the limits. If a person has to step in, their hours are taken off the bill, and not the crate.

**1.** On 10 June, a laptop is stolen. It holds a copy of the cloud's device table from last night, with every row and column. What should happen to the boards' keys? *Choose one.*

- **A.** They are revoked today, and new ones are written
- **B.** They are revoked in July, after the festival
- **C.** They stay, but every board gets a new name
- **D.** They stay in use, and the theft is recorded

**2.** The worker makes a new syrup. How should it send the five additions to the tank? *Choose one.*

- **A.** As a local rule that adds sugar up to a set level
- **B.** As a script that runs through the bench tool
- **C.** As one job file that lists all five additions
- **D.** As five single requests, each after a new reading

**3.** At 17:50, the worker requests a cleaning job that would start at once. If it ends halfway, soap stays in the pipes overnight. The job file says:

```text
step   starts after   takes     pump
1      0 min          5 min     40 percent
2      5 min          10 min    50 percent
3      15 min         5 min     80 percent
4      20 min         10 min    40 percent
```

What should the gate decide? *Choose one.*

- **A.** Refuse the whole job, and name step 3
- **B.** Allow it, with step 3 cut to 50 percent
- **C.** Allow steps 1 and 2, and refuse the rest
- **D.** Allow the whole job, just as it stands

**4.** For the festival, the line has to finish a bottle every six seconds. How can it reach that? *Choose one.*

- **A.** Raise the filler's limit, so that it fills in half the time
- **B.** Send every machine its next command before it has reported
- **C.** Let the three machines work at once, with one command each
- **D.** Send each command as soon as the last report has arrived

**5.** The record for May shows:

```text
crates that left the line            4,100
outside the limits                      60
a person had to step in                 40
in both of the last two groups           5
```

How many crates should Tilga be asked to pay for? *Choose one.*

- **A.** 4,040 crates
- **B.** 4,060 crates
- **C.** 4,000 crates
- **D.** 4,005 crates

#### Single questions

**6.** A startup in Lugo offers an AI Worker to a butcher who ages beef. The worker controls the climate of the ageing room. The butcher buys the meat, decides how long it hangs, and sells it by grade. Bad beef from the farm stays bad beef in any room. The butcher wants to pay for results. For which unit should the startup ask a price? *Choose one.*

- **A.** For each alert that the butcher gets in time
- **B.** For each day on which the room stays in its range
- **C.** For each sensor and fan that the worker looks after
- **D.** For each kilo that is sold in the highest grade

**7.** A chocolate maker in Ghent builds a small model of a sprinkler. A board on USB power moves a small servo, which has its own batteries. The servo shakes and turns at random. The team measures:

```text
servo's batteries, servo at rest         6.0 V
servo's batteries, servo moving          5.8 V
board's supply                           5.0 V, steady
board's signal, against board's ground   0 to 3.3 V, clean
board's ground against servo's ground    0.4 to 1.9 V, moving
```

What should they change? *Choose one.*

- **A.** Join the two grounds
- **B.** Power the servo by USB
- **C.** Put in fresh batteries
- **D.** Add a voltage divider

**8.** In an ice cream factory in Split, a Workflow fills a tray of moulds and then lowers it. Nobody pressed a stop, but the Workflow was interrupted for a minute. Each command is valid for 20 seconds. After the restart, the team sees:

```text
Workflow   step 3, lower the tray: sent 10:14:02, no result saved
board      step 3 received 10:14:03
board      switch at the bottom closed 10:14:06: tray is down
board      now 10:15:10, tray is down, no fault
```

What should the Workflow do now? *Choose one.*

- **A.** Save step 3 as done, and go on with step 4
- **B.** Begin the job again with its first step
- **C.** Wait until a person has looked at the tray
- **D.** Lower the tray again, with a new command

**9.** A flower wholesaler in Quito has fans and scales on an MQTT broker, each with its own password and its own topics. All scales run the same program, which only sends weights. Today's log of the broker:

```text
09:12  unknown phone, no password       connect    refused
09:13  unknown phone, no password       connect    refused
09:40  scale-2, password correct        publish to fan-1/commands   refused
09:41  scale-2, password correct        publish to fan-3/commands   refused
09:42  scale-1, password correct        publish to scale-1/readings  ok
```

What should the team do first? *Choose one.*

- **A.** Change the passwords of all scales and fans today
- **B.** Block scale-2's password, and look at the scale
- **C.** Take the command topics out of scale-2's rules
- **D.** Nothing, as the broker's rules have refused it all

**10.** A maker of plant lights for nurseries builds each release twice, on two clean computers. Today the two images don't match. The team compares them:

```text
source              same tag on both
compiler            same fixed version on both
libraries           same lock file on both
images differ in    19 bytes, all in one line of text:
    image 1         "built 04 May 10:12:31"
    image 2         "built 04 May 10:15:02"
```

What should the team do before the release? *Choose one.*

- **A.** Fix the versions of all tools, and build twice again
- **B.** Release image 1, and explain the 19 bytes in the notes
- **C.** Take the build time out, and build twice again
- **D.** Build only once from now on, and keep that image's hash

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** The table holds only hashes, and nobody can sign in with a hash of a long random key. New keys would cost a day in June for nothing (constraint 2). (A) is right at once when a key itself has been stolen, even in June. No key was on this laptop. (B) would be the worst plan for stolen keys, because the thief gets weeks. For hashes, it is still a day for nothing. (C) changes something that protects nothing. A board is known by its key, not by its name. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [Step 7, Key concepts](../step-07-devices-with-their-own-keys/README.md#key-concepts)

**2. C.** The amounts are known before the start, and each addition must follow within ten seconds. A job file passes the gate once as a whole, and then its commands don't wait for the worker. (A) would keep adding while the sensor is still settling, so the syrup would get too much sugar. (B) needs a technician with a cable, and it goes round the gate. (D) is right when each amount depends on the reading before it. Here a reading needs ten minutes and a request 20 seconds, so lumps would form. *PCPAI-F Domain 5, Devices as tools (5.3 Reach devices three ways: MCP, a command-line tool and chained jobs). Read:* [Step 14, Key concepts](../step-14-a-small-line-robots-on-one-job/README.md#key-concepts)

**3. D.** Step 3 is the only one above half power. It runs from 18:05 to 18:10, and the lower limit begins at 18:15 (constraint 1). Step 4 needs only 40 percent. (A) is right when step 3 would still run at 18:15 or later. It ends five minutes before that. (B) would keep a limit that doesn't apply yet. And a gate allows or refuses a job, but doesn't rewrite it. (C) ends the job halfway and leaves soap in the pipes. A job is allowed or refused as a whole, before it starts. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it). Read:* [Step 14, The brick: the line job](../step-14-a-small-line-robots-on-one-job/README.md#the-brick-the-line-job)

**4. C.** Now a bottle takes 4 + 5 + 3 seconds and three waits, which makes 13.5. If all three work at once, the filler sets the pace, with 5.5 seconds for each bottle. (A) passes a limit to get a job done, and it still leaves 11 seconds for each bottle. (B) makes the line faster until something jams. A machine gets a new command only after its report on the last one. (D) saves the three waits, so a bottle still takes 12 seconds. It would be enough for a smaller goal. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device). Read:* [Step 14, Key concepts](../step-14-a-small-line-robots-on-one-job/README.md#key-concepts)

**5. A.** Only the crates outside the limits don't count, and 4,100 - 60 = 4,040. Help from a person lowers the bill by hours, and not by crates (constraint 3). (B) leaves out only the crates where a person stepped in, and asks money for crates outside the limits. (C) takes off both groups, although help costs hours and not crates. It also counts the five crates in both groups twice. (D) is right when a crate with help from a person doesn't count either: 60 + 40 - 5 = 95 crates fewer. Here that help is taken off in hours. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome). Read:* [Step 21, Key concepts](../step-21-capstone-i-the-physical-factory/README.md#key-concepts)

**6. B.** The climate is what the worker can deliver and prove. The grade also depends on the farm and on the butcher's own decisions. (A) counts messages. A worker that prevents trouble would earn less than one that reports it. (C) is easy to count, but it is a price for equipment, and the butcher asked to pay for results. (D) is closest to the butcher's own profit, and fits when the seller controls the whole way to it. Here the startup would pay for a farm's bad beef. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome). Read:* [Step 20, Key concepts](../step-20-prove-it-works/README.md#key-concepts)

**7. A.** The signal is clean at the board, but the servo measures it against its own ground, and the two grounds drift apart. With a common ground, both see the same signal. (B) would share a ground, but a servo's current can pull the board's supply down. That is why it has its own. (C) helps when the voltage falls as the servo moves. It falls only from 6.0 to 5.8. (D) protects a board's input from 5 V. Here the signal goes out of the board, at 3.3 V. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs). Read:* [Safety rules: Electrical safety (Kit track)](../docs/safety-rules.md#electrical-safety-kit-track)

**8. A.** The switch has measured that the tray is down, so step 3 happened. Only the saved result was missing. (B) would fill the same moulds a second time. The board's report tells how far the job got. (C) is right when nobody can tell where the tray is, or after a stop. Here a switch has measured it. (D) is right when the board reports that the tray is still up. Then the old command has expired, and a new decision is needed. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands). Read:* [Step 14, Key concepts](../step-14-a-small-line-robots-on-one-job/README.md#key-concepts)

**9. B.** A scale's program never sends commands, so somebody else is using scale-2's password, or its program was changed. The rules held, but that door is no longer safe. (A) stops work in the whole hall. Each device has its own password, and only one of them looks stolen. (C) changes nothing. The broker refused both messages, so the rules don't allow those topics now. (D) is right for the phone alone, which never got in. Scale-2 signs in with a correct password. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules). Read:* [Step 23, The brick: the site's device network](../step-23-devices-that-cant-use-wifi/README.md#the-brick-the-sites-device-network)

**10. C.** Everything that goes in is the same, except the clock. Without the time in the image, two builds match, and anyone can check the release later. (A) is the usual cure for two different images. Here the tools and libraries are already the same on both. (B) is honest, but nobody could rebuild that image later and get the same hash. (D) ends the message, not the difference. Nobody would notice a real one either. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [Step 29, Key concepts](../step-29-ready-for-production/README.md#key-concepts)

</details>

## Submission checklist

- [ ] Mock A and Mock B each sat once in 120 minutes, with no AI and no notes
- [ ] Both scored with your own scorer, by domain
- [ ] A review of every miss by objective and cause
- [ ] A booking decision that follows the gate
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-32-done` and pushed to your fork.

## References

- [PCPAI-F exam guide](../exam/pcpai-f-guide.md)
- [The practice-questions skill](../docs/practice-questions.md)

---

[← Step 31](../step-31-revise-weak-domains/README.md) · [Roadmap](../README.md#roadmap)
