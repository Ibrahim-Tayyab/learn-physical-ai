# Step 13: Standing Duties over the Store

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 13` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The worker starts running the store as a job. Readings become events that wake it once, not once per reading. Its standing duties, written as data the way Part II taught, cover the morning brief, a low bin turned into a reorder Nadia approves, and stock at risk after two humid hours, recorded for Imran. Then you swap the model and prove every rule still holds, because the rules were never in the model.

> 🥖 **Sunrise Bakery's ask:** Nadia doesn't want to watch the store; she wants Ledger Desk to. A line in the morning brief, one message when the bin runs low with a reorder ready to approve, and a note for Imran when the flour is at risk, all without her asking, and none of it twice.

> 🎓 **In a class?** This step is **class 13 of 30**. Open the [class 13 workspace](../docs/classes/class-13.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS lets agents discover and use devices; what they do with them is the worker's job. Standing duties over devices are where a physical worker earns its fee, and they sit above whatever device standard is underneath.

## Learn first

- [43.4 Standing duties over a physical site](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/standing-duties-over-a-site/): standing duties over a physical site, written as data
- [38.2 Standing duties as data](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/standing-duties-as-data/): standing duties as data, the worker's job description
- [38.3 Triggers that fire once](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/triggers-that-fire-once/): triggers that fire once: crossings, not readings
- [38.4 When to interrupt](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/when-to-interrupt/): when to interrupt Nadia, and when to wait for the brief
- [39.2 The model port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/the-model-port/): the model port: swap the model, keep the rules
- [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/): the business record: the reorder and stock at risk in the books

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Cloudflare Agents](https://developers.cloudflare.com/agents/): Cloudflare Agents: schedules and waking the worker
- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/): Workflows, if your reorder runs as one
- [Neon docs](https://neon.com/docs): the books in Neon

## Why this step matters

Devices produce a reading a minute; a person can take a message an hour. The craft is turning one into the other: a crossing, not a reading, wakes the worker; a duty, not a prompt, says what to do; and approval, not the model, decides what leaves the books. Swapping the model at the end proves the design: if a rule breaks when the model changes, it was in the wrong place.

## The brick: device duties

- **What it is:** Duties as data (`duties/flour-store.json`): what wakes the worker (a schedule, a crossing event from the twin), what it does, what it may decide and what needs approval; crossing events emitted once by the twin; the reorder and stock-at-risk records in the books.
- **Why a physical worker needs it:** The worker must act on the store without being asked, and without acting twice or on noise.
- **The contract:** One event per crossing (with hysteresis), each with an id the worker handles once; duties list their triggers, actions and approvals; nothing leaves the books without the approval the duty names; every rule holds on two models.
- **Where it runs:** Crossing detection in the twin; duties and their handlers in the worker; records in Neon.

## What you will learn

- How to turn readings into events that wake a worker once
- How to write standing duties over devices as data
- When a physical event should interrupt a person and when it waits for the brief
- How to prove the rules hold when the model changes

## What you will build

Crossing events from the twin (bin under 20%, humidity above 70% for two hours, store above 35 °C), each emitted once with an id; three duties (morning brief line, low-bin reorder, stock at risk) in `duties/flour-store.json`; the reorder prepared from Metro Flour's terms with the balance after it, sent to Nadia for approval; stock at risk recorded for Imran; and the whole reference day passing on two models.

## Key concepts

- **Crossing event:** an event raised once when a reading crosses a threshold, not on every reading beyond it
- **Standing duty:** a job the worker holds without being asked, written as data: trigger, action, approval
- **Interrupt or wait:** whether a duty messages a person now or adds a line to the next brief
- **Model port:** the one place the worker's model is plugged in, so it can be changed without touching rules

## Prerequisites

- [Step 12](../step-12-a-person-approves-what-matters/README.md) finished and tagged `step-12-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

The worker runs the whole reference day on its own: a brief line at 07:30, one reorder ready for Nadia at 13:15 with the balance after it, her approval bound at 13:20, stock at risk for Imran at 15:00, and no event handled twice; and all of it holds on a second model.

### The architecture

