# Step 31: Revise Your Weak Domains

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 31` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You revise by objective, not by chapter. A written plan ranks your weak objectives from step 30. For each, Claude plants a fault in your own store on a throwaway `drill/<objective>` branch (an expired command that still runs, a stop latch that resets on boot, a gateway that forwards anything), and you find and explain it with AI closed. Then you rebuild one weak objective from scratch, and finish with a pace drill.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk's builders will meet real faults on real sites with nobody to ask. Revise the way the work will test you: find the fault in your own system, explain it, and fix it yourself.

> 🎓 **In a class?** This step is home work after **class 30 of 30**: do all of it at home, following the [class 30 workspace](../docs/classes/class-30.md). Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🧭 This step deploys nothing and adds no code to your store. It is graded pass or fail on the evidence in its `work/` folder, and it still keeps you building: a scorer, fault drills on your own store, and timed sittings.

> ⏱️ About 5 to 9 hours: 1 for the plan, 3 to 6 for the drills, 1 for the rebuild, and up to 1 for the pace drill.

## Learn first

- [Chapter 41: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/check-yourself/): flashcards and questions for Chapter 41, to revise by objective
- [Chapter 42: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/check-yourself/): flashcards and questions for Chapter 42
- [Chapter 43: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/check-yourself/): flashcards and questions for Chapter 43
- [Chapter 44: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/check-yourself/): flashcards and questions for Chapter 44
- [Chapter 45: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/check-yourself/): flashcards and questions for Chapter 45
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure: diagnose by cause
- [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/): recovering by cause
- [33.8 When Claude Code gets it wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/when-claude-code-gets-it-wrong/): when Claude Code gets it wrong: find it yourself

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

## Why this step matters

Re-reading feels like revision but tests nothing. A fault in your own code, found without help, tests exactly what the exam and a client's site will: can you see where the check is missing and explain why it matters? Doing it on a throwaway branch keeps your real work safe.

## What you will learn

- How to revise by objective from evidence
- How to diagnose a planted fault in your own system without AI
- How to rebuild a weak part from your understanding, not from memory of the code
- How to keep pace: about a minute and three quarters a question

## What you will build

`work/revision-plan.md` ranked from your step 30 evidence; at least six fault drills on `drill/<objective>` branches, each planted by Claude and diagnosed by you with AI closed, with your diagnosis written before you look at the answer; one weak objective rebuilt in a scratch folder; and a 20-question pace drill.

## Key concepts

- **Fault drill:** a single fault planted in your own system for you to find and explain
- **Throwaway branch:** a Git branch you delete afterwards, so a planted fault never reaches your real work
- **Pace:** the time you can spend per question: 120 minutes for 70 questions is about 1 minute 43 seconds

## Prerequisites

- [Step 30](../step-30-know-the-exam/README.md) finished and tagged `step-30-done`.
- Your step 30 diagnostic report and objective map.

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder, in a **new session**, as in every step ([set up once](../docs/your-coding-agent-and-github-desktop.md)). Claude never commits or pushes; you review and commit in GitHub Desktop. In these steps Claude is a coach and a builder of tools, never the answer key: no prompt below lets it show you a mock question or an answer before you've sat it.

## Build it with Claude Code

**1. Start the step and write your plan.** In `work/revision-plan.md`, rank at least six objectives to revise, from your step 30 report (confident-and-wrong first), with what you'll do for each. Write it yourself and commit it before step 2.

```text
This is step 31 of the Physical AI Workers bootcamp. Read AGENTS.md and step-31-revise-weak-domains/README.md. Create step-31-revise-weak-domains/work/ and NOTES.md. Then read my revision plan in work/revision-plan.md and my step 30 report, and tell me if any ranking doesn't follow the evidence. Don't change my plan, don't open the mocks, and don't commit or push.
```

**2. Make a throwaway branch for each drill.** In GitHub Desktop, create a branch `drill/<objective>` (for example `drill/4.4`) from your latest step. Each drill uses its own branch, and you delete it at the end.

**3. Have Claude plant one fault, without telling you where.**

```text
I'm on the branch drill/<objective> in my fork. Plant exactly one realistic fault in my step 29 store that breaks objective <objective> from exam/pcpai-f-guide.md (for example, for 4.4, a command that still runs after it expires). Make it look like an honest mistake, keep every test file unchanged, and don't tell me which file or line you changed. Write the answer (file, line, what you changed and why it breaks the objective) to step-31-revise-weak-domains/work/drills/<objective>-answer.md and tell me only the file name of that answer, so I don't open it until I'm done.
```

**4. Find it with AI closed.** Close the session. Run the tests, read the logs and the code, and write in `work/drills/<objective>-diagnosis.md`: the symptom, where the fault is, why it breaks the objective, which check should have caught it, and your fix. Then open the answer and mark yourself right or wrong.

**5. Fix it, then delete the branch.** Fix it yourself, run the tests, record the result, then switch back and delete the `drill/` branch in GitHub Desktop. Repeat steps 2 to 5 for each objective in your plan (at least six).

**6. Rebuild one weak objective from scratch.** Pick the weakest objective after the drills and rebuild it in `work/rebuild/` without looking at your old code: for example, the twin's expiry and revision check, or the gateway's per-device rule. Then compare.

```text
I've rebuilt objective <objective> in step-31-revise-weak-domains/work/rebuild/ without looking at my old code. Compare it with my step 29 version: what does my rebuild miss, what does it do better, and which test would catch each difference? Don't fix my rebuild.
```

**7. Pace drill.** Twenty practice questions in 35 minutes, AI closed.

```text
Use the practice-questions skill to give me a 20-question pace drill from steps 1 to 29, weighted to the objectives in my revision plan, none I've seen in my step 30 diagnostic. Time me for 35 minutes with no feedback until the end, then score it with my scorer and save the report to step-31-revise-weak-domains/work/pace-report.md.
```

**8. Reflect, commit and tag.** Write your Reflection lines yourself, review the diff, commit, tag `step-31-done` and **Push origin**.

### Evidence to commit

- `work/revision-plan.md`
- At least six drills, each with your diagnosis written before the answer, the answer, and whether you were right
- `work/rebuild/` and the comparison
- The pace drill report


## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me about the fault I found hardest: its first sign, my first wrong idea and the fact that settled it. Then ask me for the rule I will remember. Don't open the mocks. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-31.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten questions in the PCPAI-F style, from all ten domains, one from each. The first five are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other five stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Eight roofs on an island

> Sipka Nursery grows young trees in eight greenhouses on a small island. Each house has a board with a temperature sensor, a roof vent and room for 120 readings. The boards reach the twin through a gateway. The only wind meter is wired to the gateway, on its mast.
>
> The link to the mainland fails on most days, often for hours. In March, the gateway itself stood still for five hours. The twin confirms each reading that it has stored. On each new link, it first names the last one that it holds. The nursery pays for every reading sent over the link.
>
> An AI Worker may do two things. It may ask for a vent to open for a set time, which the board counts itself. It may change the temperature at which a board opens its vent, and the board uses the new value from midnight on.
>
> **Constraints**
>
> 1. A strong wind breaks an open vent within minutes. In a closed house, heat harms the trees after three hours. Staff can reach any house within one hour.
> 2. The buyer's record must show every house at least once every five minutes, also during an outage.

**1.** A board has just started and knows nothing yet about the weather. In which position should it hold its vent? *Choose one.*

- **A.** Fully closed
- **B.** As it last was
- **C.** Fully open
- **D.** Half open

**2.** The vents must react to strong wind. Where should this rule run? *Choose one.*

- **A.** On the gateway, and a board that no longer hears it stays as it is
- **B.** On each board, which compares its own reading with the wind limit
- **C.** On the gateway, and a board that no longer hears it takes its safe state
- **D.** In the twin, which gets the wind value and sends every board a command

**3.** The boards should lose no reading if the gateway stands still again as it did in March. How often should a board take a reading, if the nursery wants as many as possible? *Choose one.*

- **A.** Every minute
- **B.** Every five minutes
- **C.** Every three minutes
- **D.** Every two minutes

**4.** It is noon, and the link is up. House 5 is at 29 °C, its vent is closed, and the air outside is at 20 °C. The young trees there should have it cooler until five. What should the worker do? *Choose one.*

- **A.** Send the gateway a rule that opens the vent until five
- **B.** Ask for the vent to open for the next five hours
- **C.** Ask for the vent to open now, and to close at five
- **D.** Lower the temperature at which the board opens the vent

**5.** The gateway sends its readings in the order of their ids. The link breaks while it is sending. When the link returns, the two sides look like this:

```text
gateway   sent                    1 to 300
gateway   confirmations received  1 to 200
gateway   new since then          301 to 340
twin      stored in its table     1 to 260
```

Which readings should the gateway send now? *Choose one.*

- **A.** 301 to 340
- **B.** 1 to 340
- **C.** 201 to 340
- **D.** 261 to 340

#### Single questions

**6.** A startup in Kunming builds workers for flower wholesalers. It wants to tell clients that its system is ready for the Model Hardware Standard. A script lists which part of the code uses which:

```text
part                  uses
equipment contract    MHS adapter
twin                  equipment contract
device tools          equipment contract
gate                  MHS adapter (to read device limits)
```

What should the startup change before it says so? *Choose one.*

- **A.** Change no code, and mark in the notes which fields are guesses
- **B.** Let the gate read the limits through the equipment contract
- **C.** Take the adapter out until the specification is published
- **D.** Let the twin and the tools use the adapter directly as well

**7.** An ice cream shop in Bari has a display freezer whose own controller accepts set points from -22 to -14 °C. The ice cream gets too soft above -16. A startup puts its board between the twin and this controller, and every set point passes through the board. What should the reference file say about the set point? *Choose one.*

- **A.** -22 to -16 °C, enforced by the controller
- **B.** -22 to -14 °C, enforced by the controller
- **C.** -22 to -14 °C, with a note to stay under -16
- **D.** -22 to -16 °C, enforced by the board

**8.** A flower wholesaler in Lagos lets Tomi close the loading door through an AI agent. The owner agrees that Tomi should do this every day at 17:30. Today it was refused. Lagos is one hour ahead of UTC.

```text
Tomi's role        may request: fan, light, loading door
agent "Planner"    may request: fan, light
owner's policy     loading door: 07:00 to 17:00 UTC
door's own limit   doesn't close on an object
```

What should the owner change? *Choose one.*

- **A.** The hours in the policy
- **B.** What Planner may request
- **C.** What Tomi's role may request
- **D.** The door's own limit

**9.** A maker of ginger beer in Cork moves its filling valve from the simulator to a low-voltage bench. The valve and a small pump share one set of batteries. Some bottles get too much. The team measures how long the valve takes to close:

```text
              simulator   bench     voltage on the bench
