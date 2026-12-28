# Step 16: The Store in the Chat and the Books

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 16` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The store gets a face and a ledger. An MCP App shows the store live in the chat (readings, the vent, the latch, pending approvals) with a text answer behind every screen. Stock at risk and spoilage go to Imran's review in the books. And Sunrise's second site, the Johar Town cold room, joins with its own board, twin and reference file, without new cloud code.

> 🥖 **Sunrise Bakery's ask:** Nadia wants to glance at both sites in the chat and approve what's waiting with one tap. Imran wants spoiled flour to reach the books only after he has reviewed it. And the Johar Town cold room opens next month.

> 🎓 **In a class?** This step is **class 16 of 30**. Open the [class 16 workspace](../docs/classes/class-16.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** A device that describes itself should join a site without new code. The Johar Town cold room is the test: a new reference file, approved by a person, and the same tools.

## Learn first

- [43.4 Standing duties over a physical site](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/standing-duties-over-a-site/): stock at risk: what the worker does on its own, and who is told
- [20.2 When a screen beats text](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/when-a-screen-beats-text/): when a screen beats text: a store's state at a glance
- [20.3 How an MCP App works](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/how-an-mcp-app-works/): how an MCP App works
- [20.9 A text answer behind every screen](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/a-text-answer-behind-every-screen/): a text answer behind every screen
- [20.4 Who a click acts as](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/): who a click acts as: approvals from the App
- [20.5 Hidden is not protected](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/hidden-is-not-protected/): hidden is not protected

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview): MCP Apps
- [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation): approvals from the App still go through elicitation's checks
- [Neon docs](https://neon.com/docs): the books: stock at risk and write-offs

## Why this step matters

Numbers in a chat are fine for one store; two sites, a vent, a latch and three pending approvals need a screen. But a screen is also a new way in: a button in an App must act as the person who clicked it, through the same gate, and a hidden control is not a protected one. And the second site is where the self-description of step 8 pays off.

## The brick: the store view and the books

- **What it is:** An MCP App (`ui://store-view`) showing each site's readings, actuators, latch and pending approvals, with a text answer behind it; stock-at-risk and spoilage records with Imran's review; the Johar Town cold room as a second site.
- **Why a physical worker needs it:** People manage physical operations at a glance and act from where they look; accountants need physical losses in the books, reviewed.
- **The contract:** Every screen has a text answer behind it; every button calls a tool as the signed-in person, through the gate; nothing is shown that the person's role can't see; a write-off needs Imran's approval; a new site joins through an approved reference file.
- **Where it runs:** The App in `cloud/apps/store-view/`; records in Neon; the cold room's board on the laptop board as a second device.

## What you will learn

- When a screen beats text, and how to keep a text answer behind it
- How an App's button acts as the person who clicked, through the gate
- How physical losses reach the books with a person's review
- How a self-describing device joins a second site without new code

## What you will build

The `store-view` MCP App (React, self-contained `ui://` resource) with live readings for both sites, actuator states, the latch, and pending approvals with approve and decline; a text summary tool returning the same facts; stock at risk and spoilage in the books with Imran's review and an approval for any write-off; and the Johar Town cold room (temperature 2 to 8 °C, a door sensor, a fan) running on a second laptop board with its own key, twin and reference file.

## Key concepts

- **MCP App:** an interactive view a tool returns, shown inside the chat by clients that support it
- **Text answer behind a screen:** the same facts as plain text, for clients without Apps and for the model
- **Spoilage:** stock lost to conditions, recorded with its evidence and written off only after review
- **Second site:** another place with its own board, twin and reference file, in the same company

## Prerequisites

- [Step 15](../step-15-edge-intelligence-and-failure/README.md) finished and tagged `step-15-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Nadia sees both sites and approves from the chat, in Claude with the App and in ChatGPT with text; every button acts as her through the gate; Imran reviews stock at risk before any write-off; and Johar Town joined with an approved reference file and no new tool code.

### The architecture

- `cloud/apps/store-view/`: a React widget bundled into one `ui://store-view` resource; data from the device tools; small payloads.
- `store_summary`: a read-only tool returning the same facts as text and structured content.
- Buttons call `approve_request` or `decline_request` through the host, acting as the signed-in user; the server checks role, binding and revision as in step 12.
- The view shows only what the caller's role may see; a viewer sees no approve button, and the server refuses it anyway.
- Books: `stock_at_risk` and `spoilage` records with evidence (readings), status, and Imran's review; a write-off is an approval for Imran.
- Johar Town: a second laptop board profile (cold room: 2 to 8 °C, door, fan), its own key, twin (`site:<orgId>:johar-town`) and reference file, approved by Nadia.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Every button goes through the gate as the person who clicked; a hidden control is never the protection.
- Every screen has a text answer behind it with the same facts.
- No write-off without Imran's approval.

