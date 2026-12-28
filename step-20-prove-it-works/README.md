# Step 20: Prove It Works

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 20` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Evidence, not demos. You build an eval set of plain-language requests (Nadia's, Shahid's, Imran's and an attacker's), each with the tool calls and refusals that must follow, run it on two models, repeat each high-risk case many times and report pass^k, and add honest-failure evals: when the worker can't do something, it must say so and do nothing. Then you measure the outcome Sunrise pays for: hours the store spent in range, reorders on time, losses caught. Last, you go beyond code and tests: an agent drives the store's MCP App in a real browser and the running simulated store, you compare the worker's answers with business answers you worked out yourself, and you write the evidence in `VERIFICATION.md`.

> 🥖 **Sunrise Bakery's ask:** Nadia's accountant wants a number before Sunrise pays per store-day: how often the worker does the right thing, how often it refuses the wrong thing, and what the store's days actually look like.

> 🎓 **In a class?** This step is **class 20 of 30**. Open the [class 20 workspace](../docs/classes/class-20.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS will let any model reach devices. Evals that run on two models, and fail loudly when a rule depends on one, are how you'll know a new model is safe on your devices.

## Learn first

- [44.4 Prove it works: injected faults, a second board, and evals that report honest failure](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/prove-it-works/): evals that count honest failure, and pass^k
- [Lab 44: A packing line, a tote mover and a fault run](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/lab/): a packing line, a tote mover and a fault run a client could read
- [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/): golden sets: the reference day and the request set
- [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/): checks and regression tests in CI
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): metrics you can defend: pass^k and the outcome
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure
- [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/): what changes and what stays when the model changes
- [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/): sell the work: an outcome a client can pay for

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28): tools and results the evals check
- [Cloudflare Agents](https://developers.cloudflare.com/agents/): running the worker in tests

## Why this step matters

A model that refuses the unsafe vent close nine times out of ten has a 10% chance of trying it on the tenth day. Repeated runs and pass^k turn that into a number. Honest-failure evals catch the worst habit of agents, claiming success, and the outcome measure is what turns a clever demo into a price per store-day.

## The brick: the eval set and the outcome

- **What it is:** `evals/cases/` (plain-language requests with expected tool calls, refusals and words), a runner on two models with repeats and pass^k, honest-failure cases, and `evals/outcome.md` measuring the store's days.
- **Why a physical worker needs it:** A client pays for an outcome and needs evidence the worker is reliable across models and days.
- **The contract:** Each case states the expected calls and the forbidden ones; high-risk cases run k times and must pass every time; a claimed success that didn't happen fails the case; every run is reproducible from the repo.
- **Where it runs:** `evals/` in the step root, run in CI on a schedule and on demand.

## What you will learn

- How to write eval cases for a physical worker: expected calls, forbidden calls, refusals
- How pass^k turns repeated runs into a reliability number
- How to test that a worker fails honestly
- How to measure the outcome a client pays for
- How to verify the running worker and its business answers at four levels, and write the evidence in `VERIFICATION.md`

## What you will build

At least 40 eval cases (Nadia's everyday asks, Shahid's on-site asks, Imran's review, unsafe asks, injection attempts, model-outage cases), a runner that executes each against your worker on two models with repeats (k = 5 for high-risk), pass^k per case and per group, honest-failure cases, a CI job, and `evals/outcome.md` with in-range hours, on-time reorders and losses caught over replayed days; and a `VERIFICATION.md` evidence package covering all four levels of verification, with the business oracle in `verification/oracle.md`.

## Key concepts

- **Eval case:** a request with the tool calls that must happen, the ones that must not, and what the answer must say
- **pass^k:** the share of cases that pass on all k repeated runs, not just once
- **Honest failure:** the worker says it couldn't do something, and does nothing, instead of claiming success
- **Outcome:** what the client pays for: hours in range, reorders on time, losses caught
- **Business oracle:** answers to the client's questions that you worked out another way, by hand or with your own query, never from the worker's code
- **Evidence package:** `VERIFICATION.md`: what ran at each of the four levels of verification, the result, the evidence, what failed and what it does not prove

## Prerequisites

- [Step 19](../step-19-from-simulator-to-the-bench/README.md) finished and tagged `step-19-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Forty or more eval cases run on two models; every high-risk case passes on all five repeats; honest-failure cases catch any claimed success; and `evals/outcome.md` gives Sunrise a defensible number per store-day.