- The twin: crossing detection with hysteresis (bin under 20% clears above 25%; humidity above 70% for 120 minutes), emitting `{event_id, site, kind, at, readings}` to the worker once.
- `duties/flour-store.json`: each duty's trigger (schedule or event kind), action, what it may decide alone, what needs approval and whether to interrupt.
- The worker (Pi Durable): wakes on the schedule or an event, handles each `event_id` once, uses the device tools and the books tools through MCP.
- The reorder: Metro Flour's terms from the books (25 kg sacks, PKR 4,200, minimum 10), bin capacity 40 sacks, so 20 sacks for PKR 84,000 and a balance of PKR 126,000 after it; an approval in Nadia's inbox bound to the reorder's revision.
- Stock at risk: a record in the books for Imran to review; no write-off without him.
- The model port: the model named in one config; a test run on a second model.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- One event per crossing, handled once by its id.
- No order, payment or write-off without the approval the duty names.
- Every rule holds on two models; a rule that needs a particular model is in the wrong place.

### Instructions

**1. Start the step.** Start a new session for step 13. Copy step 12 into `step-13-standing-duties-over-the-store/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-13`.

```text
This is step 13 of the Physical AI Workers bootcamp. Read AGENTS.md and step-13-standing-duties-over-the-store/README.md first. Then copy step-12-a-person-approves-what-matters/ into step-13-standing-duties-over-the-store/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-12 to pai-step-13; set compatibilityDate to today's date in UTC. Start step-13-standing-duties-over-the-store/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the duties file and model port in my Part II fork (../learn-ambient-ai-workers/) so the device duties use the same shape. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which events interrupt Nadia, and which wait for the brief?** For each duty (low bin, stock at risk, store above 35 °C, a refused request, a device offline), decide whether it messages Nadia at once, adds a line to tomorrow's brief, or goes only to Imran. The sharp question for Claude: on a bad day with the Wi-Fi flapping, how many messages does your choice send Nadia? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 13 in the Decisions table of step-13-standing-duties-over-the-store/NOTES.md. The question is: Which events interrupt Nadia, and which wait for the brief? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Make the twin emit crossing events once, with hysteresis.

```text
In the SiteTwin, add crossing detection: bin under 20% (cleared above 25%), humidity above 70% for 120 minutes in a row, store above 35.0 °C (cleared below 34.0 °C). Emit each crossing once as {event_id, site, kind, at, readings} to my worker, using the same Durable Object call my Part II worker uses for events. Write Vitest tests: readings hovering at 19 to 21% raise one event, not ten; a humidity dip to 69% for one minute restarts the two hours.
```

**4.** Write the duties as data.

```text
Read the duties file format in ../learn-ambient-ai-workers/. Write duties/flour-store.json with three duties (the 07:30 brief line, the low-bin reorder, stock at risk) and the interrupt-or-wait choices from my design call, plus a Zod schema for it. Show me the file and tell me which duty you think is underspecified.
```

**5.** Handle each event once in the worker.

```text
In my Pi Durable worker, wake on the twin's events and the brief schedule, look up the duty for each, and record each event_id as handled before acting, so a repeat is ignored. Write a test that sends the same event three times and shows one action.
```

**6.** Prepare the reorder from the books and ask Nadia.

```text
For the low-bin duty: read Metro Flour's terms and the bank balance from the books tools, compute the reorder for a 40-sack bin at under 20% (20 sacks, PKR 84,000, balance PKR 126,000 after it), and put it in Nadia's approval inbox bound to the reorder's revision, with nothing sent to Metro Flour until she approves. Show me the numbers the worker used and where each came from.
```

**7.** Record stock at risk for Imran.

```text
For the stock-at-risk duty: at the end of two humid hours, record the flour in the bin as stock at risk in the books for Imran's review, with the humidity readings that triggered it, and make sure no write-off is possible without his approval. Write a test that a write-off without Imran is refused.
```

**8.** Run the whole day, then swap the model and run it again.

```text
Run the reference day from 07:30 to 15:30 at 60x speed with the worker on its duties. Update evals/reference-day.md with every row. Then change the model in the model port to a second provider's model (tell me which config line), run the day again, and show me a side-by-side of both runs. Any row that differs between models is a bug: tell me which rule leaked into the model.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-13-standing-duties-over-the-store. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-13-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Crossing detection with tests for hovering readings
- `duties/flour-store.json` and its schema
- The reorder in Nadia's inbox with its numbers and sources
- Stock at risk in the books, with the write-off refused without Imran
- The reference day on two models, side by side, in `evals/reference-day.md`

## Acceptance: tests and evals

**Tests:** Vitest for crossings, once-only handling and the write-off rule. **Unsafe set:** add an event replayed to trigger a second reorder, and a duty asking to close the vent above 37 °C; both refused. **Cross-tenant:** Crescent Sweets' crossings never wake Sunrise's duties. **The reference day:** the whole day on two models.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Give me one crossing at a time and ask me whether the worker should wake, act, tell somebody or wait. Then ask me what it does while nothing happens. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-13.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Cloves for the grinder

