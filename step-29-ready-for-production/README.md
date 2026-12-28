# Step 29: Ready for Production

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 29` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The last build step turns everything into something you could ship to a real site and support for years: a release process with a pinned toolchain and a build you can repeat, a software bill of materials, release notes, and measured budgets (flash, memory, boot to safe, reconnect, command time and power) that CI fails when they're broken. The defence argues that the board and the site are ready for a real client, and what would still worry you. Then you make your Domain Switch Fork.

> 🥖 **Sunrise Bakery's ask:** Sunrise wants to put the system in all three outlets next season, and its insurer wants to see how Ledger Desk ships a change. Nadia's question is the one every client asks: is it ready, and how do you know?

> 🎓 **In a class?** This step is **class 29 of 30**. Open the [class 29 workspace](../docs/classes/class-29.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. After it, submit milestone 7. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** When MHS is published, the switch is one adapter, rehearsed in step 18. A release process with pinned versions and budgets is what lets you make that switch as a normal release, tested, signed and staged like any other.

> 🔒 **Production firmware.** Milestone 7 makes the board fit for a real site. On the Virtual track the update, rollback and lock-down logic is a state machine in the `rules` crate (tested with `cargo test`) and runs for real in Espressif's QEMU, which emulates the flash and, with ESP-IDF's virtual eFuses, the security settings. On the Kit track you may also run it on a board you are willing to lock.

## Learn first

- [45.5 Ready for production: a release process with measured budgets](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/ready-for-production/): a release process with measured budgets, and what "production-ready, not certified" promises
- [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/): checks and regression tests in CI
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): metrics you can defend: budgets as numbers
- [33.7 Deploy and read the bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/deploy-and-read-the-bill/): deploy and read the bill
- [40.8 The AI Worker factory](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-ai-worker-factory/): the AI Worker factory: shipping the same worker again and again
- [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/): the Panaversity AI Method for a release

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Reproducible builds](https://reproducible-builds.org/): what a reproducible build is
- [ESP-IDF programming guide (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/): ESP-IDF's build and size tools
- [espflash](https://docs.rs/crate/espflash/latest): flashing and reading images
- [ESP-IDF over-the-air updates](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html): releases through OTA

## Why this step matters

Most physical projects stop at "it works on my bench". A client needs to know that the same source builds the same image next year, that a change can't quietly make the board slower, hungrier or bigger than it can afford, and that every release is signed, staged and recorded. That, not one more feature, is what makes a physical worker a product.

## The brick: the release process and budgets

- **What it is:** `RELEASE.md` (the steps from a merged change to a staged rollout), a pinned toolchain, a build you can repeat with the same hash, a software bill of materials, release notes, and `BUDGETS.md` with limits that CI measures and fails on.
- **Why a physical worker needs it:** A client can't run a site on firmware nobody can rebuild, measure or trace.
- **The contract:** Every release is built from a tagged commit with the pinned toolchain, repeats with the same image hash, carries a bill of materials and notes, meets every budget, is signed and goes out through step 28's staged rollout; a budget changes only by a recorded decision.
- **Where it runs:** `RELEASE.md`, `BUDGETS.md`, `rust-toolchain.toml`, CI workflows and `releases/` in the step root.

## What you will learn

- How to pin a Rust and ESP-IDF toolchain so the same source builds the same image
- How to set and measure budgets for flash, memory, timing and power
- How to write a release process a client and an insurer can follow
- How to argue that a physical system is ready, and say honestly what isn't

## What you will build

A pinned toolchain (`rust-toolchain.toml`, the ESP Rust version from `espup`, the ESP-IDF version, `Cargo.lock` and the npm lockfiles); a reproducible-build check in CI that builds twice and compares hashes; a software bill of materials for the firmware, gateway and cloud; release notes from the changes; `BUDGETS.md` with measured limits checked in CI; `RELEASE.md`; and one full release, v1.0.0, built, signed, staged and recorded.

## After this step: your Domain Switch Fork

With step 29 you have finished the whole worked example: all four parts of the Academy on Ledger Desk, and Part IV's physical worker twice moved to another industry. Now make your [Domain Switch Fork](https://github.com/panaversity/learn-ai-native-startup/blob/main/docs/domain-switch-fork.md): fork Parts I to IV into your own market or client. Keep the Reflex Architecture's three checks, the gateway's check, the rails, the release process and the budgets. Rewrite only what is about the work: your own devices, limits, people and reference day. Redo the evidence (interviews, pilots and payments) with real people there. Steps 30 to 32 prepare you for PCPAI-F and can run alongside it.


## Key concepts

- **Pinned toolchain:** fixing the exact versions of the compiler, ESP-IDF and every dependency, so a build next year matches this one
- **Reproducible build:** building the same source twice gives the same image, byte for byte
- **Budget:** a measured limit, such as free memory or time to reach a safe state, that a change may not break
- **Software bill of materials:** a list of every component and version in what you ship, so you can answer "are we affected?" when a flaw is found

## Prerequisites

- [Step 28](../step-28-a-fleet-you-can-watch/README.md) finished and tagged `step-28-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