pump off      0.2 s       0.2 s     6.0 V
pump on       0.2 s       0.9 s      4.3 V
```

What should the team do, besides writing the gap down? *Choose one.*

- **A.** Give the valve its own batteries, and test again
- **B.** Set the simulator to 0.9 s, and run the tests again
- **C.** Close the valve 0.7 s earlier when the pump is on
- **D.** Choose a faster valve, and run the bench test again

**10.** A chain of 40 chocolate shops sends its boards a new version. The old one misses some open doors, and chocolate melts. Building another version takes three weeks. The first board has run the new one for three days. Every board restarts itself at 03:00 each night. The written rule for the next stage: no crash, no rollback, and free memory never under 60 KB. The numbers were the same on all three days:

```text
hours since restart    0     6     12    18    23
free memory, KB        120   114   108   102   97
older version, KB      120   120   120   120   120
crashes 0, rollbacks 0, missed health messages 0
```

What should the team do now? *Choose one.*

- **A.** Stay with one board until the memory has reached 60 KB
- **B.** End the rollout, and send a version without the memory fault
- **C.** Raise the memory limit to 100 KB, and start the next stage
- **D.** Start the next stage, and plan a repair for the memory

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** Wind breaks an open vent within minutes, and heat needs three hours to do harm. Staff are there within one hour (constraint 1). (B) may be open, and the wind may have risen since then. (C) is the safe state where heat is the faster danger. Here the wind is much faster. (D) looks like a middle way, but a strong wind also breaks a vent that is partly open. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state). Read:* [Step 3, Key concepts](../step-03-actuators-with-limits/README.md#key-concepts)

**2. C.** The gateway has the only wind meter, and it works while the mainland is out of reach. It can also stand still, so each board needs an answer to its silence. (A) works until the gateway stands still, as it did in March. Then a vent could stay open in a storm. (B) is the best place for a rule when the board can measure the danger. These boards measure temperature only. (D) sees all houses at once, but the link fails on most days, often for hours. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [Step 24, Key concepts](../step-24-when-the-connection-is-weak/README.md#key-concepts)

**3. C.** Five hours are 300 minutes, and 120 readings at three minutes each cover 360. At two minutes, they cover only 240. (A) fills the store after two hours, and three hours of readings would be lost. (B) is safe for ten hours and just keeps the buyer's rule. But it takes fewer readings than the store allows. (D) fills the store after four hours, so the first hour of readings would be pushed out. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once). Read:* [Step 9, Key concepts](../step-09-the-equipment-brick/README.md#key-concepts)

**4. B.** The trees need the cooler air now, and a new temperature would count only from midnight on. The board counts the five hours itself, so the vent closes even if the link fails. (A) is right for a rule that needs the wind meter and is set by the nursery. The worker may ask for an opening or change a temperature, but not write rules for the gateway. (C) needs a second command at five. The link fails on most days, and then the vent would stay open. (D) is usually better than moving a vent by command, because the board then acts by itself. Here the change comes at midnight, long after five. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages). Read:* [Step 15, Key concepts](../step-15-edge-intelligence-and-failure/README.md#key-concepts)

**5. D.** On the new link, the twin names 260 as the last reading that it holds. So 201 to 260 did arrive, and only their confirmations were lost. (A) takes "sent" for "stored". Readings 261 to 300 never arrived. (B) would leave no gap, but the twin already holds the first 260, and the nursery would pay for them again. (C) is right when the gateway knows only the confirmations. Here the twin names its last reading, and the nursery would pay for 60 readings a second time. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect). Read:* [Step 24, The brick: store-and-forward and site rules](../step-24-when-the-connection-is-weak/README.md#the-brick-store-and-forward-and-site-rules)

**6. B.** When the specification comes, only the adapter should change. The gate uses it directly, so the gate might have to change too. (A) is worth doing in any case. It leaves the gate tied to a shape that may change. (C) is honest about what is published. But a separate adapter claims nothing, and it is what keeps the later change small. (D) gives every part the same shape, but then every part has to change with the standard. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [Step 18, The architecture](../step-18-ready-for-mhs/README.md#the-architecture)

**7. D.** The file has to give the range that is safe for this shop, and name who really keeps it. The controller would accept -15, so the board has to refuse it. (A) has the right range, but the controller doesn't keep it. A reader would trust a check that doesn't exist. (B) is true of the machine. It would let a request for -15 through, and the ice cream would suffer. (C) leaves the limit to whoever reads the note. Nothing would refuse -15. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits). Read:* [Step 8, The brick: the driver and the reference file](../step-08-the-device-describes-itself/README.md#the-brick-the-driver-and-the-reference-file)

**8. B.** A request needs the person's role and the agent's grant, and Planner has none for the door. At 17:30 in Lagos it is 16:30 UTC, so the policy already allows it. (A) is right for a request after 17:00 UTC. That is 18:00 in Lagos. (C) is right when the person lacks the right. Tomi's role includes the loading door. (D) is what the door itself refuses, such as closing on an object. It says nothing about who may ask, and it must not be loosened for a request. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need). Read:* [Step 11, Key concepts](../step-11-owners-agents-and-the-gate/README.md#key-concepts)

**9. A.** The valve is as fast as in the simulator until the pump pulls the voltage down. So the cause is the shared batteries, and that can be repaired. (B) is right when a real part is simply slower than its model. This valve needs 0.2 s as long as it gets 6 V. (C) hides the cause. The delay would change again with the next load on the batteries. (D) changes a part that works. A new valve would share the same batteries with the pump. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [Step 19, Key concepts](../step-19-from-simulator-to-the-bench/README.md#key-concepts)

**10. D.** The new version loses about 1 KB an hour. That is a leak, and often a reason to stop. Here every restart gives the memory back, so it stays above 95 KB and the written rule is met. The other shops stop losing chocolate now, and the leak still gets its repair. (A) waits for something that can't happen, because the count begins again every night. (B) is right when boards run for months without a restart. Then the memory would reach the limit after 60 hours. Here it only leaves the old fault in 39 shops for three weeks. (C) sounds careful, but the boards reach 97 KB each night. The rollout would stop although nothing is in danger. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own). Read:* [Step 28, Key concepts](../step-28-a-fleet-you-can-watch/README.md#key-concepts)

</details>

## Submission checklist

- [ ] A revision plan ranked from your step 30 evidence
- [ ] At least six fault drills, each diagnosed with AI closed before the answer was opened
- [ ] One weak objective rebuilt and compared
- [ ] A 20-question pace drill in 35 minutes, scored
- [ ] Every `drill/` branch deleted; no planted fault in any step folder
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-31-done` and pushed to your fork.

## References

- [PCPAI-F exam guide](../exam/pcpai-f-guide.md)
- [The practice-questions skill](../docs/practice-questions.md)

---

[← Step 30](../step-30-know-the-exam/README.md) · [Roadmap](../README.md#roadmap) · [Step 32 →](../step-32-timed-practice/README.md)
