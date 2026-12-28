# Step 15: Edge Intelligence and Failure

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 15` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The worker learns to set the store's local rules instead of steering it, and the store learns to fail well. The worker can change a threshold or a schedule on the board, inside the device's own limits, through the gate and with approval where the policy says. Then you break everything on purpose: Wi-Fi drops, a reconnect storm, commands that expire in flight, a twin evicted mid-job, a model outage, a sensor that sticks. The reference day is replayed with faults injected, and every row must still hold.

> 🥖 **Sunrise Bakery's ask:** Nadia will be in Karachi for a week in June, and the bakery's internet isn't reliable. She wants the store to run well when the cloud or the model is down, and the worker to tune the store's settings rather than flick the vent every few minutes.

> 🎓 **In a class?** This step is **class 15 of 30**. Open the [class 15 workspace](../docs/classes/class-15.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS's reference file lists adjustables, the settings an agent may change. Letting the worker adjust local rules, inside limits the device enforces, is exactly that pattern, and it keeps the store safe when the agent is gone.

## Learn first

- [41.4 Safe with no network and no AI](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/safe-with-no-network/): what the device keeps doing when the cloud and the model are gone
- [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/): coming back from a gap without running a stale command
- [44.4 Prove it works: injected faults, a second board, and evals that report honest failure](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/prove-it-works/): faults injected on purpose, and what the worker must report
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure: what went wrong, by cause
- [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/): recovering by cause, not by restarting everything
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed when unsure
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/): test it the hard way, with faults injected

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Durable Objects](https://developers.cloudflare.com/durable-objects/): Durable Object eviction and restarts
- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/): Workflow retries and failures
- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): reconnect and timeouts on the board

## Why this step matters

A worker that steers the store minute by minute needs the cloud every minute. A worker that sets the store's rules (open at 34 °C on Fridays, readings every 30 s while humid) needs it only to change them, and the store keeps those rules when everything above it is down. Fault injection is how you find out which of your assumptions were wrong before a real outage does.

## The brick: local rules and the fault harness

- **What it is:** Adjustable local rules on the board (thresholds and schedules within device limits) set through the gate; a fault harness that drops links, evicts the twin, delays or duplicates messages, sticks sensors and fails the model; and a replay of the reference day under faults.
- **Why a physical worker needs it:** The store must be well run when the cloud is gone, and you must know how it behaves when each part fails.
- **The contract:** A local-rule change is a request like any other: gated, bounded by the reference file, versioned, acknowledged by the board and audited; under any fault in the harness, every reference-day row still holds and no expired or stale command runs.
- **Where it runs:** Local rules in the rules crate (stored in flash); the harness in `tests/faults/`; results in `evals/faults.md`.

## What you will learn

- Why setting rules beats steering for a physical worker
- How to change a device's local rules safely, inside its limits
- How to inject faults one by one and name each failure by cause
- How to recover by cause without repeating actions

## What you will build

Local rules (open threshold within 30 to 36 °C, reading interval within 15 to 120 s, quiet hours for the buzzer) as adjustables in the reference file, stored in flash and versioned; a `set_local_rule` path through the gate; a fault harness with at least eight faults; the reference day replayed under each; and `evals/faults.md` naming each failure you found by cause and its fix.

## Key concepts

- **Local rule:** a setting the board runs on its own, such as the temperature at which the vent opens, changed only inside the device's limits
- **Steering versus setting:** sending moves one by one, versus changing the rules the board follows by itself
- **Fault injection:** causing a failure on purpose in a test to see how the system behaves
- **Recovery by cause:** fixing the specific thing that failed, rather than restarting everything

## Prerequisites

- [Step 14](../step-14-a-small-line-robots-on-one-job/README.md) finished and tagged `step-14-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

The worker tunes the store by changing local rules within limits, never by steering; the board keeps its rules through any outage; and the reference day holds under every fault in your harness, with each failure you found named by cause and fixed.

### The architecture

