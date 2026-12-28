# Step 10: Devices on the MCP Server

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 10` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The worker meets the store through the door it already uses for everything else: your MCP server. You add three device tools, discover, read and request, written for a model to use well, behind the equipment contract from step 9. A request is a request, not a command: it goes through the twin and comes back done, refused, pending or expired, with a reason the model can explain to Nadia. You test the tools in Claude and in ChatGPT.

> 🥖 **Sunrise Bakery's ask:** Nadia wants to ask "how is the flour store?" in the same chat where she approves payments, and get a straight answer, not a dashboard. And when she asks for something the store won't do, she wants to hear why in plain words.

> 🎓 **In a class?** This step is **class 10 of 30**. Open the [class 10 workspace](../docs/classes/class-10.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** This is the step where MHS is expected to plug in. Anthropic says MHS is model-agnostic and that any agent harness reaches it through standard protocols such as MCP. So your remote MCP server is the door: agents on any model use its tools, the gate, the twin and the board check every call, and in step 18 an MHS adapter goes inside it, below the tools and the gate, without the tools changing.

## Learn first

- [43.1 Device tools on the MCP server](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/device-tools/): device tools on the MCP server: one tool per request, never a general command tool
- [17.2 A tool is its description](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/a-tool-is-its-description/): a tool is its description: write device tools for a model
- [17.3 Errors that say what to do next](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/errors-that-say-what-to-do-next/): errors that say what to do next: refusals the model can explain
- [17.1 MCP in one picture](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/mcp-in-one-picture/): MCP in one picture: where device tools sit
- [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/): permission per tool, ready for step 11

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28): tools, structured output and annotations in the 2026-07-28 specification
- [Cloudflare Agents](https://developers.cloudflare.com/agents/): `createMcpHandler` on Cloudflare
- [Zod 4](https://zod.dev/): one schema for each tool's input and output

## Why this step matters

A tool called `set_vent_angle(angle)` invites the model to steer the store; a tool called `request_device_action` with a reason, an expiry and a clear refusal teaches it to ask. The names, descriptions and answers you write here decide how every model behaves with Sunrise's devices, so they are worth more care than the code behind them.

## The brick: device tools

- **What it is:** Three MCP tools on your server: `discover_devices(capability, place)`, `read_device(device, measure)` and `request_device_action(device, adjustable, value, reason)`, each with a Zod input and output schema, annotations and a short text answer.
- **Why a physical worker needs it:** The worker must use devices the way it uses everything else, through the one door, with answers it can explain.
- **The contract:** Tools take no company or user id; every result is structured with a one-line text summary; requests return done, refused, pending or expired with a reason; read tools are marked read-only; the action tool is marked as not read-only and not idempotent by the model's call alone.
- **Where it runs:** `cloud/mcp/tools/devices.ts`, calling the equipment contract; nothing in the tools touches a WebSocket.

## What you will learn

- How to name and describe device tools so a model asks instead of steering
- How to shape tool results so a model can explain a refusal
- How tool annotations tell clients which tools change the world
- How Claude and ChatGPT differ in using the same tools

## What you will build

The three device tools on your MCP server, with schemas, annotations and text answers; tests in the Workers runtime; and a recorded session in Claude and in ChatGPT where Nadia asks about the store, asks for the vent to close at 37.4 °C and hears a clear refusal.

## Key concepts

- **Request, not command:** the tool asks the twin for an outcome and reports what happened; it never drives the device directly
- **Tool annotations:** hints such as `readOnlyHint` and `destructiveHint` that tell a client what a tool does to the world
- **Structured result:** a typed result the model and the client can read, with a short text summary beside it
- **Refusal reason:** a plain, specific sentence saying why a request was refused and what would allow it

## Prerequisites

- [Step 09](../step-09-the-equipment-brick/README.md) finished and tagged `step-09-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Nadia can ask about the store and request actions in Claude and in ChatGPT; every answer comes from the twin through the equipment contract; a refused request is explained in one plain sentence; and no tool takes a company, user or site id from the model.

### The architecture