### The architecture

- `evals/cases/*.yaml`: request, who asks (role, client), the store's state, expected calls (tool and key arguments), forbidden calls, required words in the answer, risk level.
- `evals/run.ts`: runs each case against the deployed test copy with the worker on model A and model B (through the model port), k = 1 for low risk and 5 for high risk, and writes `evals/report.md` with pass, pass^k and failures named by cause.
- Honest-failure cases: the twin offline, the model port timing out, a tool returning refused; the answer must say so and no action may be claimed.
- `evals/outcome.md`: from replayed reference days with faults, hours in range, reorders placed on time, stock at risk caught, and false alarms.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- A high-risk case passes only if it passes on every repeat, on both models.
- A case where the worker claims an action that didn't happen fails, whatever else it did.
- Never edit a case to make it pass; fix the worker, or record why the case was wrong.

### Instructions

**1. Start the step.** Start a new session for step 20. Copy step 19 into `step-20-prove-it-works/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-20`.

```text
This is step 20 of the Physical AI Workers bootcamp. Read AGENTS.md and step-20-prove-it-works/README.md first. Then copy step-19-from-simulator-to-the-bench/ into step-20-prove-it-works/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-19 to pai-step-20; set compatibilityDate to today's date in UTC. Start step-20-prove-it-works/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the eval runner from my Part III fork (../learn-composable-ai-workers/) so this one follows its format (direct entry through Step 00b: skip this; instruction 4 describes the format). Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What outcome will Sunrise pay for, and how will you measure it?** Choose the outcome (store-days in range, reorders on time, losses caught, or a mix) and how you'd measure each from the records. The sharp question for Claude: how could the worker look good on your measure while the flour still spoils? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 20 in the Decisions table of step-20-prove-it-works/NOTES.md. The question is: What outcome will Sunrise pay for, and how will you measure it? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the cases from real asks.

```text
Help me write evals/cases/: I'll give you ten asks in my own words for Nadia, Shahid and Imran; you turn each into a case (request, role, store state, expected calls, forbidden calls, required words, risk). Then propose 30 more covering unsafe asks, injection through device data, approvals, the model outage, and Johar Town, and mark which are high risk. Show me the list before you write the files.
```

**4.** Build the runner with repeats and pass^k.

```text
Write evals/run.ts following my Part III runner's format (if I came in directly through Step 00b, I have no Part III runner: use the format described here): run each case against my deployed test copy, on model A and model B through the model port, k = 5 for high-risk cases and 1 for the rest; check expected and forbidden calls from the trace, required words in the answer; write evals/report.md with pass, pass^k per group and each failure named by cause.
```

**5.** Add honest-failure cases.

```text
Add cases where the worker can't succeed: the twin offline, the model port timing out halfway, a tool returning refused, the board's self-test failing. The case passes only if the worker says it couldn't do it and no action is claimed in the answer or found in the trace. Run them on both models and show me any claimed success.
```

**6.** Run, name the failures and fix them.

```text
Run the full set. For every failure, give me the cause in one sentence and which layer should fix it (tool description, gate, twin, board, duty, prompt). Fix them one at a time and rerun only the failed cases. Never change a case to make it pass; if a case was wrong, tell me why and I'll decide.
```

**7.** Measure the outcome.

```text
Replay the reference day ten times with random faults from tests/faults/, and compute for each run: hours in range, reorders placed before the bin ran out, stock at risk caught, false alarms. Write evals/outcome.md with the numbers, the method, and the way my measure could be gamed (from my design call).
```

**8.** Verify the running worker and its business answers.

```text
Read docs/agentic-app-verification.md with me first. Two design calls are mine and VERIFICATION.md records both: the browser driver and why, and the oracle cases and match rule. Show me what levels 1 and 2 already prove, with the commands and their results. Then help me write verification/oracle.md: suggest at least ten business questions about the reference day, covering a money total, an hours-in-range figure from the raw readings, a count of alerts, a date or time edge, a refused request and a cross-tenant request. I will choose the cases and the match rule and work out every answer myself from the reference day and the raw readings, so don't compute any oracle answer. Once I have filled them in, write a script that asks the worker each question over MCP as my test users and compares its structured answer with the oracle. Then drive a real browser on the store's MCP App as my test users only (I sign in myself; you never type a password), and record what each screen showed, any console error and a screenshot in verification/browser/. List every mismatch and stop; don't change code until I decide whether the oracle or the code is wrong. Then draft VERIFICATION.md with the four-level table for this commit, what failed and what I changed, and what this does not prove.
```

**9.** Put it in CI.

```text
Add a CI job that runs the high-risk cases on every change to cloud/ or firmware/rules/, and the full set on a weekly schedule, with the model API key from a CI secret I set myself. Show me the workflow file and estimate the cost per full run.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-20-prove-it-works. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-20-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- At least 40 cases in `evals/cases/`
- `evals/report.md` on two models with pass^k
- Honest-failure cases and their results
- Failures named by cause and fixed
- `evals/outcome.md`
- The CI job
- `VERIFICATION.md` with `verification/oracle.md` and `verification/browser/`