One release, v1.0.0, that anyone with the repo could rebuild to the same hash, that meets every measured budget, carries its bill of materials and notes, and went out signed through a staged rollout; and a defence that argues it is ready for a real site and says what still worries you.

### The architecture

- `rust-toolchain.toml`, the ESP-IDF version in the board's config, `Cargo.lock` and npm lockfiles: all pinned and committed; ESP-IDF shared in one global folder, not a copy per step.
- CI: build the firmware twice in clean jobs and compare hashes; build the gateway and cloud; run every test, the unsafe set, the evals' high-risk cases and the budget checks.
- `BUDGETS.md`: flash used, free heap and its low-water mark, boot to safe state, reconnect after a drop, command to report, and the crate tag's battery life; each with a limit, how it's measured and the last value.
- `RELEASE.md`: tag, build, check, sign (in your own terminal), notes, bill of materials, staged rollout, record.
- `releases/v1.0.0/`: notes, bill of materials, image hash, budget results and rollout record (never the key).

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Every toolchain and dependency version is pinned and committed.
- A budget changes only by a recorded decision, never to make CI pass.
- Signing stays in your own terminal; the key never enters CI, the repo or a chat.
- A release goes out only through the staged rollout and its halt rules.

### Instructions

**1. Start the step.** Start a new session for step 29. Copy step 28 into `step-29-ready-for-production/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-29`.

