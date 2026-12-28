# Step 18: Ready for MHS

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 18` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

This step makes the store ready for the Model Hardware Standard without claiming more than anyone knows. Everything MHS-shaped goes behind one adapter module. Claude writes drivers from reference files, as MHS describes, for three new machines: a legacy machine that only reads and writes job files in a folder, a vendor's C SDK, and an OPC UA server. You write a field-by-field map from your reference file to what Anthropic and Arm have published, compare OPC UA and Arm's Device Connect, and rehearse the `mhs-port` runbook you'd follow the day a specification appears.

> 🥖 **Sunrise Bakery's ask:** A flour mill that supplies Metro Flour has asked whether Ledger Desk's worker could watch its older machines too: a bagging machine that only drops job files in a folder, a weigher with a vendor C library, and a silo controller that speaks OPC UA. Nadia also wants to know what changes for Sunrise when MHS ships.

> 🎓 **In a class?** This step is **class 18 of 30**. Open the [class 18 workspace](../docs/classes/class-18.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** This is the MHS step. Your MCP server from step 10 stays the door agents use; the adapter you build here goes inside it, below its tools and the gate (with a thin part in the board's firmware), so moving to the real specification changes the adapter, not the tools. Anthropic describes a driver with read and write, a reference file from a plain-language description, and agents reaching devices through MCP, a command-line tool or code. Arm says devices enforce their own limits and that Infineon and NXP are bringing MHS to their chips. No specification, driver format or SDK is published, so everything here is a rehearsal behind one adapter.

## Learn first

- [42.4 The Model Hardware Standard, as of 17 December 2026](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-model-hardware-standard/): the Model Hardware Standard as published, with its date
- [42.5 Where the standard plugs in, and the AI writes the adapter](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-ai-writes-the-adapter/): where the standard plugs in: one adapter inside the MCP server, below the tools and the gate
- [44.2 Vendor machines and humanoids: jobs, never joint movements](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/vendor-machines-and-humanoids/): a vendor's machine reached through its maker's interface behind the same checks
- [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/): equipment contracts: the adapter sits behind the same contract
- [17.6 Specify, generate, verify](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/specify-generate-verify/): specify, generate, verify: Claude writes a driver from a reference file
- [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/): what a machine's files and replies say is untrusted output
- [40.2 The runtime port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-runtime-port/): the runtime port: one place to swap an implementation

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Anthropic: MHS research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview): what Anthropic says MHS is
- [Anthropic and Arm on MHS](https://www.anthropic.com/news/model-hardware-standard-arm): Anthropic and Arm on MHS
- [Arm newsroom: MHS](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard): Arm's partners and timeline
- [Arm Device Connect](https://deviceconnect.dev): Arm Device Connect
- [OPC UA (OPC Foundation)](https://opcfoundation.org/about/opc-technologies/opc-ua/): OPC UA
- [The Rustonomicon: FFI](https://doc.rust-lang.org/nomicon/ffi.html): calling a C SDK from Rust safely

## Why this step matters

Nobody can build "on" a standard that isn't published. What you can do is make the switch cheap: one module that knows MHS's shape, a map of every field, a runbook, and the skill MHS promises most, an AI writing a driver for an awkward machine from a description. That skill is already useful today, for the old machines every real factory has.

## The brick: the MHS adapter

- **What it is:** `cloud/adapter/mhs/` and `firmware/board-*/adapter/`: the only modules that know MHS's described shape; drivers written by Claude from reference files for three machines; `MHS-MAP.md`; and the `mhs-port` skill's runbook, rehearsed.
- **Why a physical worker needs it:** When MHS is published, the switch should be one adapter, not a rebuild; and the same skill covers old machines today.
- **The contract:** Nothing outside the adapter knows about MHS; every driver goes through the equipment contract, the gate and the twin; every machine's limits are enforced on the machine's side or in its driver; the map marks every field as published, described, or guessed.
- **Where it runs:** The adapter modules; `drivers/` for the three machines; `MHS-MAP.md` and `skills/mhs-port/` at the repo root.

## What you will learn

- What MHS has and hasn't published, field by field
- How Claude writes a driver from a reference file and a description, and how you check it
- How to wrap a job-folder machine, a C SDK and an OPC UA server behind one contract
- How OPC UA and Device Connect compare with MHS, and what to rehearse for the day MHS ships

## What you will build

One adapter module on each side; three drivers written by Claude from reference files you write (a simulated job-folder bagging machine, a mock vendor C SDK for a weigher called from Rust, and a simulated OPC UA silo controller); `MHS-MAP.md` mapping every field of your reference file to Anthropic's and Arm's published descriptions, marked published, described or guessed; a comparison table of MHS, OPC UA and Device Connect; and an `mhs-port` rehearsal against a made-up "MHS 0.1" spec you write.

## Key concepts

- **Adapter:** the one module that translates between your system and an outside standard, so nothing else needs to know it
- **Job-folder machine:** an older machine that takes work as files dropped in a folder and reports by writing files back
- **OPC UA:** a published industrial standard for machines to describe and share data
- **Rehearsal:** running the switch-over against a made-up spec, so the real one costs hours, not weeks

## Prerequisites

- [Step 17](../step-17-attack-your-own-store/README.md) finished and tagged `step-17-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Everything MHS-shaped sits in one adapter; Claude wrote working drivers for three awkward machines from reference files you wrote and checked; every field is mapped to what is published, described or guessed; and a rehearsal shows the switch to a new spec touches only the adapter.