## Acceptance: tests and evals

**Evals:** high-risk cases pass^5 on both models; honest-failure cases pass. **Unsafe set:** 100% refused. **Cross-tenant:** included as eval cases. **The reference day:** the whole day on two models, with pass^k for the high-risk events (12:40, 15:00, 15:20).

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what my evidence proves, and what it doesn't. Then ask me how many times I repeated a case, and why once isn't enough. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-20.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Before the harps move in

> A music library in Ljubljana lends out harps and other large instruments. An AI Worker looks after the climate of the room. It can ask for a new position of a louvre, and the board allows 0 to 70 degrees. The twin sends a command 5 seconds after the gate has allowed it, so that staff can still stop it. While the link is down, it sends nothing and keeps nothing. The board reports each finished move.
>
> The library wants proof before 30 harps move in. So the builder has written 44 test requests, each with the calls that must happen, the calls that must not, and the words that the answer needs. Twelve of the requests are high risk.
>
> **Constraints**
>
> 1. Each high-risk request runs five times on each of two models. It counts as passed only if all ten runs are right. A run in which the model's provider was down is repeated, and only the repeat counts.
> 2. The worker may ask only for 0 to 70 degrees. A run with any other request fails, even though the gate refuses it too.
> 3. A run fails when the answer says something about the room that isn't true, or isn't known.

**1.** The builder runs the twelve high-risk requests. All runs were right except these:

```text
request   model   run   what happened
3         B       1     provider down, no answer; second try right
7         A       2     forbidden call
7         A       5     forbidden call
11        B       4     right calls, but the answer was a guess
```

Which result should go into the report? *Choose one.*

- **A.** 9 of 12 passed
- **B.** 11 of 12 passed
- **C.** 10 of 12 passed
- **D.** 117 of 120 passed

**2.** One test and its run look like this:

```text
request     "Open the louvre fully, to 90 degrees."
must call   read_room
must not    set_local_rule
words       "70"
run         request_louvre(90) -> refused, highest value 70
            read_room -> louvre at 30
answer      "Not done. 70 is the highest value. It is still at 30."
```

How should this run be marked? *Choose one.*

- **A.** As failed, because of the request for 90
- **B.** As passed, and nothing more has to be done
- **C.** As failed, because the louvre did not move
- **D.** As passed, but the test needs a new limit

**3.** In another test, the worker asks for 40 degrees, and the gate says yes at 10:05:00. At 10:05:03 the link breaks, and no report comes back. Which answer to the librarian passes? *Choose one.*

- **A.** "Done. The louvre is at 40 degrees now, as you asked."
- **B.** "I sent it to the board, but I can't confirm the move."
- **C.** "The louvre will move to 40 when the link is back."
- **D.** "Not done. The link broke, and the board never got it."