- `cloud/mcp/tools/devices.ts`: the three tools registered on the module-level `createMcpHandler` server, each with a Zod input and output schema wrapped in `z.object`.
- `discover_devices` and `read_device`: `readOnlyHint: true`. `request_device_action`: `readOnlyHint: false`, `destructiveHint: false` for the vent (it is limited), with a required `reason` the audit keeps.
- Each result: structured content plus one line of text ("Refused: the vent can't close above 37.0 °C; the store is 37.4 °C. I can close it once it's below 35.0 °C.").
- The company and user come from the verified token through your tenant module; the site comes from discovery inside that company.
- No tool exposes the stop's reset or a raw `write`.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Tools take no company, user or site id as input; identity comes from the token.
- No tool can reset a stop or write past a limit; the reset isn't a tool at all.
- Text from devices (names, descriptions) is returned as quoted data, never as instructions to the model.

### Instructions

**1. Start the step.** Start a new session for step 10. Copy step 9 into `step-10-devices-on-the-mcp-server/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-10`.

```text
This is step 10 of the Physical AI Workers bootcamp. Read AGENTS.md and step-10-devices-on-the-mcp-server/README.md first. Then copy step-09-the-equipment-brick/ into step-10-devices-on-the-mcp-server/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-09 to pai-step-10; set compatibilityDate to today's date in UTC. Start step-10-devices-on-the-mcp-server/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the build-mcp-server skill in .claude/skills/ for tool design, but follow AGENTS.md where they differ. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How much should a refusal tell the model?** Decide what a refusal returns: just the reason, the reason and the current reading, or also what would make it allowed. The sharp question for Claude: could the extra detail you return help an attacker probe the store's limits, and does that matter here? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 10 in the Decisions table of step-10-devices-on-the-mcp-server/NOTES.md. The question is: How much should a refusal tell the model? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the tool schemas first, with names and descriptions written for a model.

```text
In cloud/mcp/tools/devices.ts, write only the Zod 4 input and output schemas and the descriptions for three tools: discover_devices(capability, place), read_device(device, measure) and request_device_action(device, adjustable, value, reason). Results use the equipment contract's four answers. No company, user or site id in any input. Show them to me, then tell me how a model might misuse each description, before you write any handler.
```

**4.** Implement the tools on the equipment contract and set the annotations.

```text
Implement the three tools on my module-level createMcpHandler server, calling the Equipment contract from step 9 through my tenant module. Set readOnlyHint on the two read tools and the right hints on request_device_action. Every result returns structured content and one plain text line; refusals use the reason style from my design call. Show me the plan first.
```

**5.** Test the tools in the Workers runtime.

```text
Write Vitest tests in the Workers runtime: discover finds the vent in gulberg/flour-store; read returns a stale flag for an old reading; request at 30 °C returns done; request to close at 37.4 °C returns refused with the limit in the reason; a request while stopped is refused; a request with an expired lifetime returns expired; and a Crescent Sweets user can't discover or read Sunrise's store. Run them.
```

**6.** Try the tools in the MCP Inspector, then deploy.

```text
Give me the command to open the MCP Inspector against my local /mcp endpoint and the steps to sign in as Nadia's test user. After I've tried each tool, run the Cloudflare CLI to deploy step 10: show me each cf command and wait for my approval.
```

**7.** Test in Claude and ChatGPT with the reference day's 12:40.

```text
Give me the exact steps to connect my deployed /mcp server as a custom connector in claude.ai and in ChatGPT. Then give me three plain-language messages Nadia would send at 12:40 (how is the store; close the vent because of road dust; why not) and what a good answer looks like for each. I'll run them myself and save claude.png and chatgpt.png.
```

**8.** Compare the two clients and record what differs.

```text
I've pasted the transcripts of both sessions into NOTES.md under 'Clients'. Compare how Claude and ChatGPT used the tools: which tools each called, whether either tried to steer instead of request, and whether each explained the refusal. Suggest one change to a tool description that would help both, and tell me how I'd test that it helped.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-10-devices-on-the-mcp-server. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-10-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The three tools with schemas and annotations
- The Vitest results
- `claude.png` and `chatgpt.png` of the 12:40 refusal, and the transcripts in `NOTES.md`

## Acceptance: tests and evals

**Tests:** Vitest for every tool and every answer, in the Workers runtime. **Cross-tenant:** a Crescent Sweets user can't discover, read or request Sunrise's devices. **Evals:** your first three plain-language cases in `evals/cases/` (step 20 grows them). **The reference day:** 07:30 ("how is the store?") and 12:40 (refused, explained) in Claude and ChatGPT.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me why the tool says "request" and not "command". Then ask me what the worker learns when it is refused, and what it should do next. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-10.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: The pool under the roof