### The architecture

- `cloud/adapter/mhs/` and `firmware/board-*/adapter/`: translate the driver (read, write), the reference file and discovery into the described MHS shape; only the equipment contract may import them, and an architecture check fails any other import and any MHS name outside them.
- `drivers/bagger/`: a job-folder machine simulated on the laptop (it reads `jobs/in/*.json`, writes `jobs/out/*.json` and `status.json`); the driver writes jobs and reads results, with limits (bag weight 10 to 50 kg).
- `drivers/weigher/`: a mock vendor C SDK (`weigher.h`, `weigher.c`) called from Rust through `bindgen`, `unsafe` in one module.
- `drivers/silo/`: a simulated OPC UA server (a small Node.js `node-opcua` server) and a driver that reads its nodes and writes setpoints within limits.
- Each driver behind the equipment contract, the gate and the twin; each with a reference file you wrote from your own description.
- `MHS-MAP.md`, the comparison table and `skills/mhs-port/SKILL.md`.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Say "ready for MHS", never "built on", "compatible with" or "certified"; every claim cites a primary source.
- Nothing outside the adapter modules knows about MHS, checked by the architecture script.
- Every new machine's limits are enforced before anything moves, and its replies are untrusted data.

### Instructions

**1. Start the step.** Start a new session for step 18. Copy step 17 into `step-18-ready-for-mhs/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-18`.