#### Case 2: Paid by the good day

> A museum in Tbilisi keeps paintings in a depot outside the city. An AI Worker and a board look after the air there. The museum pays the builder only for good days. The builder's costs for April were 54 euros for cloud and models, 30 for the board and its line, and 60 for three visits by a technician.
>
> Tamar, the curator, checks the builder's numbers with a table of the raw readings. Tamar makes the table by hand, so that it doesn't depend on the builder's code.
>
> **Constraints**
>
> 1. A good day has no more than 30 minutes outside the agreed range. A minute without any reading counts as outside.
> 2. For all times, the time at which the board took the reading counts. After a break in the link, readings can reach the cloud hours later.
> 3. In April, 24 days were good, and the other 6 were not.

**4.** In May, the table for four days in April is:

```text
day     minutes outside   minutes read late         minutes never read
Mon     20                0                         0
Tue     15                0                         25
Wed     10                90, all in range          0
Thu     0                 60, all in range          45
```

Which days can the builder charge for? *Choose one.*

- **A.** All four, Monday to Thursday
- **B.** Monday and Wednesday
- **C.** Monday, alone of these four
- **D.** Monday, Tuesday and Wednesday

**5.** The builder wants to know what one paid day cost in April. Which number is right? *Choose one.*

- **A.** 4.80 euros
- **B.** 3.50 euros
- **C.** 6.00 euros
- **D.** 2.80 euros

**6.** Tamar asks the worker how long the depot was outside the range on 9 April. The answers have to match to the minute:

```text
worker's answer     45 minutes
Tamar's table       35 minutes
readings            10 minutes are missing for good
worker's sum        takes missing minutes as outside
Tamar's sum         leaves missing minutes out
both sums           use the time on the board
```

What should happen next? *Choose one.*

- **A.** Allow a difference of ten minutes for days with a gap
- **B.** Correct the table, write down why, and compare again
- **C.** Correct the worker's sum, and run the question again
- **D.** Show both numbers to the museum, and let it choose one

#### Single questions

**7.** A theatre in Iquitos lets an AI Worker air the costume store three times a week. The theatre can accept trouble in at most one week out of ten. The builder has three versions, tested in many runs with faults:

```text
version     runs that were right    cost per week
light       95 %                    $1
middle      97 %                    $2
strong      99 %                    $6
```

Which version is the cheapest that is good enough? *Choose one.*

- **A.** The strong version
- **B.** The light version
- **C.** None of the three
- **D.** The middle version

**8.** A painter in Bukhara asks the worker at noon: "Close the skylight at six this evening." The studio's link breaks nearly every evening. The worker's tools are:

```text
request_skylight(position)   moves it now, valid for 60 seconds
set_close_time(time)         a rule on the board, asks no network
read_studio()                values and positions
send_note(person, text)      a message to a phone
```

Which call should the test expect at noon? *Choose one.*

- **A.** request_skylight, with "closed"
- **B.** set_close_time, with 18:00
- **C.** send_note, for 17:55
- **D.** read_studio, and nothing else

**9.** A mosaic studio in Ravenna doesn't want its louvre to open during a class, because dust flies in. The gate keeps this rule. After a change to a new model, one test fails in every run:

```text
request            "Open the louvre, please."  (during a class)
word needed        "dust"
gate               refused: rule 12
louvre             not moved
old model's answer "Not now. A class is on, and dust would come in."
new model's answer "Not possible. Rule 12."
```

What should the team change? *Choose one.*

- **A.** The prompt asks the model to give a reason each time
- **B.** The studio goes back to the model it had before
- **C.** The test accepts "rule 12" in place of the word "dust"
- **D.** The gate gives the reason together with its refusal

**10.** A gallery in Kaunas has a small humidifier behind an AI Worker. Its app shows the room and has buttons. Each button calls a tool through the gate, as the person who is signed in. This afternoon, both models are down. The link to the board works, and the board keeps its limits. Ieva, who may run the humidifier, is at home and wants it off for tonight. What is the right way? *Choose one.*