```text
This is step 29 of the Physical AI Workers bootcamp. Read AGENTS.md and step-29-ready-for-production/README.md first. Then copy step-28-a-fleet-you-can-watch/ into step-29-ready-for-production/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-28 to pai-step-29; set compatibilityDate to today's date in UTC. Start step-29-ready-for-production/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which budgets matter most for Sunrise, and what are their limits?** Choose the budgets you'll hold (at least five) and set each limit from what you measured, with a margin, and why it matters to the store. The sharp question for Claude: which budget, if broken slowly over ten releases, would hurt Sunrise first, and would your CI catch it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 29 in the Decisions table of step-29-ready-for-production/NOTES.md. The question is: Which budgets matter most for Sunrise, and what are their limits? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Pin everything.

```text
Pin the toolchain: rust-toolchain.toml for the ESP Rust channel and the host's stable Rust, the ESP-IDF version in the board's config, Cargo.lock and the npm lockfiles, all committed. Set ESP-IDF to install once in a shared global folder rather than inside each step, and tell me how much disk that saves. Then show me how a classmate would rebuild my firmware on a clean machine, step by step.
```

**4.** Make the build repeatable.

```text
Add a CI job that builds the firmware twice in clean jobs and compares the image hashes. Turn on ESP-IDF's reproducible-build setting and remove anything that puts a time, a path or a random value into the image. Show me the two hashes matching, and explain each change you made.
```

**5.** Measure the budgets.

```text
I've written BUDGETS.md with my budgets and limits from the design call. Write a check for each (flash used from the build's size report, free heap and its low-water mark from health, boot to safe and reconnect times from QEMU and the laptop board, command to report from the twin's audit, and the tag's battery life estimated from its wake pattern), run them in CI and record the last values. Then make one change that breaks a budget and show CI failing.
```

**6.** Write the bill of materials and the notes.

```text
Generate a software bill of materials for the firmware, the gateway and the cloud from the lockfiles, and release notes from the commits since the last tag, grouped by what changed for Sunrise. Show me any dependency that is unmaintained or pre-1.0, and tell me what I'd do if a flaw were found in it.
```

**7.** Write the release process and ship v1.0.0.

```text
I've written RELEASE.md: tag, build, check, sign, notes, bill of materials, staged rollout and record. Check it against what my repo really does and list every step that isn't automated or isn't written down. Then walk me through releasing v1.0.0: I tag it in GitHub Desktop, CI builds and checks it, I sign it in my own terminal, and you start the staged rollout on my simulated fleet. Record everything in releases/v1.0.0/ except the key.
```

**8.** Rehearse the defence.

```text
Read my RELEASE.md, BUDGETS.md and releases/v1.0.0/. Tell me the three things a sceptical client or insurer would still worry about, and which of them I can fix and which I can only disclose. Don't change my files. Then ask me five hard questions, one at a time, as an examiner at my final defence: one on a budget, one on rebuilding the image, one on a bad release, one on MHS and one on what I'd do differently for my own domain.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-29-ready-for-production. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-29-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Pinned toolchain files and lockfiles, committed
- The reproducible-build job with matching hashes
- `BUDGETS.md` with measured values, and the CI run that failed on a broken budget
- The bill of materials and release notes
- `RELEASE.md` and `releases/v1.0.0/` (no key)
- Your defence video link in `NOTES.md`

## Acceptance: tests and evals

**Build:** two clean builds give the same image hash. **Budgets:** every budget measured in CI; a broken one fails the run. **Release:** v1.0.0 tagged, signed, staged and recorded. **Unsafe set:** 100% refused. **The reference day:** holds on the release build. **Tenant isolation:** the cross-tenant suite passes on the release.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me whether I could build exactly the same firmware again in two years. Then ask me what I would do on the day that one of its libraries turned out to be unsafe. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-29.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Doors in the frost

> Rimfrost Lager in Alta has a cold hall with six fast doors, and a startup makes the firmware of their boards. Each release is tested on a simulator, down to minus 30 degrees.
>
> Now Rimfrost wants the boards to count the pallets that pass. The customs office asks for this count in ten days. The new code works, but the slowest rule now takes 240 milliseconds. The limit in the startup's budget is 200, so CI stops the change. A faster rule would take three weeks.
>
> **Constraints**
>
> 1. A door must stand still 600 milliseconds after its light barrier sees something. The motor needs 150 of them, and the slowest rule gets the rest.
> 2. The 200 is the startup's own number. It is twice the first measurement, so that a slow change is noticed early.
> 3. A board must keep 60 KB of memory free, and be safe 3 seconds after the start. It may send 3,200 messages a day. Its firmware must fit into 1,536 KB.
> 4. Release 4.1 ran on a real door for nine days, at minus 24 degrees. Release 4.2 changed the rule that stops a door. Release 4.3 added new reports, and changed no rule.

**1.** What should the startup do about the change that CI has stopped? *Choose one.*

- **A.** Move the limit to 300, with a written reason and a name
- **B.** Make the rule faster first, and deliver the count later
- **C.** Release it now, with this one check switched off for once
- **D.** Take this budget out, and keep only the 600 of the door

**2.** Rimfrost's insurer asks about release 4.3: "Has the rule that stops the doors worked on a real door in the frost?" What is the true answer? *Choose one.*

- **A.** "Yes, a real door in the hall ran for nine days, at minus 24 degrees."
- **B.** "No, a real door ran in the frost only before this rule changed."
- **C.** "No, nothing that we make has run in real frost so far."
- **D.** "Yes, the rule was tested down to minus 30 degrees."