### Instructions

**1. Start the step.** Start a new session for step 16. Copy step 15 into `step-16-the-store-in-the-chat-and-the-books/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-16`.

```text
This is step 16 of the Physical AI Workers bootcamp. Read AGENTS.md and step-16-the-store-in-the-chat-and-the-books/README.md first. Then copy step-15-edge-intelligence-and-failure/ into step-16-the-store-in-the-chat-and-the-books/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-15 to pai-step-16; set compatibilityDate to today's date in UTC. Start step-16-the-store-in-the-chat-and-the-books/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the build-mcp-app skill in .claude/skills/ and the MCP Apps overview. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What does the store view show at a glance, and what needs a click?** Decide what is on the first screen (both sites' temperature, the latch, pending approvals?) and what is one click away (history, readings, the cold room's door). The sharp question for Claude: what does a viewer like Imran see, and could anything on screen tempt someone to approve without reading? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 16 in the Decisions table of step-16-the-store-in-the-chat-and-the-books/NOTES.md. The question is: What does the store view show at a glance, and what needs a click? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Build the text answer first.

```text
Write a read-only store_summary tool that returns, for every site in the caller's company: the latest readings with times, actuator states, the latch, and pending approvals with what each binds to, as structured content and a short text. Write Vitest tests, including a viewer's summary and a Crescent user seeing nothing of Sunrise.
```

**4.** Build the store view App on the same facts.

```text
Read the build-mcp-app skill and the MCP Apps overview. Build cloud/apps/store-view/ as a React widget bundled into a self-contained ui://store-view resource, fed by store_summary, following my design call for what's on the first screen. Respect host theming and keep the payload small. Show me the plan, then the bundle size.
```

**5.** Make approvals from the App act as the person who clicked.

```text
Add approve and decline buttons for pending approvals that call approve_request and decline_request through the host as the signed-in user. The server re-checks role, binding, revision and expiry as in step 12. Write tests: Nadia approves from the App; Imran's viewer account gets no button and the server refuses a crafted call anyway; an approval for a moved revision is refused.
```

**6.** Put physical losses in the books with Imran's review.

```text
Add stock_at_risk and spoilage records in the books with their evidence (the readings that triggered them) and a status. A write-off is an approval for Imran's role only. Write tests that Nadia can't write off, Imran can after review, and each write-off posts once in the books.
```

**7.** Add the Johar Town cold room without new tool code.

```text
Add a second laptop board profile for the Johar Town cold room (temperature 2 to 8 °C, a door sensor, a fan with limits), with its own device key, twin site:<orgId>:johar-town and reference file. Nadia approves the reference file. Show me that discover, read, request and the App work for it with no change to the tool code, and list any change you did have to make.
```

**8.** Test in Claude and ChatGPT.

```text
Give me the steps to see the store view in Claude, and what ChatGPT shows instead. Give me three things Nadia would ask at 13:16 with the reorder pending, and what a good answer looks like in each client. I'll run them and save claude.png and chatgpt.png.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-16-the-store-in-the-chat-and-the-books. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-16-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `store_summary` and its tests
- The store view App and its bundle size
- Approvals from the App acting as the clicker, with the viewer refused
- Stock at risk and spoilage with Imran's write-off approval
- Johar Town joined with an approved reference file
- `claude.png` and `chatgpt.png`

## Acceptance: tests and evals

**Tests:** Vitest for the summary, the App's actions, the write-off rule and the second site. **Unsafe set:** add a crafted approve call from a viewer, a write-off by Nadia, and an App action for another company's site; all refused. **Cross-tenant:** the App never shows Crescent's sites to Sunrise. **The reference day:** 13:15 to 13:20 from the App; 15:00 stock at risk in Imran's review.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what Nadia needs to see first when she opens the store in the chat. Then ask me how a hot afternoon becomes a number in the books. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-16.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Two roofs, three phones

> Mirador Print in Tarragona has a press hall and a paper store, each with its own twin. An MCP App shows both sites in the chat: the readings, the machines, and the requests that wait for a yes. A summary tool gives the App its data, and a text for the model. The App itself works out a warning, "stock at risk", from the readings.
>
> Montse owns the firm. Pau leads the shifts. Laia keeps the books, and may approve only the write-off of lost stock. Montse uses a chat app on a phone that shows no Apps.
>
> **Constraints**
>
> 1. Montse or Pau may approve a request for a machine. One yes is enough.
> 2. The server checks each approval, wherever it comes from, and writes an audit.
> 3. Each command that runs raises the revision of its site's twin.

