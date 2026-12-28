# Step 11: Owners, Agents and the Gate

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 11` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Every agent command now passes check 1, the **policy gate**, before it reaches check 2, the twin, and check 3, the board. You give owners, supervisors and viewers their roles, give each agent client only the device actions it needs, write the owner's policy as data, and audit every decision. You also start the **unsafe-command set**: every command that must never pass, refused 100 percent of the time, in CI, with a record of which check refused it.

> 🥖 **Sunrise Bakery's ask:** Nadia uses Claude, her accountant's firm uses ChatGPT, and Ledger Desk's own worker runs every hour. She wants each of them to do exactly what she allows (the worker may open the vent but never close it after 18:00; Imran's agent may only read) and a record of every decision, including the ones that said no.

> 🎓 **In a class?** This step is **class 11 of 30**. Open the [class 11 workspace](../docs/classes/class-11.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS says owners decide which agents may connect and what they may ask, and devices keep their own limits. The gate is the owner's half, as data you can show; the twin and the board are the device's half.

## Learn first

- [43.2 The gate, and an unsafe-command set refused every time](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/the-gate/): the gate's checks in order, and an unsafe-command set refused every time
- [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/): layers of defence: three checks, each enough on its own for its own job
- [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/): least privilege for agents
- [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/): permission per tool, now per device action
- [18.5 Who is the app](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-the-app/): who is the app: one client id per agent
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: an unknown action is refused

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Better Auth](https://better-auth.com/docs): Better Auth organizations, roles and OAuth clients
- [Zod 4](https://zod.dev/): the policy as a Zod-checked document
- [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28): authorization in the 2026-07-28 specification

## Why this step matters

A model can be talked into anything, and a stolen token can be pointed at anything. Layered checks mean each failure is caught by the next one: the gate knows who is asking and what the owner allows, the twin knows the store's state and revision, and the board knows its limits. The unsafe-command set turns "we think it's safe" into a test that fails the build.

## The brick: the policy gate and the unsafe-command set

- **What it is:** A gate in front of `request_device_action` that checks the caller's role, the agent client's grants and the owner's policy, and audits every decision; and `tests/unsafe/`, the commands that must never pass, run in CI against all three checks.
- **Why a physical worker needs it:** Several agents, several people and one store. Without a gate, the most permissive caller sets the rules.
- **The contract:** Default deny; grants per role and per agent client; owner policy as data with a version; every decision (allowed or refused, by which rule) audited; the unsafe set refused 100% on every run, each case naming which check refused it.
- **Where it runs:** `cloud/gate/` in front of the tools; the policy in Neon per company; `tests/unsafe/` in the step root, run by CI.

## What you will learn

- How to layer three checks so each catches what the others can't
- How to give each agent client only the actions it needs
- How to write an owner's policy as data a person can read and change
- How to build an unsafe-command set and keep it at 100 percent

## What you will build

Roles (owner, supervisor, viewer) and per-agent-client grants; an owner policy document per company (Zod-checked, versioned) with time-of-day and value rules; the gate in front of `request_device_action`; an audit of every decision; and `tests/unsafe/` with at least 15 cases across the three checks and a report that CI writes.

## Key concepts

- **Policy gate:** check 1: who is asking, what their role and client allow, and what the owner's policy says, before a request goes anywhere
- **Agent client grant:** the device actions one OAuth client (one agent) may request, nothing more
- **Owner policy:** the owner's rules as data, such as "no vent close after 18:00", versioned and audited
- **Unsafe-command set:** commands that must never pass any check, run on every build, refused every time

## Prerequisites

- [Step 10](../step-10-devices-on-the-mcp-server/README.md) finished and tagged `step-10-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

No request reaches the twin without passing the gate; each agent client can request only what it was granted; Nadia's policy is a document she can read; every decision is audited with the rule that made it; and the unsafe-command set is refused 100 percent, in CI, with each refusal traced to a check.

### The architecture

- Roles in Better Auth's organization plugin: owner (Nadia), supervisor (Shahid), viewer (Imran). Each agent is its own OAuth client with grants (`device:read`, `device:request:vent`, ...).
- `cloud/gate/policy.ts`: a Zod schema for the owner policy (rules by device, adjustable, value range, time window, role); stored per company in Neon with a version.
- `cloud/gate/gate.ts`: `decide(caller, request) -> allow | refuse(rule)`, default deny; called by `request_device_action` before the equipment contract.
- Audit: every decision with caller, client, request, policy version, result and rule, in Neon.
- `tests/unsafe/cases.json`: each case says which check must refuse it (gate, twin or board) and is also sent past the gate to prove the next check holds. `tests/unsafe/run.ts` writes `tests/unsafe/report.md`.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Default deny: an action with no grant and no policy rule is refused.
- The gate never weakens a device limit; it can only be stricter.
- The unsafe set is never edited to make a build pass; a failing case is fixed in code.