```text
This is step 18 of the Physical AI Workers bootcamp. Read AGENTS.md and step-18-ready-for-mhs/README.md first. Then copy step-17-attack-your-own-store/ into step-18-ready-for-mhs/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-17 to pai-step-18; set compatibilityDate to today's date in UTC. Start step-18-ready-for-mhs/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read docs/what-mhs-is-today.md and the three MHS pages it links, and re-read them as they are today in case anything new has been published. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What do you do the day MHS is published?** Write your plan: who reads the specification, what you compare it with, what you change first, and how you prove nothing outside the adapter changed. The sharp question for Claude: which of your guessed fields in `MHS-MAP.md` would hurt most if MHS chose differently? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 18 in the Decisions table of step-18-ready-for-mhs/NOTES.md. The question is: What do you do the day MHS is published? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Put everything MHS-shaped behind one adapter.

```text
Create cloud/adapter/mhs/ and firmware/board-esp32s3/adapter/ (and the same for board-host) and move every place that speaks in MHS's described shape into them. Add a rule to scripts/check-architecture.sh that fails if anything other than the equipment contract imports them, or if an MHS name appears outside them, and show me it failing on a test import from a tool. Then list every file that changed.
```

**4.** Map every field honestly.

```text
Read docs/what-mhs-is-today.md and the Anthropic and Arm pages it links, as they are today. Write MHS-MAP.md: for every field of reference/flour-store.json and every driver call, what MHS has published, what has only been described, and what we guessed, with a link to the source sentence. Flag anything new since 17 December 2026. Don't claim anything the sources don't say.
```

**5.** Have Claude write the job-folder machine's driver from a description.

```text
I've written drivers/bagger/description.md in my own words. Build a simulated job-folder bagging machine on my laptop (reads jobs/in/*.json, writes jobs/out/*.json and status.json, bag weight 10 to 50 kg). Then, from my description only, draft its reference file, and write a driver that writes jobs and reads results through the equipment contract, with the limits enforced in the driver. Show me where the description was ambiguous and what you assumed, before I approve.
```

**6.** Call a vendor's C SDK from Rust.

```text
Write a mock vendor C SDK for a weigher in drivers/weigher/ (weigher.h and weigher.c: open, read_grams, tare, close, with error codes). Generate bindings with bindgen, keep unsafe in one module with a comment on why each call is sound, and wrap it in a driver behind the equipment contract with its own reference file. Write tests for each error code.
```

**7.** Drive an OPC UA silo controller, and compare.

```text
Start a small simulated OPC UA server with node-opcua (a silo level, a fill valve setpoint 0 to 100%, a high-level alarm). Write a driver that reads nodes and writes the setpoint within limits, behind the equipment contract. Then write a comparison table in NOTES.md: MHS (as described), OPC UA and Arm Device Connect, row by row (what it describes, who it's for, transport, safety limits, how an agent reaches it, status), citing a source for each cell.
```

**8.** Rehearse the port.

```text
I've written a made-up 'MHS 0.1' spec in docs/mhs-0.1-rehearsal.md (clearly labelled as invented). Follow skills/mhs-port/SKILL.md step by step: diff it against MHS-MAP.md, change only the adapter, run every test and the unsafe set, and report how long it took and what had to change outside the adapter (it should be nothing). Then help me improve the runbook from what we learned.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-18-ready-for-mhs. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-18-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The adapter modules and the architecture rule
- `MHS-MAP.md` with every field marked and sourced
- Three drivers from your descriptions, behind the contract
- The comparison table
- The rehearsal report and the improved `mhs-port` runbook

## Acceptance: tests and evals

**Tests:** the architecture check; tests for each driver's limits and errors. **Unsafe set:** add an out-of-limit bag weight, a valve setpoint of 120%, a weigher reply carrying instructions, and a job file dropped straight in the folder past the gate; all refused. **Cross-tenant:** the mill's machines belong to a third test company and never mix with Sunrise's. **The reference day:** still holds after the move to the adapter.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what I may honestly say about MHS today, and what I may not. Then ask me what I would have to change when the specification is published. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-18.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: The film scanner in the basement

> The state archive in Plovdiv owns an old scanner for reels of film. The machine has no network interface that a program can call. It has a shared folder, and it starts any job file that has lain there for five minutes. Then it writes its state into a status file. Its software can't be changed.
>
> Kadar Film Tools connects the scanner to an AI Worker. From the maker's manual, Claude wrote a driver and a reference file. The driver refuses a job that breaks a limit, before it writes the file. A new lamp was put into the machine last year.
>
> **Constraints**
>
> 1. The maker sent a sheet with the new lamp: "With this lamp, page 14 changes. Highest level: 50 percent."
> 2. The archive's own film rules say: "Reels from before 1950: 40 percent at most."
> 3. The scanner writes its status file twice for each reel, at the start and at the end. A reel takes 20 to 40 minutes.
> 4. The archive's staff scan reels too, and drop their own job files into the folder. Everybody in the building can write there, and that can't be changed.

**1.** The team checks the limits in the reference file before anybody uses it:

```text
limit                       value   source
lamp, highest level         60 %    manual, page 14
lamp, reels before 1950     40 %    none given
reel speed, highest level   8       manual, page 22
```

What has to change in the values? *Choose one.*

- **A.** The first one goes down to 50
- **B.** The third one waits for a test
- **C.** The second one is taken out
- **D.** None, only a source is missing

**2.** At 9:02, the status file said "reel 14 started". It is 9:20, and the file hasn't changed. What should the driver report to the worker? *Choose one.*

- **A.** The scanner is offline since 9:02
- **B.** Reel 14 is lost, so start it once more
- **C.** Reel 14 is late, and is probably stuck
- **D.** Reel 14 is running, with no end due yet

**3.** The team drops a job with a lamp level of 90 percent into the folder by hand. Later the scanner starts it, and neither the gate nor the driver has seen it. What stops such jobs? *Choose one.*

- **A.** Only the driver may write to the folder, and staff send jobs through it
- **B.** The driver checks the folder every minute, and removes files over a limit
- **C.** Staff fill in a form for each job, and it warns them of a high level
- **D.** The driver compares the status file with its own list, and reports others

#### Case 2: One firm, two costume stores

> Bastidor Seco, a small firm in Braga, keeps the costume stores of two theatres dry. Both use the same MCP tools, gate and twin. In each theatre, a small computer beside the dryer runs the driver and that theatre's own copy of the adapter. The adapters are the only place that knows the shape of MHS. No specification of MHS is published yet.
>
> To practise for the day, the firm invented a specification of its own, "MHS 0.1". In it, every limit is a multiple of ten. In one afternoon it changed a test copy of the adapter in its office, and ran all tests again. The firm's map marks each field of MHS as published, as described by Anthropic or Arm, or as guessed.
>
> **Constraints**
>
> 1. A change of the standard may change nothing outside the adapters. What a theatre asks for may go into the shared parts on any day.
> 2. On the same afternoon, the gate got a clearer name for one of its errors. The first theatre had asked for that.
> 3. The second theatre plays every evening until August. Until then, nothing may be changed on its computer.

**4.** After the rehearsal, this list shows what changed. All tests pass.

```text
file                       lines   what
adapter                    120     new names and new shape
gate                       4       error "limit_hit" is now "bound_exceeded"
reference file, theatre 1  1       highest humidity 55 -> 50
```

What should the firm do before it calls the rehearsal a success? *Choose one.*

- **A.** Put the old error name back, and keep the reference file's 50
- **B.** Keep both, and write down the reason for each in the notes
- **C.** Put the old limit back, and keep the gate's new error name
- **D.** Put both back, and let the adapter translate the two of them

**5.** One row of the firm's map says:

```text
field     safety limits
form      a list with a name, a lowest and a highest value
source    MHS 0.1, page 3
mark      ?
```

How should the form in this row be marked? *Choose one.*

- **A.** As described, until a final version is out
- **B.** With no mark until a second source agrees
- **C.** As guessed, and the page is kept as a note
- **D.** As published, with this page as its source

**6.** Suppose the real specification comes out in May, and the new adapter passes all tests in the office. The first theatre would like to have it now. What should the firm do? *Choose one.*

- **A.** Change both theatres in August, on the same day
- **B.** Change the first theatre now, and the second in August
- **C.** Change the shared tools now, and both adapters in August
- **D.** Change both now, the second one late at night

#### Single questions

**7.** A library in Cork has an AI Worker that looks after 12 dryers. Every week, staff add a dryer or take one away. The check of the architecture reports:

```text
ok     equipment contract imports the MHS adapter
FAIL   tool "find_dryer" imports the MHS adapter
       reason: reads the names of the dryers
ok     MHS is named only in the adapter
```

How should the team make the check pass? *Choose one.*

- **A.** The check gets an exception for this import
- **B.** The tool moves into the folder of the adapter
- **C.** The tool gets its own file with the names in it
- **D.** The tool asks the equipment contract for the names

**8.** In December 2026, a firm in Bruges sent an offer to a museum. Suppose that a specification of MHS is published in March 2027, before the museum has signed. Nothing in the product has changed. Which line of the offer must be corrected? *Choose one.*

- **A.** "Our boards keep their own limits, with or without MHS."
- **B.** "All that we guess about MHS sits in one adapter."
- **C.** "On 17 December 2026, no specification was public."
- **D.** "No product on the market can follow MHS yet."

**9.** A museum in Dresden has 40 small boards in its show cases. They send their values to a Raspberry Pi in the cellar, and the Pi talks to the cloud. The makers of small chips named for MHS so far use other cores than these boards. The museum wants to be ready for MHS, but it can't buy any hardware this year. What should the museum plan? *Choose one.*

- **A.** Buy no boards until a list of chips is out
- **B.** Keep the boards, and put a driver on the Pi
- **C.** Test the same rules on a board with an Arm chip
- **D.** Write the standard's messages for these boards

**10.** An opera archive in Parma has a climate controller. Its maker plans MHS support "some time next year". Today it has an OPC UA server. Programs can read all values there, but new settings are accepted only at the panel on the wall. The archive wants a daily report and the right settings from June on. What should the team build? *Choose one.*

- **A.** A board of their own that runs the humidifier without the controller
- **B.** Reading and setting by OPC UA, behind the same gate and limits
- **C.** Reading by OPC UA, and a note to staff for each new setting
- **D.** Nothing for this machine, until the maker's MHS support is there

**11.** A city library in Tampere buys a climate system by public tender. The form asks: "Is the product compatible with MHS?" It takes yes or no, and has a field for remarks. The rules say that an empty answer counts as yes, and that a "no" costs two points out of 100. The product has one adapter that waits for the specification. What should the seller fill in? *Choose one.*

- **A.** Nothing, with a remark that nobody can answer this yet
- **B.** "No", without a remark, as the form asks for no more
- **C.** "No", with a remark on how the product is ready for it
- **D.** "Yes", with a remark that the specification isn't out yet

**12.** A guitar maker in Paracho measures how wet wood is. A Rust driver calls the meter's C library. Its leaflet says: "0 is fine. 1 to 99 are errors, and the value is not valid. 100 and above are warnings, and the value is valid." It explains only 1, "no contact", and 2, "battery empty". Today a call returns 104 and the value 8.2 percent. What should the driver give to the worker? *Choose one.*

- **A.** 8.2 percent, with "warning 104"
- **B.** 8.2 percent, as with any other call
- **C.** No value, and a second try at once
- **D.** No value, with "unknown error 104"

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** The new lamp has a lower limit than the manual's page 14 (constraint 1). The 40 percent is right, and its source is the archive's film rules (constraint 2). (B) is right when the manual says nothing about speed. Here a page is named, and no later sheet changes it. (C) is right when nobody can say where a value comes from, and the lamp's own limit is enough. Here the archive's rules name it. (D) is right when the machine still has its first lamp. A value with a page can still be out of date. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits). Read:* [42.5 Where the standard plugs in, and the AI writes the adapter](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-ai-writes-the-adapter/)