**3.** The team looks at the last releases, before the pallet count. Each new release seems to change the numbers by about the same step:

```text
release             4.0     4.1     4.2     4.3
lowest free memory  84      80      76      72 KB
firmware size       1300    1350    1400    1450 KB
messages a day      2350    2450    2550    2650
boot to safe        2.1     2.2     2.1     2.2 s
```

Which budget needs work first? *Choose one.*

- **A.** Lowest free memory
- **B.** Boot to safe
- **C.** Messages a day
- **D.** Firmware size

#### Case 2: What is in the shops

> Takel Verhuur in Kortrijk lends tools from twelve shops. In each shop, four boards guard the cabinets, and a gateway speaks for them. A board only opens links itself, and accepts none. The gateway opens a link to the twin, and also accepts the links of its boards.
>
> CI builds the firmware twice, in two clean jobs that start in the same second, and compares the hashes. The insurer wants to see that others can repeat this. So Ana, a developer, builds the same release on a laptop three days later. Ana uses a copy of the CI container, with the same folders, names and settings.
>
> **Constraints**
>
> 1. An extra release costs a night's work in all twelve shops. It is only for a fault that somebody can use against a shop.
> 2. The normal way of a release takes one day of checks. Then come three days in one shop, and five days in three more shops. In the night after the last of these days, the other eight get it.
> 3. After the last shops have it, the team wants four full days before the spring rush.

**4.** Ana compares the three builds:

```text
                CI, job 1    CI, job 2    Ana's laptop
source          8c1f         8c1f         8c1f
compiler        as pinned    as pinned    as pinned
libraries       lockfile     lockfile     lockfile
image hash      d41a         d41a         77be
```

What should the team do? *Choose one.*

- **A.** Let the insurer repeat the build in CI only
- **B.** Keep the time of the build out of the image
- **C.** Keep the folder's name out of the image
- **D.** Pin the libraries on the laptop as well

**5.** A flaw is found in the library "tls-lib", versions 1.2 to 1.5. An attacker can use it only against a program that accepts links. The release that runs in all shops lists:

```text
part of release 2.3     component   version
firmware of the boards  tls-lib     1.4
gateway                 tls-lib     1.6
gateway                 broker      2.0
twin                    no tls-lib  -
```

What should the team do? *Choose one.*

- **A.** Prepare an extra release for the boards, and send it this week
- **B.** Put the new library in the next normal release, and note why
- **C.** Take the boards off the network, until the library is replaced
- **D.** Prepare an extra release for the gateways, and send it this week

**6.** The spring rush begins on 1 April. The next release goes the normal way, and its day of checks is the day of its tag. What is the last day for the tag? *Choose one.*

- **A.** 19 March
- **B.** 24 March
- **C.** 28 March
- **D.** 23 March

#### Single questions

**7.** A guard at a warehouse in Chittagong checks the cold rooms by hand. This costs the owner 40 dollars a day. A startup's worker can do it on 27 of 30 days. On the other three, the guard does it as before, and the startup gets nothing. The owner wants to pay 900 dollars a month at most for everything, instead of 1,200. What is the highest price for a good day? *Choose one.*

- **A.** 33 dollars
- **B.** 40 dollars
- **C.** 28 dollars
- **D.** 30 dollars

**8.** Only Joana can sign releases for a maker of parcel lockers in Porto. The release key is in a small device in Joana's desk. Twice this year, a repair waited while Joana was on holiday. The boards were made to trust either of two keys, and the second one has not been given out. The client's contract says that a person signs, and that the record shows which one. What should the maker do? *Choose one.*

- **A.** Let CI sign, but only a release that Joana has tagged
- **B.** Give a second key device to Rui, with a key of its own
- **C.** Put a copy of Joana's key into a safe that Rui can open
- **D.** Let Rui install urgent repairs by cable, without a signature