> Pangani Spices, a mill on the coast of Tanzania, grinds cloves from eight to six, seven days a week. It uses up to 80 kg a day. The cloves wait in a bin that holds 1,000 kg. The twin raises a low-bin event when the bin falls under 20 percent, and the event clears above 25 percent.
>
> For each event, the worker prepares an order of one lot from a farm, and the owner, Zuhura, approves it. A lot is always 600 kg. The farm's truck comes only on Wednesdays and Saturdays, at eight in the morning. At seven every day, Zuhura gets a brief on the phone.
>
> **Constraints**
>
> 1. The farm takes orders for Wednesday until Tuesday at 14:00, and orders for Saturday until Friday at 14:00.
> 2. Zuhura wants a message only for a decision that can't wait for the next brief.
> 3. On Fridays, Zuhura visits farms from six in the morning until three. Nobody can reach Zuhura there.

**1.** The low-bin event comes on a Wednesday at 15:00. What should the worker do? *Choose one.*

- **A.** Wait until Friday's brief, and use the newest bin level
- **B.** Send the farm a draft order now, and tell Zuhura on Thursday
- **C.** Prepare the order, and put it in Thursday's brief
- **D.** Prepare the order, and message Zuhura about it now

**2.** In another week, the record shows this:

```text
Mon 15:00  bin 19.6%   event 511 raised
Tue 09:00  bin 26.0%   old sacks from the store room tipped in
Tue 14:20  order 88, one lot, approved by Zuhura and sent
Tue 16:40  bin 19.9%   event 512 raised
```

What should the worker do with event 512? *Choose one.*

- **A.** Drop it as a repeat, since event 511 was handled
- **B.** Say in the next brief that order 88 comes too late
- **C.** Note it on order 88, which already meets this need
- **D.** Prepare a second lot, and put it in the next brief

**3.** Twice this year, the bin ran empty before a truck came. Zuhura wants one event that always comes early enough, and each lot must still fit. At which level should the twin raise it? *Choose one.*

- **A.** At 50 percent
- **B.** At 40 percent
- **C.** At 25 percent
- **D.** At 30 percent

#### Case 2: One hall, two tea firms

> In Rize, two tea packers share a hall. Yamac Tea owns the hall and its humidity sensor. Derekol Tea rents one half. Both are customers of the same software firm, and each has its own worker, its own books and its own sign-in. A copy of the hall's humidity goes into Derekol's books every hour.
>
> Selin manages Yamac, and approves its orders for foil. Cemal manages Derekol. The software firm wants to change the model behind both workers, and tries both. It runs a full test day on the present model, and then the same day on the new one, one after the other in the same test books.
>
> **Constraints**
>
> 1. Derekol's rent contract gives it the hourly humidity of the hall, and nothing else from Yamac.
> 2. Code works out each foil order: enough rolls to reach 40, less the rolls in store and the rolls already on order.
> 3. An order's approval names the order's own revision. A device request's approval names the revision of the site's twin.

**4.** At 14:20, Cemal asks Derekol's worker: "How humid is it in the hall?" What should the worker do? *Choose one.*

- **A.** Answer from the copy of 14:00, and give its time
- **B.** Read the sensor through Yamac's twin, and answer
- **C.** Ask Selin to approve this one reading for Cemal
- **D.** Say that the sensor is another firm's, and refuse

**5.** Selin approves a foil order. A minute later, the worker is ready to send it, and reads:

```text
                      when approved   now
foil order            revision 4      revision 4
twin of the hall      revision 31     revision 33
bank balance          84,200          84,200
```

What should the worker do? *Choose one.*

- **A.** Hold it until revision 33 is explained
- **B.** Send the order as Selin approved it
- **C.** Send it, and tell Selin about revision 33
- **D.** Ask Selin to approve the order again

**6.** The row "foil runs low: one order is ready" passes on the present model, and fails on the new one:

```text
                      present model   new model
foil in store         12 rolls        12 rolls
order prepared        28 rolls        none
```

What should the software firm do next? *Choose one.*

- **A.** Let code decide when foil is due, instead of the model
- **B.** Give the new model a clearer rule for foil
- **C.** Stay with the present model, as its day passed in full
- **D.** Reset the test books, and run the new day again

#### Single questions

**7.** A print shop in Leiria wants one event when its paper store has been too dry for three hours. The humidifier is a bought machine with closed firmware. It sends a reading every five minutes, and keeps its readings when the link drops, as it does for an hour on most nights. Where should the three hours be counted? *Choose one.*