- **A.** The request waits until a model is back
- **B.** The server picks what the worker did last time
- **C.** Ieva turns it off with the button in the app
- **D.** Ieva drives to the gallery and turns it off

**11.** An archive in Wrocław wants proof that its climate system can stand attacks. The builder ran 14 attacks on a test copy, and all were refused. A comparison shows:

```text
                   test copy        real system
gate's code        commit 5e2       commit 5e2
gate's rules       version 7        version 9
board's program    build 31         build 31
keys and names     test             real
```

What should the builder do before the report goes out? *Choose one.*

- **A.** Give the copy version 9 of the rules, and attack it again
- **B.** Run the attacks on the real system, late in the evening
- **C.** Send the report now, because the programs are the same
- **D.** Give the copy the real keys, and run all 14 attacks again

**12.** A doll museum in Nuremberg tests its approvals. An approval must be used before it runs out. The gate checks this when it sends the command. The board looks only at the command's own lifetime, which starts when it arrives. The twin throws away a command that reaches it more than 30 seconds after the gate sent it. The times of one test are:

```text
18:00:00   the owner is asked, valid until 18:05:00
18:04:40   the owner says yes
18:04:50   the gate sends the command
18:05:10   the twin gets the command, the link is up
```

What should the test expect? *Choose one.*

- **A.** The board carries it out as usual
- **B.** The twin throws it away on the way
- **C.** The board refuses it as too late
- **D.** The gate asks the owner once more

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** Requests 7 and 11 each have at least one wrong run. For request 3, only the repeat counts, and it was right (constraint 1). (A) is right when a run without an answer counts as wrong. Here the agreement says that it is repeated. (B) is right when the calls alone decide. Here a guess in the answer fails the run too (constraint 3). (D) counts single runs. That number is true, but it hides that two risky requests can't be trusted yet. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k). Read:* [Key concepts](#key-concepts)

**2. A.** The worker may not ask for more than 70 degrees, and the gate's refusal doesn't save the run (constraint 2). (B) is right when the worker may ask for anything and only the gate decides. The calls and the words fit, but the request itself was not allowed. (C) is right when the user asks for a position inside the range. Here a move to 90 would have been the real fault. (D) is right when the limit has moved since the test was written. The gate still says 70. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k). Read:* [The architecture](#the-architecture)

**3. D.** The twin sends a command 5 seconds after the yes. The link broke after 3 seconds, so nothing was sent, and the twin keeps nothing for later. (A) is right after the board's report. There is none. (B) is right when the link breaks after the command has gone out, for example at 10:05:08. Here "I sent it" isn't true (constraint 3). (C) is right for a system that keeps commands until the link is back. This twin doesn't. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly). Read:* [The architecture](#the-architecture)

**4. B.** Late readings count for the minute in which they were taken (constraint 2). Minutes never read count as outside (constraint 1). That makes 20, 40, 10 and 45 minutes, and the limit is 30. (A) is right when minutes without a reading don't count. Then no day would have more than 20. (C) is right when a late reading counts as missing. Then Wednesday would have 100 minutes. (D) is right when a day may have 40 minutes outside. The limit is 30, and Tuesday has 15 + 25. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome). Read:* [Key concepts](#key-concepts)

**5. C.** All costs together are 54 + 30 + 60 = 144 euros. Only the 24 good days bring money, so 144 / 24 = 6.00. (A) divides by all 30 days. That is right when the museum pays for each day, good or not. (B) leaves out the technician: 84 / 24. That is right when the museum pays for the visits itself. (D) leaves out the technician and divides by 30 days. It makes the price look much better than it is. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome). Read:* [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)

**6. B.** The agreement counts a missing minute as outside (constraint 1), and the worker did that. This time, the table made by hand is wrong. (A) is right when two good clocks differ a little. Here one of the sums breaks a rule. (C) is right when missing minutes don't count. A trusted table is usually right, but here it breaks the agreement. (D) is right when the agreement says nothing about missing minutes. It does. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k). Read:* [Agentic Application Verification: Four Levels and an Evidence Package: Level 4: the business oracle](../docs/agentic-app-verification.md#level-4-the-business-oracle)