**9.** A battery tag in a warehouse in Gdansk uses 5 units a day while it sleeps. Sending once a minute adds 6 units a day, and twice as often adds twice as much. The battery has 4,500 units. The budget says that it lasts at least 365 days. The client wants readings as often as possible. How often should the tag send? *Choose one.*

- **A.** Every 60 seconds
- **B.** Every 40 seconds
- **C.** Every 30 seconds
- **D.** Every 50 seconds

**10.** A depot's CI measures how long the slowest rule takes. The limit is 50 milliseconds. The same commit was measured several times:

```text
CI, run 1     38    CI computer: 1 job
CI, run 2     97    CI computer: 9 jobs
CI, run 3     41    CI computer: 1 job
CI, run 4     88    CI computer: 8 jobs
real board, 200 runs    between 36 and 42
```

What should the team change? *Choose one.*

- **A.** Keep the limit, and count the best of five runs in CI
- **B.** Find the slow part of the rule before the next release
- **C.** Measure where no other job runs, and keep the limit
- **D.** Raise the limit to 100, and measure in the same way

**11.** A maker of tool cabinets uses a small library for its door locks, pinned at 0.7. The team's written rule says: "We replace it when it has had no release for six months." Today is 20 October. The last release, 0.8, came on 2 June, and it brings nothing that the cabinets need. Two questions on its page have no answer since August. What should the team do? *Choose one.*

- **A.** Stay on 0.7 now, and look at it again in December
- **B.** Copy 0.7 into their own code, and care for it alone
- **C.** Replace it now with a library of a larger team
- **D.** Move to 0.8 now, to be close to the newest state

**12.** Two bus depots near Leipzig have the same release. But the devices of depot 2 lose their link every hour. The team compares:

```text
                     depot 1, set up in March  depot 2, set up in June
firmware hash        a90c                      a90c
gateway program      3.2, with lockfile        3.2, with lockfile
broker               "newest"                  "newest"
cloud                one Worker for both       one Worker for both
```

What should the team do about its release? *Choose one.*

- **A.** Set up both depots again, so that they have the broker of today
- **B.** Send depot 2 the firmware from before, and watch its links
- **C.** Build the firmware twice, and look for a value that has changed
- **D.** Name one exact version of the broker, and install it at both

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** The door leaves 600 - 150 = 450 milliseconds for the rule, so 240 is safe. The 200 is the startup's own number, and a recorded decision may change it. (B) is right when the door itself needs the 200. Here it costs the client three weeks and makes no door safer. (C) gives the same firmware, but nobody has decided anything, and the next change can be slower without a sign. (D) keeps the door safe today. But a rule that gets slower with each release would be noticed only at 450. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [The rails](#the-rails)

**2. B.** The nine days belong to release 4.1, and 4.2 changed this rule. So the present rule has only been on the simulator (constraint 4). (A) is what the startup would like to say. The door ran with the older rule. (C) is too modest, as 4.1 did run on a real door. (D) leaves out the word that the insurer asked about. The minus 30 were on the simulator. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome). Read:* [45.5 Ready for production: a release process with measured budgets](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/ready-for-production/)

**3. D.** After 4.3 the size goes to 1,500 and then to 1,550, which is over the limit (constraint 3). The memory reaches 60 after three releases, and that still holds. (A) is what often fails first over many releases. Here it breaks only at the fourth release from now. (B) goes up and down by a tenth of a second, and shows no trend. (C) has room for five more releases of 100 messages. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [45.5 Ready for production: a release process with measured budgets](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/ready-for-production/)