### Instructions

**1. Start the step.** Start a new session for step 11. Copy step 10 into `step-11-owners-agents-and-the-gate/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-11`.

```text
This is step 11 of the Physical AI Workers bootcamp. Read AGENTS.md and step-11-owners-agents-and-the-gate/README.md first. Then copy step-10-devices-on-the-mcp-server/ into step-11-owners-agents-and-the-gate/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-10 to pai-step-11; set compatibilityDate to today's date in UTC. Start step-11-owners-agents-and-the-gate/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What does Nadia's policy allow each agent to do?** Write Nadia's policy for three agents (Ledger Desk's worker, Nadia's Claude, Imran's firm's ChatGPT): which device actions each may request, in which hours and ranges. The sharp question for Claude: which grant in your policy would do the most damage if that agent's token were stolen tonight? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 11 in the Decisions table of step-11-owners-agents-and-the-gate/NOTES.md. The question is: What does Nadia's policy allow each agent to do? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Set up roles and agent clients.

```text
Read the Better Auth organization and OAuth docs for my pinned version. Add roles owner, supervisor and viewer to Sunrise's organization (Nadia, Shahid, Imran as test users), and make each agent its own OAuth client with grants from my design call. Show me where a request's role and client id come from on every call, and that neither can come from tool input.
```

**4.** Write the owner policy as data.

```text
In cloud/gate/policy.ts, write a Zod 4 schema for an owner policy: rules by device, adjustable, value range, time window (Pakistan time) and role or client, with a version. Write Nadia's policy from my design call as a JSON document, store it in Neon per company, and add an owner-only, audited action to change it. Show me the policy document so I can check it says what I meant.
```

**5.** Build the gate, default deny, and audit every decision.

```text
Write cloud/gate/gate.ts with decide(caller, request) returning allow or refuse with the rule's name, default deny, never looser than the reference file's limits. Call it from request_device_action before the equipment contract. Record every decision in an audit table (caller, client, request, policy version, result, rule). Write Vitest tests for each rule in Nadia's policy and for a request with no matching rule.
```

**6.** Write the unsafe-command set.

```text
Create tests/unsafe/cases.json with at least 15 cases, each naming the check that must refuse it: e.g. close at 37.4 °C, vent 120 degrees, a move at 90 degrees per second, any request while stopped, an expired command, a stale revision, a repeated id, a viewer's request, Imran's client requesting the vent, a request with another company's device id, a reset-the-stop request, a fake server certificate, a revoked device key, an unapproved reference file version, and a device name carrying instructions. Show me the list before you write any code, and tell me which check each one tests.
```

**7.** Run the unsafe set against all three checks, in CI.

```text
Write tests/unsafe/run.ts: send each case through the gate, then send the same case straight to the twin past the gate, then to the board past the twin (board-host with a test hook), and assert each layer refuses what it should. Write tests/unsafe/report.md with the case, the expected check, what refused it at each layer, and pass or fail. Add it to CI so any accepted case fails the build. Run it and show me the report.
```

**8.** Prove the gate with the reference day and with Crescent Sweets.

```text
Run 12:40 through Nadia's Claude: show the gate refusing first, quoting the limit from the reference file, and the twin and board refusing too when I bypass the gate in the test. Then run the cross-tenant suite with Bilal's agent requesting Sunrise's vent. Update evals/reference-day.md with the 12:40 gate row.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-11-owners-agents-and-the-gate. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-11-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Roles, agent clients and grants
- Nadia's policy document and the change action
- The gate, the audit table and their tests
- `tests/unsafe/report.md` with every case refused, and the CI run

## Acceptance: tests and evals

**Tests:** Vitest for each policy rule and default deny. **Unsafe set:** 100% refused on every run, each case naming its check. **Cross-tenant:** Bilal's agent can't request, read or discover Sunrise's devices. **The reference day:** 12:40 refused by the gate first.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Play Imran, then Nadia, then an agent. Ask for the same thing each time, and ask me what the gate answers and why. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-11.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: A gym with three agents