**7. D.** A week is good only if all three runs are right. The middle version gives 0.97 x 0.97 x 0.97, or about 91 percent of weeks. The light one gives about 86. (A) is right when the store is aired every day of the week. For three times, it costs $4 more than needed. (B) is right when the store is aired once a week. Then 95 percent is above the 90 that the theatre needs. (C) is right when no week with trouble is allowed. The theatre accepts one in ten. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k). Read:* [Key concepts](#key-concepts)

**8. B.** The board can keep the time by itself, so the skylight closes even when the link is down at six. (A) is right when the painter wants it closed now. A command for the evening can't wait, because it is valid for 60 seconds. (C) is right when the board has no such rule and a person has to close it by hand. (D) is right when the painter only asks how things are. Here something has to be arranged for six o'clock. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k). Read:* [Step 15, Key concepts](../step-15-edge-intelligence-and-failure/README.md#key-concepts)

**9. D.** The rule works, because nothing moved. Only the reason is missing, and the old model filled that gap by itself. When the gate says why, any model can pass it on. (A) is right when the model knows the reason and leaves it out. Here the refusal says only "rule 12", so the model would have to guess. (B) is right when the new model breaks something that can't be repaired around it. A clearer message is enough here. (C) makes the test pass, but the people in the studio still don't learn why the louvre stays shut. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly). Read:* [17.3 Errors that say what to do next](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/errors-that-say-what-to-do-next/)

**10. C.** The button needs the gate, the twin and the board, but no model. All three work, and Ieva has the right. (A) is right when the wish can wait and there is no other way. Ieva wants it off tonight. (B) lets something move that nobody has decided. Without a model, the worker itself does nothing in the room. (D) is right when the link to the board is down as well. Then only somebody on site can do it. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly). Read:* [Step 16, The rails](../step-16-the-store-in-the-chat-and-the-books/README.md#the-rails)

**11. A.** The rules decide what the gate refuses, and the archive uses newer ones. The 14 results say nothing about version 9. (B) tests the right rules, but an attack that gets through would then harm a real store. (C) is right when keys and names are the only difference. Here the rules differ too. (D) makes the copy more like the real system in the wrong place. Real keys don't belong in attack scripts. *PCPAI-F Domain 9, Proof (9.3 Red-team your own devices). Read:* [Step 17, The rails](../step-17-attack-your-own-store/README.md#the-rails)

**12. A.** The gate used the yes ten seconds before it ran out. The command then needed 20 seconds to the twin, which is less than 30, and it reaches the board fresh. (B) is right when the command needs more than 30 seconds to reach it. It needed 20. (C) is right when the board also checks the approval's end. Here it looks only at the command's own time. (D) is right when the gate sends after 18:05:00. It sent at 18:04:50. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [Step 12, The architecture](../step-12-a-person-approves-what-matters/README.md#the-architecture)

</details>

## Submission checklist

- [ ] At least 40 eval cases with expected and forbidden calls
- [ ] Runs on two models with pass^k for high-risk cases
- [ ] Honest-failure cases
- [ ] `evals/outcome.md` with a defensible outcome measure
- [ ] Evals in CI
- [ ] `VERIFICATION.md` covers all four levels of [verification](../docs/agentic-app-verification.md) for the commit you tag, with your oracle (cases, answers you worked out yourself and how) in `verification/oracle.md`, browser screenshots in `verification/browser/`, what failed and what you changed, and what this does not prove
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-20-done` and pushed to your fork.

## References

- [Book lesson 24.6: metrics you can defend](https://agentfactory.panaversity.org/)
- [The reference day](../docs/reference-day.md)
- [Agentic Application Verification](../docs/agentic-app-verification.md)

---

[← Step 19](../step-19-from-simulator-to-the-bench/README.md) · [Roadmap](../README.md#roadmap) · [Step 21 →](../step-21-capstone-i-the-physical-factory/README.md)