- **A.** In the twin, by the time each reading was taken
- **B.** In the machine, which has every reading first
- **C.** In the twin, by the time each reading comes in
- **D.** In the worker, which wakes up for each reading

**8.** A soap maker in Nablus must order olive oil by 16:00 today. The low-oil event came at 13:20, but the model has not answered since 13:00. It is now 15:10. Code works out each order. The model only writes a friendly note above it, and the owner approves in the inbox. What should the worker do? *Choose one.*

- **A.** Connect another provider's model, and carry on
- **B.** Put the order in the inbox, with a plain fixed text
- **C.** Tell the owner that it can't prepare orders now
- **D.** Hold the event until the model answers again

**9.** A box maker in Osijek stores cardboard. Its twin raises an event after two hours in a row above 65 percent humidity. A reading of 65 or less ends the count, and the next reading above 65 begins a new one. The link was down from 14:10 to 15:05. At 15:10, the twin holds:

```text
taken    arrived   humidity
13:00    13:00     66%
14:00    14:00     67%
14:30    15:06     64%
14:50    15:06     66%
15:10    15:10     67%
```

When may the event come at the earliest? *Choose one.*

- **A.** At 15:10, now
- **B.** At 16:50
- **C.** At 16:30
- **D.** At 17:06

**10.** A syrup bottler in Valdivia has a hopper for caps. At 21:40, the twin raises "caps low". The shift lead is on site until 22:00, and a refill takes 15 minutes. The first shift starts at 06:00. A truck leaves at 06:10 with bottles that still need their caps. The owner reads the brief at 06:00. What should the worker do? *Choose one.*

- **A.** Message the owner at once
- **B.** Message the shift lead at once
- **C.** Message the first shift at 06:00
- **D.** Put a line in the 06:00 brief

**11.** A label maker in Sibenik has a worker that marks events. An event is "taken" at the start, and "done" once its order is in the inbox. The owner finds this:

```text
11:02:10  event 77, paper low: taken
11:02:14  worker restarts after a crash
11:09:00  event 77, paper low: arrives again
inbox     no order from event 77
```

What should the worker do at 11:09? *Choose one.*

- **A.** Finish event 77 by preparing the order
- **B.** Give it a new id, and handle it as a new one
- **C.** Ignore the event, as its id is known
- **D.** Leave it, and wait for the next low reading

**12.** A tea packer in Jaffna gave its worker a duty: "Watch all supplies of the label machine. Prepare an order when one runs low." Its examples name paper and ink only. The worker notices that glue for the label machine will last nine more days. Glue arrives two days after an order, and the owner approves every order. What should the worker do? *Choose one.*

- **A.** Add glue to the next paper order that gets approved
- **B.** Prepare a glue order, and show it in the next brief
- **C.** Message the owner now that the glue is running low
- **D.** Propose a new duty for glue, and wait for the owner's yes

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** The next truck takes orders until Friday at 14:00, so Thursday at seven is early enough (constraints 1 and 2). (A) would use a fresher level, but on Friday at seven Zuhura is already away (constraint 3), and the truck would be missed. (B) saves the farm time, but a draft sent to a supplier has left the company, and nobody has approved it. (D) is right when the decision can't wait for a brief. Here two days are left, and Zuhura asked for no such message. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [Key concepts](#key-concepts)