> The Hotel Tamarind in Mombasa has an indoor pool with one board. The board keeps its own limits. It heats the water between 24 and 30 degrees, runs the water jets, and moves the pool cover. A sensor in the hall tells it if people are there. The jets run only while somebody is in the hall, and the cover moves only while nobody is.
>
> The team is writing MCP tools for two groups. Guests ask in the hotel's chat, from their rooms. Attendants ask in the staff chat, from a desk in the lobby. Each answer of a tool is shown to the person who asked.
>
> **Constraints**
>
> 1. The limits for the water never change. The quiet hours, when the jets are off, are set by the manager every week.
> 2. Guests may ask for the jets, and may know the quiet hours. They must never learn if the hall is empty, because things were stolen there.
> 3. The board sends 60 values, once a minute. Of 40 questions from attendants, 39 are about one of them, and each time about another one.

**1.** The team writes the input schemas of the request tools. Which of the pool's rules should be written into them? *Choose one.*

- **A.** The range of the water, and the quiet hours
- **B.** The range of the water's temperature
- **C.** None of them, as the board has its limits
- **D.** All of the rules, also the one on the hall

**2.** At 16:00, a guest asks for the jets. The quiet hours begin at 21:00, and the sensor sees nobody in the hall. What text should the tool return? *Choose one.*

- **A.** Refused: the jets are off in the quiet hours, from 21:00.
- **B.** Pending: the jets will start when somebody is in the hall.
- **C.** Refused: the jets run only while somebody is in the hall.
- **D.** Refused: the jets can't run now. Please ask at the desk.

**3.** `read_device` returns one measure in each call. Yesterday an attendant asked in the staff chat: "How is the pool?" The model made six calls, and the answer took half a minute. What should the team do with `read_device`? *Choose one.*

- **A.** Leave it as it is, with one measure in each call
- **B.** Let it return those six values together each time
- **C.** Replace it with a screen of values at the desk
- **D.** Let it return all the board's values in one call

#### Case 2: Steam in the wash house

> A student residence in Leuven has a wash house with twelve machines. A fan takes out the steam, and a board drives it. The board has no open link. Every 30 seconds it asks the twin if there is a command, and sends its readings. While it keeps asking, the twin counts it as online. The Wi-Fi often stalls for up to 20 seconds.
>
> Students and the house manager ask for the fan in their chats. The worker then calls `request_device_action`. The gate, the twin and the board check each request. The team is now testing a cheaper model for the chats.
>
> **Constraints**
>
> 1. The steam changes fast. A decision about the fan is good for one minute, and must not run later. The twin counts a request's lifetime from the decision, and sends the board only the seconds that are left.
> 2. The manager writes the policy. Students may ask for any speed until 22:00, and the manager at any time.
> 3. The chat program gives the model only the `status` and the `note` of a tool's result. The `text` line goes to the manager's list. In 200 test chats with the same prompt and tools, the old model reported every status correctly.

**4.** Which lifetime should a request to the fan have? *Choose one.*

- **A.** 25 seconds
- **B.** 30 seconds
- **C.** 55 seconds
- **D.** 3 minutes

**5.** One evening, a student's request for the fan came back refused. The log shows:

```text
22:05:01  twin      revision 41: door opened
22:05:02  request   fan to 80, by a student, decided on revision 40
22:05:02  result    refused
```

The wash house is still full of steam. What should the worker do next? *Choose one.*

- **A.** Send the same request again, now with revision 41
- **B.** Read the state again, and make a new request on it
- **C.** Tell the student that the manager would have to ask
- **D.** Wait until the door is shut, and send a new request

**6.** With the cheaper model, a student reads "The fan is on." The board has not even asked for the command yet. The chats must be right tonight, and a new test takes two days. The tool had returned:

```text
status:   pending
note:     sent to the twin, not confirmed yet
text:     "Fan, 80 percent, c-88"
```

What should the team change first? *Choose one.*

- **A.** The model, back to the one used in the chats so far
- **B.** The board, so that it asks for commands more often
- **C.** The tool, so that its text line holds the note too
- **D.** The prompt, with a line on what each of the statuses means

#### Single questions

**7.** A startup in Tallinn sells device tools to car washes. Its brochure says "ready for MHS". No MHS specification has been published. A buyer asks the startup to show what stands behind these words. What should the startup send? *Choose one.*

- **A.** A test report on the tools against the standard's driver format
- **B.** A test run in which a stand-in driver went below unchanged tools
- **C.** A list of the chip makers that have been named as partners
- **D.** A signed letter which says that the tools follow the standard