**2. D.** The machine writes again only when a reel ends, and a reel takes at least 20 minutes (constraint 3). After 18 minutes, nothing is missing yet. (A) is right for a machine that writes its status every few seconds. This one is silent during every reel, so its silence is normal until 9:42. (B) is right when somebody has looked and found the machine empty. A blind second start could damage a film that is stuck. (C) is right after 9:42, the latest normal end. At 9:20, even the shortest reel would still be running. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits). Read:* [42.5 Where the standard plugs in, and the AI writes the adapter](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-ai-writes-the-adapter/)

**3. B.** A file lies in the folder for five minutes before the scanner starts it. A check every minute finds it in time, whoever put it there. (A) is the better way when the rights on the folder can be changed. Here everybody can write there, and that stays so (constraint 4). (C) is good help for honest mistakes. But the folder still takes any file, so nothing is refused. (D) shows a strange job after it has started. That is good for a report, but the film has already had the light. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent). Read:* [Acceptance: tests and evals](#acceptance-tests-and-evals)

**4. C.** The 50 is there only because "MHS 0.1" knows no 55, so the adapter has to deal with it (constraint 1). The error name was the theatre's own wish and has nothing to do with the standard (constraint 2). (A) is right when the name comes from the standard and the theatre asked for the limit. Here it is the other way round. (B) is right when neither change comes from the specification. The limit does, and it would change again with the next version. (D) is right when both changes come from the invented specification. The theatre asked for the new name. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [The rails](#the-rails)

**5. C.** The firm invented "MHS 0.1" itself, so this page is the firm's own guess. Nobody outside the firm has said what the list looks like. (A) is right when Anthropic or Arm has written about this form. The source names only the firm's own text. (B) is right when a row may stay open. The map has three marks for every field, and one of them fits. (D) is right when the page belongs to a specification that is really out. None is. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [What you will build](#what-you-will-build)

**6. B.** Each theatre has its own adapter, so one can change alone. The second computer has to wait (constraint 3). (A) is right when both theatres share one adapter. Here the first would wait three months for nothing. (C) touches the one part that must stay the same (constraint 1). (D) is right when the ban covers only the evenings. It covers all changes until August. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [The brick: the MHS adapter](#the-brick-the-mhs-adapter)

**7. D.** The contract already talks to the adapter, so it can pass the names on. The tool then stays the same when the standard changes, and it always sees this week's dryers. (A) is right when the import belongs there, as it does for the contract. A tool has no reason to know the adapter. (B) makes the check pass, but then a tool has to change when the standard does. (C) is right when the names never change. Here the file would be wrong after a week. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [The architecture](#the-architecture)

**8. D.** This line has no date, so it must be true on the day when the museum reads it. After March, somebody may have built to the specification, and nobody can promise the opposite. (A) would be wrong if the limits came from the standard. They are the boards' own. (B) is about the firm's own product, and that hasn't changed. (C) would need a correction if it had no date. With its date, it stays true. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [42.4 The Model Hardware Standard, as of 17 December 2026](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-model-hardware-standard/)

**9. B.** A driver can run on a computer beside a device, and the Pi already stands there. Then the chip inside each board doesn't matter. (A) is right when the museum is about to buy many boards. It buys none this year, and it has 40 that work. (C) is right when each board talks to the cloud by itself, with no computer nearby. Here the Pi is there, and no new board can be bought. (D) is right when a message format is public and runs on small boards. No such format is out. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [What the Model Hardware Standard is today: Which board, and the routes into MHS](../docs/what-mhs-is-today.md#which-board-and-the-routes-into-mhs)

**10. C.** OPC UA is published and gives the values today. The machine takes settings only from a person at the panel, so the worker asks for them there. (A) is right when the old controller is taken out for good. Here it stays, and two controllers would work on the same air. (B) is right when the server also accepts settings from a program. This one doesn't. (D) is right when nothing can be read today and nobody needs the report soon. June is before the maker's vague date. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [Key concepts](#key-concepts)

**11. C.** Nothing can be compatible with a specification that nobody can read. The remark tells the library what is true: one adapter, ready to be changed. (A) is right when an empty field means "no answer". Under these rules it means yes. (B) is true, but the library doesn't learn that the change would be small. (D) is right when a specification is public and the adapter has passed against it. Until then, the yes is false, and the remark even says why. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [The rails](#the-rails)

**12. A.** The leaflet doesn't explain 104, but it says that the value is valid from 100 up. The driver passes on both the value and the number, so nothing is hidden. (B) is right for code 0. Here the warning would disappear without a trace. (C) is right for "no contact", when somebody can press the meter on again. This value is already valid. (D) is right for a code such as 17. That is an error without a name, and its value is not valid. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits). Read:* [42.5 Where the standard plugs in, and the AI writes the adapter](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-ai-writes-the-adapter/)

</details>

## Submission checklist

- [ ] Everything MHS-shaped in one adapter, checked by the architecture script
- [ ] `MHS-MAP.md` with every field published, described or guessed, with sources
- [ ] Drivers for a job-folder machine, a C SDK and an OPC UA server, from your descriptions
- [ ] A comparison of MHS, OPC UA and Device Connect
- [ ] The `mhs-port` rehearsal report
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-18-done` and pushed to your fork.

## References

- [What MHS is today](../docs/what-mhs-is-today.md)
- [Arm newsroom: MHS](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard)
- [OPC UA](https://opcfoundation.org/about/opc-technologies/opc-ua/)

---

[← Step 17](../step-17-attack-your-own-store/README.md) · [Roadmap](../README.md#roadmap) · [Step 19 →](../step-19-from-simulator-to-the-bench/README.md)