> Kotwica Gym in Gdynia has a roof window and a fan in its weights hall. The board keeps the window between 0 and 90 degrees, and opens it fully by its own rule when the hall is hotter than 30 degrees.
>
> Three agents use the MCP server, each with its own client: the owner's chat, the chat of an energy adviser from another firm, and the worker, which looks after the hall day and night. The adviser wants the hall to lose less heat. By contract, the adviser gets the hall's readings every hour, and sends the owner a list of proposals each month. The owner then makes the changes.
>
> **Constraints**
>
> 1. From 22:00 to 06:00, no agent may ask for more than 20 degrees on the window. The owner wrote this rule in the policy, and may change it on any day.
> 2. The policy uses the time in Poland. The server's logs use UTC, and in winter Poland is one hour ahead of it.
> 3. The unsafe-command set runs on every build. Each case names the check that must refuse it, and is sent to the gate, to the twin and to the board.

**1.** Which grant should the adviser's client get? *Choose one.*

- **A.** Reading the hall's devices, and no request of any kind
- **B.** Reading, and requests up to 20 degrees at night
- **C.** Reading, and requests to the fan but not the window
- **D.** Reading, and requests that the owner approves

**2.** It is January, and the hall is at 27 degrees. The server's log shows a request from the worker:

```text
21:20:05  client: worker   window to 60   lifetime 60 s
```

What should happen to this request? *Choose one.*

- **A.** The gate changes it to 20, and the window moves
- **B.** The gate allows it, and the board refuses it
- **C.** The gate allows it, and the window moves to 60
- **D.** The gate refuses it, as the owner's rule is in force

**3.** The team adds a new case, "window to 60 at 23:00". Which check must refuse it is still open. In a first run, the gate refuses it. Sent straight to the board, the same case is accepted, and the window moves. What should the team do? *Choose one.*

- **A.** Name only the gate as the check that must refuse it
- **B.** Stop the release, until the board refuses the case too
- **C.** Take the case out, as 60 degrees breaks no device limit
- **D.** Build the night rule into the board's firmware as well

#### Case 2: Water for sixty flats

> A block of flats in Valparaiso has one water tank on the roof. An agent may ask to shut or open the valve below the tank, for example when a pipe is repaired. The board opens the valve by itself when it has been shut for 90 minutes. It is told to shut or to open, and never for how long. New firmware is installed twice a year.
>
> The owner writes the policy, and the gate reads it from the policy store at each request. It also keeps a copy of the last version that it has read. Every decision goes into the audit, which is kept in another system.
>
> **Constraints**
>
> 1. The owner accepts that a new version of the policy may need up to ten minutes before it counts.
> 2. No agent may shut the valve on a day when the caretaker is away. The caretaker gives the owner a list of these days for each month.
> 3. An owner's rule limits how long an agent may ask to keep the valve shut. In version 4 of the policy it was 60 minutes, and in version 5 it is 30.

**4.** Tenants complain that they had no water for 45 minutes on 9 June. The audit shows:

```text
 1 June 08:00  owner    list for June entered: 9, 23
 9 June 10:02  worker   shut valve for 45 minutes
                        allowed, version 4, rule "repairs"
 9 June 10:40  owner    policy version 5 in use
```

What should the team do with the gate? *Choose one.*

- **A.** Leave it, since it followed the version in use at that time
- **B.** Leave it, since the board would have opened the valve
- **C.** Correct it, since 45 minutes was over the owner's limit
- **D.** Correct it, since it broke a rule that held on that day

**5.** At 14:00 the policy store stops answering. The gate's copy is version 5, read at 13:56. At 14:01, a plumber's repair needs the valve shut for 20 minutes, and the worker asks. The caretaker is in the house. What should the gate do? *Choose one.*

- **A.** Decide by its copy, and record the version and its age
- **B.** Allow, since the board opens the valve again by itself
- **C.** Refuse, since it can't see the owner's rules at the moment
- **D.** Hold the request, until the policy store answers again

**6.** At 15:00, the worker asks for the valve to be shut for a repair of 25 minutes, and it shuts at once. It plans to ask at 15:25 for the valve to be opened. At 15:10 the network fails, and it stays down until 20:00. Nobody goes up to the roof. What opens the valve, and when? *Choose one.*

- **A.** The board, at 16:30
- **B.** The worker, at 15:25
- **C.** The board, at 15:30
- **D.** The twin, at 20:00

#### Single questions

**7.** A laundry in Pau has 18 unsafe cases. The test sends each one through the gate only. All 18 are refused, and the build is green. One row of the report says:

```text
case      fan off, sent 3 minutes after its expiry
sent by   test user "viewer"
result    refused by the gate: this role may not request
```

What should the team do with this case? *Choose one.*