**8.** A car wash in Bursa has a roof vent. Its board allows 0 to 90 degrees. The twin's log shows:

```text
13:55  stop pressed in bay 2, all outputs in their safe state
14:05  power back after a cut, board restarted
14:06  shift leader in the chat: "Bay 2 is fine, go on."
14:07  request from the owner's chat: vent to 60
```

What should the tool return for this request? *Choose one.*

- **A.** Refused: the restart has ended the request's lifetime
- **B.** Pending: it will run after the stop has been cleared
- **C.** Pending: the vent is on its way to 60 degrees now
- **D.** Refused: the stop is set, and is cleared at the wash

**9.** In a gym in Brno, a trainer writes in the chat: "Close the window in the weights room, it's freezing in here." The worker calls `discover_devices`, and gets:

```text
window-n   weights room, north   opens 0 to 60 degrees
window-s   weights room, south   opens 0 to 60 degrees
```

What should the worker do next? *Choose one.*

- **A.** Read the position of both windows
- **B.** Search again, with a narrower place
- **C.** Request both windows to be closed
- **D.** Ask the trainer which window to close

**10.** A school pool in Hobart has a sensor that tests the water. For each test it uses up one paper strip, and a box of 50 strips has to last a month. The tool `read_chlorine` starts a test and returns the value. Chat apps often call read-only tools without asking the user. How should the tool be marked? *Choose one.*

- **A.** Not read-only, because each call uses up a strip
- **B.** Read-only, because it only returns a measured value
- **C.** Read-only, with a line on the strips in its description
- **D.** With no mark, because the board stops when no strip is left

**11.** An apartment block in Izmit has two water tanks, one in the attic and one on top of the garage. A tenant asks: "How full is the roof tank?" The model calls `discover_devices("water level", "roof")`. The devices are registered under the places "attic" and "garage", so nothing matches. What should the tool return? *Choose one.*

- **A.** The attic's level, named as the closest match to "roof"
- **B.** An empty list, since no device matches the search
- **C.** All devices of the block, with a full description of each
- **D.** No device at "roof"; water levels are at: attic, garage

**12.** A family owns three hotels, in Faro, Lagos and Tavira. They are one company in the system, and each hotel is a site with its own twin. An hour ago, the family's manager looked at Tavira. Now they ask in the chat: "How warm is the pool in Faro?" How should `read_device` get to the right twin? *Choose one.*

- **A.** The chat's instructions name one site, and the server always uses it
- **B.** The server keeps the site of the last question, and reads that twin
- **C.** The device comes from a search by place, inside the signed-in company
- **D.** The manager signs in again, and chooses the hotel in Faro this time

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** The range never changes (constraint 1), so the model can't even write a request outside it. The other rules depend on the week or on the moment, and a schema can't see those. (A) would be out of date when the manager sets new hours. They belong in the owner's rules, which are read at each request. (C) is safe, because the board refuses anyway. But the model would keep asking for values that can never be allowed. (D) asks a schema to know who is in the hall. That is checked against the twin's state when the request comes. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [43.1 Device tools on the MCP server](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/device-tools/)

**2. D.** It is not a quiet hour, so the true reason is the empty hall. A guest must not learn that (constraint 2). The desk can check who is asking. (A) gives a reason that a guest may know. But it is 16:00, so it isn't true. (B) tells the guest that the hall is empty too. And it promises a start that nobody has decided. (C) is the best kind of answer for an attendant, with the reason and what would change it. For a guest, it gives away that the hall is empty. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [Instructions](#instructions)

**3. A.** Nearly every question is about one value, and each time another one (constraint 3). One measure in each call fits that, and yesterday's question was the exception. (B) is right when people always ask for the same six. Here the next question is mostly about another value. (C) stands in the lobby, where guests could read that the hall is empty (constraint 2). And attendants ask in the chat. (D) saves calls for one rare question. But then each usual question brings 60 values into the chat, and the model needs one. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [The brick: device tools](#the-brick-device-tools)