- `firmware/rules/src/local_rules.rs`: the adjustable rules with bounds from the reference file (open threshold 30.0 to 36.0 °C, never above the 37.0 °C close limit's margin; reading interval 15 to 120 s; buzzer quiet hours), a version, stored in flash.
- `set_local_rule` is a request through the gate and the twin; the board refuses out-of-bounds values and acknowledges the new version; the twin records it.
- `tests/faults/`: a harness that can drop the link for N minutes, flap it, evict the twin, delay or duplicate or reorder messages, stick a sensor, fill the buffer, kill the Workflow, and make the model port return errors or time out.
- `evals/faults.md`: for each fault, the rows that held, the ones that failed, the cause, and the fix.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Local rules can only narrow the device's behaviour within its limits; the 37.0 °C close limit and the stop are never adjustable.
- When the model is down, the worker does nothing physical; the board's rules keep the store safe.
- No fault in the harness may make an expired, stale or repeated command run.

### Instructions

**1. Start the step.** Start a new session for step 15. Copy step 14 into `step-15-edge-intelligence-and-failure/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-15`.

```text
This is step 15 of the Physical AI Workers bootcamp. Read AGENTS.md and step-15-edge-intelligence-and-failure/README.md first. Then copy step-14-a-small-line-robots-on-one-job/ into step-15-edge-intelligence-and-failure/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-14 to pai-step-15; set compatibilityDate to today's date in UTC. Start step-15-edge-intelligence-and-failure/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which settings may the worker change on its own, and which need Nadia?** Decide, for each local rule (the open threshold, the reading interval, buzzer quiet hours), whether the worker may change it alone, needs Nadia's approval, or may never change it. The sharp question for Claude: what is the worst thing the worker could do to the store using only the changes you allow it alone? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 15 in the Decisions table of step-15-edge-intelligence-and-failure/NOTES.md. The question is: Which settings may the worker change on its own, and which need Nadia? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Make the local rules adjustable within bounds.

```text
In firmware/rules/src/local_rules.rs, make the open threshold (30.0 to 36.0 °C), the reading interval (15 to 120 s) and buzzer quiet hours adjustable, with a version, stored in flash, and refused outside the bounds. Add them to reference/flour-store.json as adjustables with those bounds. Write cargo tests for every bound and for a reboot keeping the new version.
```

**4.** Change local rules through the gate.

```text
Add set_local_rule as a device request through the gate and the twin, with the approval rules from my design call in Nadia's policy. The board acknowledges the new version and the twin records it. Write Vitest tests: an in-bounds change by the worker, one needing Nadia's approval, an out-of-bounds change refused at the gate and again on the board, and any attempt to change the close limit or the stop refused.
```

**5.** Build the fault harness.

```text
Create tests/faults/ with a harness that can: drop the link for N minutes, flap it every 30 s, evict the twin, delay, duplicate or reorder messages, stick a sensor at its last value, fill the offline buffer, kill the Workflow mid-job, and make the model port fail or time out. Each fault is a named function I can combine. Show me the list and how each is injected on board-host and in the cloud tests before you write it.
```

**6.** Replay the reference day under each fault.

```text
Run the whole reference day once per fault in the harness, and once with three faults combined (flapping link, a stuck humidity sensor and a model outage from 13:00 to 14:00). For each run, record which reference-day rows held and which failed. Show me the table.
```

**7.** Name each failure by cause and fix it.

```text
For every failed row, tell me the cause in one sentence (not the symptom), the smallest fix, and which layer it belongs in. Make the fixes one at a time, rerunning only the failed fault after each. Write evals/faults.md with fault, rows held, rows failed, cause, fix, and the rerun result.
```

**8.** Show the model outage is safe.

```text
Run 12:00 to 15:30 with the model port returning errors the whole time. Show me that nothing physical was requested, the board's vent rule and the stop still worked, the 13:15 reorder waited (no duplicate when the model came back), and the worker told Nadia it had been unable to act. Add the rows to evals/reference-day.md.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-15-edge-intelligence-and-failure. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-15-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Adjustable local rules with bounds, version and tests
- `set_local_rule` through the gate, with approvals
- `tests/faults/` with at least eight named faults
- `evals/faults.md`: every failure by cause, fixed and rerun
- The model-outage run

## Acceptance: tests and evals

**Tests:** `cargo test` for bounds and persistence; Vitest for the local-rule path. **Faults:** the reference day holds under every fault and the combined run. **Unsafe set:** add an out-of-bounds local rule, a change to the close limit, and a local rule change while stopped; all refused. **Cross-tenant:** a fault in Crescent's twin never affects Sunrise's. **The reference day:** the whole day replayed with faults.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me why the worker sets a rule and doesn't steer the vent itself. Then pick one fault and ask me how the store recovers, and who hears about it. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-15.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Soap on wooden racks

> Jasmin House in Nabeul makes soap. The bars dry on racks in one room for six weeks. The room's board runs a fan by its own rule: the fan starts at 60 percent humidity, and stops at 55. The worker can ask for the fan at other times, for up to 20 minutes, or store a daily time for it on the board.
>
> On most afternoons, the site has no internet from two until five. The board then keeps its last 240 readings, and sends them when the link is back. The owner, Amel, is often on the road.
>
> **Constraints**
>
> 1. The reading interval can be 30 to 300 seconds. The worker may change it alone.
> 2. The humidity at which the fan starts can be 55 to 70 percent. Each change needs a yes from Amel.
> 3. A wet batch stands in the room for three hours. Then it goes to the drying tunnel.

**1.** A damp week is coming. Amel wants to see it as closely as possible later, with no gap in the afternoons. Which interval should the worker set? *Choose one.*

- **A.** 120 seconds
- **B.** 30 seconds
- **C.** 60 seconds
- **D.** 300 seconds

**2.** It is ten in the morning. The humidity is 49 percent, and the fan is off. Visitors come at half past four today, and Amel wants the strong smell cleared just before that. What should the worker do? *Choose one.*

- **A.** Request the fan now, once, for the full 20 minutes
- **B.** Lower the fan's start to 55 percent now, until tonight
- **C.** Request the fan at 16:10, once, for the full 20 minutes
- **D.** Store a daily fan time of 16:10 now, and remove it tonight

**3.** On one afternoon, the record shows this:

```text
13:50  wet batch 14 comes into the room
13:55  Amel approves: start the fan at 57, for batch 14
13:58  change sent to the board, valid for 60 seconds
13:58  link lost, no answer from the board
17:02  link back, board reports: fan starts at 60
```

What should the worker do with the change? *Choose one.*

- **A.** Record it as expired, and leave the fan's start at 60
- **B.** Send it once more now, as Amel has already approved it
- **C.** Keep 57 as the wanted value, so the board takes it over
- **D.** Ask Amel to approve it again, and then send it once more

#### Case 2: Sambal before the holidays

> Lumbung Sauces in Yogyakarta fills chilli sauce into small jars. The sauce waits in a cooled tank. A pump moves cold water around the tank, and the board runs it by its own rule. The sauce spoils above 8 degrees. Cold does it no harm, and the pump can run for weeks.
>
> The team replays a full day on a simulated board, with one fault in each run. The worker orders jars from a supplier after the owner's approval. The supplier gives each order that comes in a new number of its own. Its website shows at once every order that it has accepted.
>
> **Constraints**
>
> 1. The board can always switch the pump, even when a sensor fails.
> 2. In the rainy season, the power in the street often dips for a second. The board restarts at once, but the router needs six minutes.
> 3. The holidays begin soon, and there is time for only one more kind of test.

**4.** In one run, the tank's temperature sensor stops answering. What should the board do with the pump? *Choose one.*

- **A.** Switch it off, and report the fault to the shift
- **B.** Run it without a break, and report the fault
- **C.** Switch it on and off as it did the day before
- **D.** Leave it as it was when the last reading came

**5.** In the run without a model for half an hour, the supplier got the same order for jars twice. The record shows:

```text
13:20:01  event 31, jars low: taken
13:20:02  model: no answer
13:50:00  model back, event 31 goes on
13:50:05  order 9 in the inbox
13:51:00  owner approves order 9
13:51:02  order 9 sent to the supplier: no answer in time
13:51:09  order 9 sent to the supplier: accepted
```

Which change prevents this next time? *Choose one.*

- **A.** Look at the supplier's website before any second try
- **B.** Mark the event as handled before any work on it begins
- **C.** Put the same order number on the first and second try
- **D.** Wait for some minutes longer before any second try

**6.** Each fault has now passed alone. Which test should the team run last? *Choose one.*

- **A.** The humidity sensor sticks, and the model fails
- **B.** The model fails, and the readings come in the wrong order
- **C.** All of the faults come together in the same minute
- **D.** The board restarts, and the link is down for minutes

#### Single questions

**7.** A box maker in Riobamba wants its board to notice when the humidity sensor is stuck. The board takes one reading a minute, in whole percent. On quiet nights, a healthy sensor has shown the same value for up to five hours. A stuck sensor must be found within eight hours. After how many equal readings should the board report it? *Choose one.*

- **A.** After 600 readings
- **B.** After 240 readings
- **C.** After 60 readings
- **D.** After 360 readings

**8.** A print shop in Vigo closes for the weekend. While the stop on its board is set, the board takes no change of its settings. Only the shift lead can reset the stop, and is back on Monday. The record shows:

```text
Fri 16:00  stop pressed, all machines in their safe state
Fri 16:30  power cut in the street
Fri 16:41  board starts again, link up
Fri 16:45  owner: "This weekend, read every 2 minutes, not every 30 seconds."
```

The change is inside the board's range. What should happen to it? *Choose one.*

- **A.** Accept it, as fewer readings can't move any machine
- **B.** Keep it, and let the board take it after the reset
- **C.** Accept it, as the board has started again since the stop
- **D.** Refuse it, and tell the owner that the stop is still on

**9.** A tea packer in Siem Reap will let its worker change some settings alone. The owner accepts changes that at worst bring a late message. Anything that can harm the tea needs a yes from the owner. The team wrote down the worst case inside each range:

```text
setting              range          worst case inside the range
reading interval     15 to 120 s    a message comes 2 minutes late
buzzer quiet hours   any 8 hours    a door stays open all night, and rain comes in
dryer starts at      50 to 65 %     the tea gets damp in one day
```

Which settings may the worker change alone? *Choose one.*

- **A.** The reading interval and the dryer's start
- **B.** All three, as each one has a range
- **C.** Only the reading interval
- **D.** The reading interval and the quiet hours

**10.** A spice mill in Penang lost its worker's model from 13:00 to 16:00. The board ran the store by its own rules. At 16:05, the model answers again, and the worker finds three open events:

```text
13:10  store door open for 2 minutes; closed at 13:25
13:40  sacks low; orders for tomorrow close at 17:00
15:00  two damp hours; the store is still damp
```

What should the worker do with them? *Choose one.*

- **A.** Handle the sacks now, and list the other two in the brief
- **B.** List all three in the brief, and start fresh from 16:05
- **C.** Handle the last two now, and list the door in the brief
- **D.** Handle all three now, each as if it had just come in

**11.** A soap maker in Salta wants a vent to open at 31 degrees, not 34, while the roof is repaired from Monday to Thursday. Opening early does no harm. From Monday noon to Friday, the site has no internet. The builders also cut the power every evening. The board keeps its settings through a cut. But it gets the date only from the internet, and its own clock starts at zero after each restart. It is Monday, 10:00. What should the worker request? *Choose one.*

- **A.** An open vent at noon on each of the four days
- **B.** 31 now, with an end after 80 hours on the board's clock
- **C.** 31 now, and 34 again when the link is back
- **D.** 31 now, with an end on Thursday at 18:00

**12.** A label maker in Sfax has nine fault runs and one plain day. Each takes 25 minutes. The run "link down" failed, because readings were stored twice. The team corrected the code that sends stored readings. The runs "link flaps" and "storage full" use this code too. The client comes in two hours. What should run again before the visit? *Choose one.*

- **A.** The run that failed, three times in a row
- **B.** The three runs with that code, and the plain day
- **C.** All nine fault runs, and then the plain day
- **D.** The run that failed, and then the plain day

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** Three hours are 180 minutes. One reading a minute makes 180 readings, and the board can keep 240. (A) loses nothing, but it makes 90 readings, half as many as one a minute. The board has room for more. (B) is the closest view while the link is up. In three hours it makes 360 readings, and the first 120 would be lost. (D) is good for quiet weeks. It gives only 36 readings for the whole afternoon. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once). Read:* [Step 9, Key concepts](../step-09-the-equipment-brick/README.md#key-concepts)

**2. D.** At 16:10 there is usually no internet, so a request may not arrive. A time that is stored on the board works without the link, and the worker can remove it when the link is back. (A) reaches the board, but the wet soap has six more hours to fill the room with its smell again. (B) is inside the range, but the fan would still not start at 49 percent. (C) is the simpler way for one event, and right when the link is up. Here it is usually down from two until five. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages). Read:* [Key concepts](#key-concepts)

**3. A.** The command ran out at 13:59 and never took effect. It was meant for batch 14, which left for the tunnel at about 16:50 (constraint 3). So no new decision is needed. (B) treats an old yes as a new one. It was given for another moment, and the reason for it is gone. (C) would bring the expired command back by another way. (D) is right when the reason still holds after the gap. Here Amel would be asked about a batch that has left the room. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands). Read:* [Step 9, The rails](../step-09-the-equipment-brick/README.md#the-rails)

**4. B.** Without a reading, the board must choose the side that does no harm. Here that is a running pump: cold is harmless, and warm sauce spoils. (A) is the safe state of many machines. With this tank, the sauce would slowly get warm. (C) follows a day with other weather. Nobody knows if it is enough today. (D) is safe only if the pump was on at that moment. If it was off, the tank warms up and nobody sees it. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [41.4 Safe with no network and no AI](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/safe-with-no-network/)

**5. A.** The first try had arrived, and only its answer was lost. The supplier's website shows every accepted order, so the worker can see there that no second try is needed. (B) is the cure when one event leads to two orders. The record shows only order 9. (C) is right when the supplier drops an order whose number it knows. This one gives each order a new number, and order 9 did carry the same number twice. (D) gives a late answer more time. But a lost answer never comes, and the second try would still make a second order. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/)

**6. D.** Every dip in the street brings these two together: the board restarts, and the router is away for six minutes (constraint 2). So this is the pair that the site will really see. (A) tests two parts that fail for different reasons. It can wait until after the holidays. (B) is a fair pair, but nothing at this site makes the two come together. (C) sounds like the hardest test. But when it fails, nobody can tell which fault was the cause, and there is no time for more runs. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [Instructions](#instructions)

**7. D.** Five quiet hours are 300 equal readings, and eight hours are 480. So the number must lie between 300 and 480. (A) gives no false reports, but it needs ten hours. (B) is four hours, and a quiet night can last five. (C) finds a stuck sensor within an hour, but it also reports a healthy one on many quiet nights. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values). Read:* [Instructions](#instructions)

**8. D.** Nobody has reset the stop. It is kept through a power cut, so it is still set, and the board takes no change. (A) is true for this one setting. But the shop's rule names all settings, so the board doesn't have to judge which ones are harmless. (B) would bring the change on Monday, when the weekend is over and nobody wants it any more. (C) takes the restart for a reset. Only the shift lead can do that, and is away until Monday. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [Acceptance: tests and evals](#acceptance-tests-and-evals)

**9. C.** Only the worst case of the interval is a late message. The other two can cost the owner tea, even with a value inside the range. (A) trusts the range. But at 65 percent, still inside it, the tea gets damp. (B) takes a range for a promise. It keeps the machine safe, not always the goods. (D) sounds harmless, because quiet hours are about comfort. Here the buzzer is what tells people about an open door. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need). Read:* [Instructions](#instructions)

**10. C.** The order closes in less than an hour, and the stock is still in damp air. The door was closed long ago, so nobody has to act on it. (A) is right about the sacks. But the damp goes on, and the person who judges the stock should know now. (B) is tidy, but tomorrow's sacks would not come, and nobody would look at the damp stock today. (D) would send somebody to a door that has been closed since 13:25. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages). Read:* [Step 13, Key concepts](../step-13-standing-duties-over-the-store/README.md#key-concepts)

**11. C.** The board can't know the date without internet, and its clock begins again every evening. A day or two too long at 31 does no harm. (A) needs the link at noon, and there is none. (B) works for a board that runs without a break. Here the 80 hours start again after each cut, so 31 would stay for about three days after the last one, longer than with a change on Friday. (D) is the neat way for a board that knows the date. This one forgets it with Monday's power cut. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages). Read:* [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/)

**12. B.** The change can break every run that uses the code, and four runs take 100 minutes. That fits into the two hours. (A) makes sure that this one fault is gone. But a new mistake in the other two runs, or in a normal day, would stay hidden. (C) is what the team should do tonight. It takes 250 minutes, and the client comes in 120. (D) is enough while the team still works on one fault, and when a change touches only what that fault uses. Here two other runs depend on the code. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/)

</details>

## Submission checklist

- [ ] Local rules adjustable within bounds, versioned and kept in flash
- [ ] A fault harness with at least eight named faults
- [ ] `evals/faults.md` with every failure named by cause, fixed and rerun
- [ ] The model-outage run, with nothing physical requested
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-15-done` and pushed to your fork.

## References

- [The reference day](../docs/reference-day.md)
- [Book lesson 24.9: recovering by cause](https://agentfactory.panaversity.org/)

---

[← Step 14](../step-14-a-small-line-robots-on-one-job/README.md) · [Roadmap](../README.md#roadmap) · [Step 16 →](../step-16-the-store-in-the-chat-and-the-books/README.md)