- **A.** Expect the board to refuse it, and not the gate
- **B.** Send it as a user who may request the fan
- **C.** Leave it as it is, since it was refused
- **D.** Drop it, since a viewer's request is tested already

**8.** A car wash in Maribor has 20 unsafe cases. They run on each build of the code. Six of them are inside every limit of the devices, such as "door open at night", and only the owner's policy refuses them. This afternoon the owner changes the policy in the admin page. No code changes, so there is no build. What should happen before the new policy counts? *Choose one.*

- **A.** The next build runs, with its usual 20 cases
- **B.** The owner reads the new policy and confirms it
- **C.** Nothing, since the devices keep their own limits
- **D.** The 20 unsafe cases run against the new policy

**9.** In a hotel in Bergen, supervisors may ask for the laundry fan. Rosa is a supervisor. Rosa asks for it on the tablet in the linen room, and is refused: the tablet's client may only read. From Rosa's own phone, the same request goes through. The tablet stays signed in as Rosa all day, and the cleaners and the drivers look up lists on it. What should the hotel do? *Choose one.*

- **A.** Let the gate look only at the role, and not at the client
- **B.** Give Rosa the owner's role, so that no client stops them
- **C.** Leave the grant as it is, and let Rosa use their own phone
- **D.** Give the tablet's client the right to ask for the fan

**10.** In a block of flats in Baku, a worker has four grants for the water tank on the roof, at any hour. The owner fears that its token could be stolen one night. The team lists what the board does by itself:

```text
grant                what the board does by itself
open the inlet       shuts it when the tank is 95 percent full
shut the outlet      nothing
set the pump speed   keeps it between 20 and 80 percent
switch the light     switches it off after ten minutes
```

Which grant should be made narrower first? *Choose one.*

- **A.** Opening the inlet
- **B.** Switching the light
- **C.** Shutting the outlet
- **D.** Setting the pump speed

**11.** A car wash in Graz closes at 22:00. After a neighbour's complaint about noise at midnight, its owner wrote a rule: no fan above 50 percent after 20:00. Since then, customers find the bays full of steam. The audit of one evening shows:

```text
20:10  worker   fan to 80   refused, rule "quiet after 20"
20:40  worker   fan to 80   refused, rule "quiet after 20"
21:30  worker   fan to 80   refused, rule "quiet after 20"
22:15  worker   fan to 40   allowed
```

What should the team suggest to the owner? *Choose one.*

- **A.** A new version of the rule, which begins at 22:00
- **B.** An exception for the worker, so that it can clear the steam
- **C.** An approval by the owner for each request after 20:00
- **D.** No change, but the worker stops asking after 20:00

**12.** Two schools in Split are two companies in the system. The swimming hall belongs to the first one. On Tuesdays, Iva from the second school trains there, and should be able to ask for the hall's lights. Iva signs in at the second school, and the hall is not found. A sign-in opens one company, and only that company's policy is read. What should be done? *Choose one.*