**2. B.** Order 88 was sent after Tuesday's 14:00, so it comes on Saturday (constraint 1). The bin holds 199 kg, and Wednesday to Friday can use 240. Zuhura has to know that the mill may stand still on Friday. (A) is right when the same event arrives twice. Event 512 has its own id, because the bin rose above 25 percent and fell again. (C) is right when the lot comes before the bin is empty. Order 88 missed Wednesday's truck by twenty minutes. (D) would come on the same truck as order 88. Two lots are 1,200 kg, and the bin holds 1,000. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [Key concepts](#key-concepts)

**3. B.** The worst time is a Friday morning. Nobody can approve before the farm's 14:00 (constraints 1 and 3), so the next truck comes on Wednesday. Friday to Tuesday are five days of grinding, or up to 400 kg. A lot of 600 kg still fits on top of 400. (A) lasts longer, but an order on Tuesday at noon meets more than 400 kg in the bin on Wednesday, and the lot doesn't fit. (C) lasts about three days. That covers a crossing on a Monday, but not one before a weekend. (D) lasts less than four days at 80 kg a day. It would be enough for a mill that uses 60 kg a day. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [The architecture](#the-architecture)

**4. A.** Derekol has a right to the hourly value, and it is already in Derekol's own books (constraint 1). The time tells Cemal how old it is. (B) gives a fresher value, but it reaches into another company's twin. The contract gives a copy, not that access. (C) is not needed for the hourly copy, and a yes in a chat wouldn't open one company's devices to another. (D) is right for everything else of Yamac's. This value was given to Derekol by contract. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart). Read:* [18.10 Where the tenant comes from](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/where-the-tenant-comes-from/)

**5. B.** The approval of an order is tied to the order's own revision (constraint 3), and that is still 4. What changed is about devices in the hall. (A) is a check for a device request. A purchase of foil doesn't depend on the state of the hall's devices. (C) adds a message about something that has no effect on foil, and Selin has nothing to decide. (D) is right when the order itself has a new revision. Selin would see the same order once more. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [The architecture](#the-architecture)

**6. D.** Both days ran in the same test books, so the second one began with 28 rolls on order. With 12 + 28 = 40, no order was due (constraint 2). The two models did not get the same day. (A) is the cure when a rule changes with the model. Here code already works out the order (constraint 2). (B) is a cure when the model decides about the order. Here code decides, and it was right to order nothing. (C) blames the new model for an order that the first run had left in the books. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly). Read:* [The rails](#the-rails)

**7. A.** The twin sees every reading in the end, and each one carries its own time. So an hour without a link doesn't change the count. (B) is the usual home for a rule that must run without a link. Here nobody can add a rule to the closed firmware. (C) works while the link is up. After a night's gap, twelve readings come in at the same minute, and an hour is lost from the count. (D) would wake the worker 288 times a day for one event that may never come. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [The brick: device duties](#the-brick-device-duties)

**8. B.** Nothing in the order needs the model, and the owner still decides. A fixed text says all that the owner has to know before 16:00. (A) is a change that needs the full test day first. An untested model shouldn't start in the middle of an order. (C) is the honest message when the worker really can't act. Here it can do everything but the friendly note. (D) is right for work that only the model can do, when there is time. Waiting may miss 16:00. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly). Read:* [Why this step matters](#why-this-step-matters)

**9. B.** The reading taken at 14:30 was 64 percent, so the count began again with the next high reading, at 14:50. Two hours later it is 16:50. (A) counts from 13:00, as if the reading of 14:30 did not exist. It came late, but it counts at the time it was taken. (C) counts from the low reading itself. At 14:30 the air was dry enough, so the two hours had not begun. (D) counts from 15:06, when the readings arrived. The cardboard was already in damp air at 14:50. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [The architecture](#the-architecture)

**10. B.** A refill at 06:00 would end at 06:15, after the truck has left. The shift lead is the only person who can still do it tonight. (A) tells a person who is not on site and can't fill the hopper. (C) reaches the right people, but their refill would end after 06:10. (D) is right for most small things at night. Here the caps would come five minutes too late. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [Key concepts](#key-concepts)

**11. A.** The event was started but never finished: it is not marked "done", and no order is in the inbox. The second arrival is the chance to finish it. (B) gets this order out, but a third arrival of event 77 would then bring a second order. (C) is right when event 77 is marked "done". Then an order exists, and a second one would be a mistake. (D) may wait for a long time. The paper is already under the line, and no new crossing comes until it has been refilled. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [38.3 Triggers that fire once](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/triggers-that-fire-once/)

**12. B.** Glue is a supply of the label machine, so it is inside the duty, even if no example names it. With nine days left, the brief is soon enough. (A) would send something that the owner has not seen. The approval is for the paper order as it was shown. (C) is right when the next brief comes too late. Here a week is left to order. (D) is right for work outside every duty. The owner has already given this one, in the words "all supplies". *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [38.2 Standing duties as data](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/standing-duties-as-data/)

</details>

## Submission checklist

- [ ] Crossing events with hysteresis, each handled once
- [ ] Three duties as data with a schema
- [ ] The 13:15 reorder (20 sacks, PKR 84,000, balance PKR 126,000) waiting for Nadia
- [ ] Stock at risk recorded for Imran at 15:00
- [ ] The whole reference day on two models
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-13-done` and pushed to your fork.

## References

- [The reference day](../docs/reference-day.md)
- [Book lesson 38.3: triggers that fire once](https://agentfactory.panaversity.org/)

---

[← Step 12](../step-12-a-person-approves-what-matters/README.md) · [Roadmap](../README.md#roadmap) · [Step 14 →](../step-14-a-small-line-robots-on-one-job/README.md)