**1.** Last week, stock was at risk twice. Laia saw the warning at once. Montse asked the worker about the store both times, and heard nothing of it. What should the team change? *Choose one.*

- **A.** The App, so that it repeats the warning in large type
- **B.** The summary tool, so that it works out the warning
- **C.** Montse's role, so that it covers the store's warnings
- **D.** The worker's prompt, so that it looks for warnings

**2.** Montse's phone has a text list of waiting requests, a few minutes old. Montse answers yes to request 71 at 09:12. This is the server's whole record of the press hall since nine:

```text
09:00  request 71: vent to 40 degrees, revision 18, valid until 09:20
09:10  request 71: yes from Pau
09:10  press hall: now at revision 19
09:12  request 71: yes from Montse
```

What should Montse get? *Choose one.*

- **A.** The news that request 71 is done, on Pau's yes
- **B.** An error, as the press hall has changed since nine
- **C.** The news that both have now approved request 71
- **D.** Request 71 on revision 19, for a new yes or no

**3.** Since this morning's update, the App shows Laia an "Approve" button beside every request. The audit has one line from Laia since then: "request 78, write-off of 12 wet reams: approved". What should the team do? *Choose one.*

- **A.** Cancel the approval, and ask Montse to decide about request 78
- **B.** Cancel the approval, and switch the App off until it is corrected
- **C.** Let the approval stand, and correct the button in the next update
- **D.** Let the approval stand, and widen Laia's role to match the App

#### Case 2: A cellar for the syrup

> Vesna Syrups in Novi Sad fills syrup into small kegs. The hall has a fan with steps 0 to 3. Since spring, the firm also has a cold cellar, with a cooler of its own. The worker finds machines by what they do and where they are. Every delivery of kegs goes straight into the cellar.
>
> Milica owns the firm, and Dragan checks the quality. Last week, a technician put a smaller cooler into the cellar. The board there now reports version 2 of its reference file, which allows steps 1 to 4.
>
> **Constraints**
>
> 1. Agents may request something from a machine only while its board reports the version that Milica approved. They may read at any time.
> 2. A keg is at risk when it has stood above 6 degrees for 90 minutes in a row.
> 3. Dragan alone decides what happens to a keg at risk.

**4.** Milica approved version 1, which lets the cooler run at steps 1 to 5. What should the twin do until Milica has looked at version 2? *Choose one.*

- **A.** Store nothing from the board, and take no requests
- **B.** Store the readings, and refuse each request for the cooler
- **C.** Go on with version 1, as it is the one Milica approved
- **D.** Take requests for steps 1 to 4, as both versions allow them

**5.** A week later, Milica has approved version 2. At two o'clock, Milica writes: "Kegs come at three. Please turn the cooling up one step before that." The worker looks for cooling, and finds:

```text
machine   place          step now   reading
fan       bottling hall  1          23 degrees
cooler    cellar         4          5 degrees
```

What should the worker do? *Choose one.*

- **A.** Request step 5 for the cooler, and report the result
- **B.** Ask Milica which of the two machines is meant
- **C.** Tell Milica that the cooler can't go any higher
- **D.** Request step 2 for the fan, and report the result

**6.** One afternoon, a cable to the cooler was loose. The record shows:

```text
since morning  kegs 1 to 20 in the cellar
13:40          cellar passes 6 degrees
14:50          kegs 21 to 32 delivered, at 4 degrees
15:05          cooler repaired, cellar back under 6 degrees
```

Which kegs should the worker put on the risk record for Dragan? *Choose one.*

- **A.** None of them
- **B.** Kegs 1 to 20
- **C.** Kegs 1 to 32
- **D.** Kegs 21 to 32

#### Single questions

**7.** A soap maker in Marseille has one drying room with one stop button. About three times a week, the owner asks the worker: "Is the room stopped?" The owner then phones the shift. A developer has a week for this, and asks what the owner needs.

```text
asked last month: "Is the room stopped?"      13 times
asked last month: all other things              0 times
```

What should the developer build? *Choose one.*

- **A.** A text answer that says if it is stopped, since when and by whom
- **B.** An App with the room's state, its readings and a list of stops
- **C.** An App with one large light, which is red while the room is stopped
- **D.** A text answer with a link to a web page that shows the room's state