**4. B.** Ana's container has the same folders, names and settings as CI. What differs is the time. The two CI jobs start in the same second, so their equal hashes don't show this fault. (A) hides the difference. Then only this one CI could ever repeat the build. (C) is another common cause, and right when each person builds in a folder of their own. Here the folders are the same. (D) is worth a check, but the table shows the same lockfile in all three builds. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [Instructions](#instructions)

**5. B.** The boards have a version with the flaw, but they accept no links. The gateway accepts links, but its version is not one of these. So nobody can use the flaw against a shop (constraint 1). (A) is what the version number alone suggests. But the boards only open links themselves. (C) stops the cabinets' reports for a flaw that can't be used there. (D) has the right idea about who accepts links, but the gateway already has 1.6. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [Key concepts](#key-concepts)

**6. A.** 19 March for the checks, 20 to 22 in one shop, 23 to 27 in three. The others get it in the night before the 28th, and the 28th to the 31st are four full days. (B) forgets the five days in the three shops. (C) is the first full day on which the last eight shops must have it already. (D) forgets the four days before the rush. The last shops would get it in the night before 1 April. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [The brick: the release process and budgets](#the-brick-the-release-process-and-budgets)

**7. C.** Three days with the guard cost 120 dollars. 900 - 120 = 780, and 780 / 27 is a little under 29. (A) divides 900 by the 27 good days, and forgets the guard's 120 dollars. (B) is today's cost, so the owner would save nothing. (D) divides 900 by all 30 days. With the guard's three days, the owner would pay 930. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome). Read:* [Step 25, Key concepts](../step-25-capstone-ii-a-site-of-many-devices/README.md#key-concepts)

**8. B.** The boards already trust a second key, so Rui can sign alone. The record shows whose key it was. (A) is quick, but the key would live in CI, and no person signs. (C) keeps the key out of CI and chats, but then nobody can see from a signature who gave it. (D) can't work on boards that start only signed firmware, and must not. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [45.3 Updates you can trust: signed, staged and rolled back](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/updates-you-can-trust/)

**9. D.** 4,500 / 365 is about 12.3 units a day. Every 50 seconds needs 5 + 6 x 60 / 50 = 12.2, which just fits. (A) needs 11 units and fits too, but the client could have more readings. (B) needs 14 units a day, and the battery is empty after 321 days. (C) needs 17 units a day, and the battery is empty after 264 days. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [The architecture](#the-architecture)

**10. C.** The rule is slow only when the CI computer is busy, and the real board never needs more than 42. So the way of measuring is wrong, and not the rule or its limit. (A) hides a rule that is slow only now and then. (B) is right when the real board has such times as well. It has none in 200 runs. (D) makes CI green, but then a rule that really takes 90 would pass too. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [The brick: the release process and budgets](#the-brick-the-release-process-and-budgets)

**11. A.** The last release is less than five months old, so the rule is not met. Version 0.8 has nothing for the cabinets, and any change needs a full test. (B) takes over all the work of a library that still gets releases. (C) is what the rule asks for from 2 December on. Today it would be work for a risk that is only a feeling. (D) changes a pinned part without a need, and only because it is newer. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [Rust on the board: The risks, and how the bootcamp handles each](../docs/rust-on-the-board.md#the-risks-and-how-the-bootcamp-handles-each)

**12. D.** "Newest" meant one broker in March, and it can mean another one in June. It is the only part that the release doesn't fix. (A) makes the two equal for now, but nobody has chosen or tested that version, and the next depot would again get whatever is newest on that day. (B) changes a part that works at depot 1. The difference is somewhere else. (C) is right when the two hashes differ. Both depots run the same image. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] `VERIFICATION.md` updated for the v1.0.0 commit at all four levels of [verification](../docs/agentic-app-verification.md)
- [ ] Everything pinned; two clean builds with the same hash
- [ ] `BUDGETS.md` measured and checked in CI
- [ ] `RELEASE.md`, the bill of materials and notes
- [ ] v1.0.0 released through the staged rollout and recorded
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-29-done` and pushed to your fork.

## References

- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)
- [The Domain Switch Fork](https://github.com/panaversity/learn-ai-native-startup/blob/main/docs/domain-switch-fork.md)
- [Rust on the board](../docs/rust-on-the-board.md)
- [Standards and versions](../docs/standards-and-versions.md)

---

[← Step 28](../step-28-a-fleet-you-can-watch/README.md) · [Roadmap](../README.md#roadmap) · [Step 30 →](../step-30-know-the-exam/README.md)