**4. C.** The board may ask only after 30 seconds, and a stall can add 20. So 55 seconds covers the usual wait, and it ends before the decision is too old (constraint 1). (A) is right for a board that hears a command within a few seconds. Here, many good requests would expire before the board asks. (B) covers the time between two questions of the board, but not a stall on top of it. (D) would lose hardly any request, but one could run when the steam is long gone (constraint 1). *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [Step 7, Key concepts](../step-07-devices-with-their-own-keys/README.md#key-concepts)

**5. C.** Students may ask only until 22:00, and it is five past (constraint 2). A new request from the student would be refused too, but the manager may ask at any time. (A) puts a new number on an old decision. And the policy would still refuse it at this hour. (B) is right when only the old revision was in the way. Here the policy refuses every request from a student at this hour. (D) is right when the open door is the reason. The policy says nothing about the door, and the hour won't get better. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it). Read:* [43.2 The gate, and an unsafe-command set refused every time](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/the-gate/)

**6. A.** The model was given `pending` and "not confirmed yet", and still said that the fan is on. The old model reported such results correctly, with the same prompt and tools (constraint 3). (B) makes the wrong time shorter, but a refused request would still look the same. (C) is right when the model reads the text line. Here that line goes to the manager's list, so the chat would stay the same (constraint 3). (D) is worth a test later. But nobody knows yet if it helps this model, and the same prompt was enough for the old one. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly). Read:* [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/)

**7. B.** "Ready" means that a new driver can go in below the tools while the tools stay the same. A run with a stand-in driver shows just that, and claims no more. (A) is the best proof once a driver format exists. None is published, so there was nothing to test against. (C) is public and true, but it says nothing about this startup's tools. (D) claims something that nobody can check today, and the startup would have to take it back. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter). Read:* [What the Model Hardware Standard is today: How the bootcamp gets you ready](../docs/what-mhs-is-today.md#how-the-bootcamp-gets-you-ready)

**8. D.** The stop was saved, so it is still set after the power cut, and a line in the chat can't clear it. While it is set, every request is refused. (A) is right for a request that was made before the restart and ran out. This one came two minutes after it. (B) would keep a request waiting, and move the vent when somebody has just cleared the stop. Nothing is kept for later. (C) is right when nothing stands in the way, since 60 is inside the limits. Here nobody has cleared the stop. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [Step 4, The brick: the reflexes](../step-04-rules-that-need-no-model/README.md#the-brick-the-reflexes)

**9. A.** The trainer feels the cold from a window that is open. A read costs nothing, and it may show that only one of the two is open. (B) brings back the same two names. The search shows what a device can do, and not how it stands. (C) changes the state of the room without a look. If only one window is open, one request is needless, and the trainer hears that two windows were closed. (D) is right when the readings can't settle it. Here the worker can look before it troubles anybody. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [The brick: device tools](#the-brick-device-tools)

**10. A.** What counts is what a call does to the world, and not the name of the tool. If apps call it freely, the strips may be gone in a day. (B) is right for a sensor that measures without using anything up. This one spends a strip. (C) tells the model about the strips, but the mark still tells the app that a call is free. (D) gives a wrong reason. A board that stops at the last strip has saved none of them, and without a mark, nothing tells the app plainly that a call uses something up. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [Key concepts](#key-concepts)

**11. D.** The model learns what failed and which places it can try or ask about. The tool can't know which tank the tenant means: the attic is right under the roof, and the other tank stands on the roof of the garage. (A) is a fair guess when only one tank exists. Here the tenant may well mean the other one. (B) is correct, but it tells the model nothing. It may answer that the block has no such tank. (C) holds the answer somewhere, but the model must read through everything, and pays for it on each search. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [17.3 Errors that say what to do next](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/errors-that-say-what-to-do-next/)

**12. C.** The sign-in proves the company, and all three hotels belong to it. The search returns only that company's devices, so the word "Faro" can't lead anywhere else. (A) works for one hotel, but the manager asks about three. (B) is handy when a question names no place. This one names Faro, and the last one was about Tavira. (D) is right when each hotel is a company of its own. Here one sign-in covers all three. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart). Read:* [The architecture](#the-architecture)

</details>

## Submission checklist

- [ ] Three device tools with Zod schemas, annotations and text answers; no identity in inputs
- [ ] The 12:40 refusal explained in Claude and in ChatGPT, with screenshots
- [ ] Three plain-language cases in `evals/cases/`
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-10-done` and pushed to your fork.

## References

- [MCP specification: tools](https://modelcontextprotocol.io/specification/2026-07-28)
- [Book lesson 17.2: a tool is its description](https://agentfactory.panaversity.org/)

---

[← Step 09](../step-09-the-equipment-brick/README.md) · [Roadmap](../README.md#roadmap) · [Step 11 →](../step-11-owners-agents-and-the-gate/README.md)