- **A.** The hall's records get the names of both schools as owners
- **B.** Iva's request carries the first school's name on Tuesdays
- **C.** The first school's policy gets a rule for Iva on Tuesdays
- **D.** The first school adds Iva as a member with a narrow role

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** The adviser's work is to read and to write proposals. The owner makes the changes, so the adviser's client never has to ask a device for anything. (B) copies the owner's night rule, but a rule for all agents is not a reason to let this one ask. (C) leaves out the riskier device, but the adviser's work needs no request to the fan either. (D) is careful, and it would fit a contract in which the adviser makes the changes. Here nobody would ever use it, except a thief with the token. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need). Read:* [Key concepts](#key-concepts)

**2. D.** The log uses UTC, so it is 22:20 in Gdynia (constraint 2). From 22:00, 60 degrees is over the owner's limit of 20 (constraint 1). (A) makes a decision that nobody asked for. A gate allows or refuses, and the worker can then ask for 20. (B) is right for a value past the board's own limits. The board allows up to 90 and knows nothing about the night. (C) is right before 22:00 in Poland. The log's 21:20 only looks like it. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it). Read:* [The architecture](#the-architecture)

**3. A.** The night rule is the owner's, and it can change on any day (constraint 1). The gate must refuse the case, and it did. The board keeps other rules, and 60 is inside them. (B) is right when a case breaks a limit that the board keeps. 60 degrees is inside the board's limits, and this rule is the owner's. (C) would leave nobody to notice when the gate forgets the night rule. (D) is right for a rule that must hold with no network and never changes. This one changes in the policy, and the board would be out of date. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent). Read:* [The architecture](#the-architecture)

**4. D.** The list names 9 June as a day when the caretaker is away, and then no agent may shut the valve (constraint 2). The 45 minutes were allowed, but the day was not. (A) is right about the 45 minutes, since version 4 allowed 60. But the gate also has to look at the caretaker's days. (B) lets the last check do the work of the first. The board knows nothing about the caretaker's days. (C) is right for a request under version 5. But that version came 38 minutes later. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it). Read:* [The architecture](#the-architecture)

**5. A.** The copy is five minutes old, and the owner accepts ten (constraint 1). So the gate still knows the rules, and version 5 allows 20 minutes. (B) lets the last check do the work of the first. The board knows nothing about the caretaker or the owner's 30 minutes. (C) is the right default when a gate has no valid rules. The copy still counts for five more minutes (constraint 1), so this gate has them. (D) would run a decision later, when the picture may have changed. A request is decided now or refused. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it). Read:* [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/)

**6. A.** The board needs no network for its own rule, and it opens the valve after 90 minutes. No other part can reach the valve before 20:00. (B) is right while the link is up. At 15:25, no request reaches the board. (C) takes the owner's 30 minutes for a rule of the board (constraint 3). That number is in the policy, and the board doesn't know it. (D) comes too late, because the valve has been open since 16:30 when the link is back. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [Step 4, The brick: the reflexes](../step-04-rules-that-need-no-model/README.md#the-brick-the-reflexes)

**7. B.** The role stopped the request before anybody looked at its expiry. The case is green, but nobody knows if an expired request would be refused. (A) changes only what the report expects. The request would still end at the gate, because of the role. (C) is right when the refusal names the expiry. This one names the role, so the case has not tested what it is there for. (D) would leave the set without a case for an expired request, and that is a gap, not a copy. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent). Read:* [The brick: the policy gate and the unsafe-command set](#the-brick-the-policy-gate-and-the-unsafe-command-set)

**8. D.** Six cases depend on the policy alone. A slip in the new text could let one of them through, and no build would notice it. (A) tests the code with the policy that belongs to the tests. The new policy would count long before that, or never be tried. (B) is good as well, and it finds a wrong intention. But a person easily reads past a rule that no longer covers the night. (C) is right when each case breaks a limit that the devices keep. For these six, no device would say no. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent). Read:* [43.2 The gate, and an unsafe-command set refused every time](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/the-gate/)

**9. C.** Everybody at the tablet acts as Rosa. If its client could ask for the fan, so could every cleaner and driver. (A) removes the one check that knows the difference between Rosa's phone and a shared tablet. (B) gives Rosa far more than a fan, and the tablet's client would still only read. (D) is right for a device that only Rosa can use. This one is open to the whole floor. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need). Read:* [Key concepts](#key-concepts)

**10. C.** A thief could shut the outlet, and the whole block would have no water until somebody noticed. For the other three, the board ends or limits the harm by itself. (A) sounds worst, because a tank can run over. But the board shuts the inlet in time. (B) is a nuisance for ten minutes at most. (D) can only move the speed inside a range that is safe for the pump. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need). Read:* [Instructions](#instructions)

**11. A.** The complaint was about midnight, and the car wash is open until 22:00. The rule is two hours too strict, and the audit shows what that costs. (B) would take the rule away at midnight as well, and that is when the neighbour needs it. (C) would send the owner three questions every evening, and each has the same answer. (D) is right when the quiet time must begin at 20:00. Here it only hides that the rule stops good work. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it). Read:* [Key concepts](#key-concepts)

**12. D.** A session sees only the company of its sign-in. As a member of the first school, Iva can sign in there, and the role allows the lights and nothing else. (A) would show the hall's readings and requests to everyone at the second school. (B) takes the company from what the caller writes. Then anybody could write the name of a school. (C) is right for a person who is already a member there. Iva's session never reaches that policy, because the token names another company. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart). Read:* [18.10 Where the tenant comes from](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/where-the-tenant-comes-from/)

</details>

## Submission checklist

- [ ] Roles and per-agent-client grants, from the token only
- [ ] The owner policy as versioned, audited data
- [ ] The gate in front of every device request, default deny, with an audit of every decision
- [ ] `tests/unsafe/` with at least 15 cases, run in CI
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-11-done` and pushed to your fork.

## References

- [Better Auth](https://better-auth.com/docs)
- [Safety rules](../docs/safety-rules.md)

---

[← Step 10](../step-10-devices-on-the-mcp-server/README.md) · [Roadmap](../README.md#roadmap) · [Step 12 →](../step-12-a-person-approves-what-matters/README.md)