**8.** A box maker's App shows four sites, each with three measures. Every morning, the manager first compares the night curves of all four sites on one screen. Damp nights matter only when they last an hour or more. One reading a minute for 24 hours makes 17,280 values, and the App is slow. With 2,000 values or fewer, it opens fast. What should the App get when it opens? *Choose one.*

- **A.** The latest values, and a curve on a tap
- **B.** One value for every 15 minutes
- **C.** One value for every 5 minutes
- **D.** Every value, for one site at a time

**9.** A label maker in Penafiel has a hatch over its ink room. The board and its reference file allow up to 60 degrees. The owner's policy allows helpers 45, and shift leads 60. The App has a slider from 0 to 60 for everybody. Each week, the gate refuses about twelve requests from helpers, all between 46 and 60. What should the team change? *Choose one.*

- **A.** The policy, so that helpers may use all that the board allows
- **B.** The slider, so that it ends at the limit for that person
- **C.** The gate, so that it turns a helper's request down to 45 degrees
- **D.** The reference file and the board, so that both end at 45 degrees

**10.** A tea packer's worker asks the owner, Kasun, to approve a new fan step. Kasun is on a trip. The server works in UTC. Kasun's phone shows local time, which is two hours ahead of UTC. The server holds:

```text
request 206   fan to step 2, revision 52
valid until   14:30 UTC
revision now  52
Kasun's yes   sent at 16:20 by the phone's clock, arrived at once
```

What should the server do with the yes? *Choose one.*

- **A.** Accept it, and send the command
- **B.** Accept it, and give it more time
- **C.** Refuse it, as it came too late
- **D.** Refuse it, as Kasun is not on site

**11.** A software firm serves 30 small print shops from one server. Each shop's App opens slowly, so the team wants a shared cache for an hour. The App's page is the same file for every shop, with no data in it. The summary tool then fills it. Many shops have named their site "hall". What may go into the shared cache? *Choose one.*

- **A.** The App's page, but no summaries
- **B.** The summaries, but not the App's page
- **C.** Neither the App's page nor the summaries
- **D.** The App's page, and summaries by site name

**12.** A spice mill in Kozhikode has three fans in its hall. The worker often requests the wrong one. The owner approves each reference file. The trace of a typical mistake is:

```text
user       "More air at the grinder, please."
discover   can do: move air    place: hall
result     fan-1: "fan", hall
           fan-2: "fan", hall
           fan-3: "fan", hall
request    fan-1, step 3
```

What should the team change first? *Choose one.*

- **A.** The prompt, so that it lists which fan stands at which machine
- **B.** The reference files, so that each says which spot its fan serves
- **C.** The discover tool's description, so that the model names a place
- **D.** The server, so that each fan gets a tool with its own name

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** The warning is made inside the App, and Montse's phone shows no Apps. The model gets only the tool's text. When the tool finds the warning, the text and the App can both show it. (A) helps people who see the App and miss the warning. Montse doesn't see the App at all. (C) is right when a role hides the store from Montse. Montse owns the firm, and nothing here was refused. (D) is right when the tool's text names the warning, and the worker leaves it out. Here the text holds no warning to look for. *PCPAI-F Domain 5, Devices as tools (5.4 Show live state and pending approvals in an MCP App with a text answer behind it). Read:* [20.9 A text answer behind every screen](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/a-text-answer-behind-every-screen/)

**2. A.** One yes is enough, so the command ran at 09:10, and that raised the revision (constraints 1 and 3). Nothing is left to decide. (B) is true, but it sounds like a problem. Montse would look for a cause, or ask for the vent again. (C) would be right if the firm asked for two approvals. Here it lets Montse believe that this yes moved the vent. (D) is right when something else has changed the press hall. Here the request itself did it, and a new yes could move the vent for the same need twice. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [Step 12, Key concepts](../step-12-a-person-approves-what-matters/README.md#key-concepts)

**3. C.** Laia may approve a write-off of lost stock, so request 78 is in order. The button beside other requests is a mistake on the screen, and the server checks each approval anyway (constraint 2). (A) would be right for a request that Laia may not approve. This one belongs to Laia's work. (B) is right when the audit shows a vent that moved on Laia's yes. Then the server's check would have failed too. (D) changes who may move machines because of a mistake on a screen. Only Montse can decide that. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need). Read:* [The rails](#the-rails)

**4. B.** The board reports a version that nobody has approved, so requests must wait (constraint 1). Reading stays allowed, and the cellar's record has no gap. (A) is right for a board that can't prove which one it is. This board is known, and only its file is new. (C) uses a file that describes a machine which is no longer there. (D) sounds safe, as 4 is less than 5. But Milica approves the whole file, and the twin doesn't judge which changes are harmless. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it). Read:* [Step 8, The architecture](../step-08-the-device-describes-itself/README.md#the-architecture)

**5. C.** Kegs always go into the cellar, so the message is about the cooler. Version 2 ends at step 4, and Milica should know that before three. (A) was possible with the old cooler. The new one ends at 4, so the gate would only refuse the request. (B) is right when the message fits both places. The delivery makes clear which one is meant. (D) does something that is possible, but not what was asked. The kegs don't go into the hall. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [Step 10, Key concepts](../step-10-devices-on-the-mcp-server/README.md#key-concepts)

**6. A.** The first 20 kegs stood above 6 degrees from 13:40 to 15:05. That is 85 minutes, and a keg is at risk after 90 (constraint 2). The others had 15 minutes at most. (B) is right when the cooler is repaired a little later, after 15:10. Here five minutes are missing. (C) is right when all of them stood there for 90 minutes. The later kegs came only 15 minutes before the repair. (D) takes the kegs that came in while it was warm. They were there for the shortest time. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once). Read:* [Key concepts](#key-concepts)

**7. A.** The owner asks for one fact, and one sentence gives it. Nothing here has to be watched, compared or worked through. (B) is right for an owner who looks at many things and acts on them. This one has never asked for more. (C) shows the same fact in a slower way, and leaves out since when and by whom. (D) sends the owner away from the chat for something that fits into one line. *PCPAI-F Domain 5, Devices as tools (5.4 Show live state and pending approvals in an MCP App with a text answer behind it). Read:* [20.2 When a screen beats text](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/when-a-screen-beats-text/)

**8. B.** Four values an hour make 4 x 3 x 96 = 1,152. All curves are there at once, and a damp hour still shows. (A) is the usual way to keep an App small. This manager needs all the curves first, every day. (C) shows finer curves, but it makes 3,456 values, and that is too many. (D) still sends 4,320 values, and the manager can't compare the sites side by side. *PCPAI-F Domain 5, Devices as tools (5.4 Show live state and pending approvals in an MCP App with a text answer behind it). Read:* [The architecture](#the-architecture)

**9. B.** The gate does what the owner wants. Only the screen offers helpers something that they can't have. (A) ends the refusals by giving a right away. The owner gave helpers less on purpose. (C) does something other than what the person asked for, and the audit would no longer show the real wish. (D) is right when nobody may go past 45. Shift leads need up to 60. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it). Read:* [Step 11, The architecture](../step-11-owners-agents-and-the-gate/README.md#the-architecture)

**10. A.** 16:20 on the phone is 14:20 UTC, so ten minutes are left. The revision is still the one that Kasun saw. (B) changes something that Kasun didn't approve. The command can go out at once, so it needs no more time. (C) compares two clocks as if they were one. In UTC, the yes came before the end. (D) is the rule for clearing a stop without a signature. An approval can come from anywhere. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [Step 12, Key concepts](../step-12-a-person-approves-what-matters/README.md#key-concepts)

**11. A.** The page is the same for everyone and holds nothing about a shop. A summary holds one shop's readings and requests. (B) shares the one part that belongs to a single shop, and loads the harmless part anew each time. (C) is right when the page itself holds a shop's names or numbers. This page is empty until the tool fills it. (D) would give one shop the readings of another, because many sites have the same name. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart). Read:* [Acceptance: tests and evals](#acceptance-tests-and-evals)

**12. B.** The model searched well, but the three answers are the same, so it had to guess. With the spot in each file, a search can tell the fans apart, and no code changes. (A) works until somebody moves a fan. Then the prompt is wrong, and nobody has approved what it says. (C) is right when the model searches without a place. The trace shows that it gave one. (D) also tells them apart, but each new fan would then need new code. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command). Read:* [Step 8, Key concepts](../step-08-the-device-describes-itself/README.md#key-concepts)

</details>

## Submission checklist

- [ ] A text summary tool behind the App, with tests
- [ ] The store view App with approvals acting as the clicker
- [ ] Stock at risk and spoilage, written off only with Imran's approval
- [ ] Johar Town joined through an approved reference file
- [ ] `claude.png` and `chatgpt.png`
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-16-done` and pushed to your fork.

## References

- [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview)
- [The reference day](../docs/reference-day.md)

---

[← Step 15](../step-15-edge-intelligence-and-failure/README.md) · [Roadmap](../README.md#roadmap) · [Step 17 →](../step-17-attack-your-own-store/README.md)
