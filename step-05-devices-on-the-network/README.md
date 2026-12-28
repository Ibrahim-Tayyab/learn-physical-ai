# Step 05: Devices on the Network

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 05` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The store gets a link. The board joins Wi-Fi and opens a secure WebSocket to a first Cloudflare Worker, with the server's certificate checked against ESP-IDF's certificate bundle. Readings travel in small JSON envelopes, pings keep the link alive, and when the link drops the board reconnects with backoff while its own rules keep running. The cloud can now hear the store; it can't yet tell it anything.

> 🥖 **Sunrise Bakery's ask:** Nadia wants to see the store from her phone without driving to Gulberg. Ledger Desk has to get the readings out of the store, over the bakery's ordinary Wi-Fi, without making the store depend on that Wi-Fi to stay safe.

> 🎓 **In a class?** This step is **class 5 of 30**. Open the [class 5 workspace](../docs/classes/class-05.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS describes devices that agents can reach over a network. A link that is authenticated, encrypted and survives drops is the floor any such device needs, whatever MHS's wire protocol turns out to be.

> ⚠️ **What has been tested, and what is still owed.** On 17 December 2026 the maintainers ran the board side in Rust in QEMU on a Mac: `esp-idf-svc` 0.54.2 on ESP-IDF v5.5.5 opened a secure WebSocket with certificate checking on (ESP-IDF's certificate bundle), refused a server with the wrong certificate, reconnected with backoff after a 60-second drop, and held steady memory (about 44 KB for the TLS link). The Durable Object side was tried locally. Still owed: the board against a deployed Durable Object over the internet, in Wokwi, and on a real ESP32-S3, and QEMU on Windows. If the WebSocket won't hold on your board, use the fallback and record why in `NOTES.md`: **plain HTTPS polls to the same twin** (the board posts readings and asks for commands every few seconds, with the same envelopes, keys, expiries and certificate checks). It earns full marks; only the latency changes.

## Learn first

- [42.1 A secure link: one WebSocket per device, its own key, its certificate checked](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/a-secure-link/): one WebSocket per device, opened by the device, with the server's certificate checked
- [17.8 Securing a remote server](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/securing-a-remote-server/): a remote endpoint is public: what a server must check before it trusts a caller
- [33.1 The ideas first](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/the-ideas-first/): why a Durable Object, not a plain Worker, will hold the link from step 6
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: no certificate check, no link
- [17.4 Stateless servers](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/stateless-servers/): why a stateless Worker can't keep a socket open between requests

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): `EspWebSocketClient`, Wi-Fi and the TLS options in the pinned version
- [ESP-IDF certificate bundle](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/protocols/esp_crt_bundle.html): how the certificate bundle checks a server
- [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/): WebSockets on Cloudflare, ready for step 6
- [Wokwi: ESP32 Wi-Fi networking](https://docs.wokwi.com/guides/esp32-wifi): how Wokwi's simulated Wi-Fi reaches the internet, if you use Wokwi
- [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html): QEMU's emulated Ethernet, if you run the chip code there

## Why this step matters

Every later step sends commands down this link, so its failures must be boring: a dropped Wi-Fi, a sleeping router or a fake server must each end in a reconnect or a refusal, never in a board that trusts the wrong voice or stops running its rules. A board that skips the certificate check works perfectly in a demo and can be steered by anyone on the bakery's network.

## The brick: the device link

- **What it is:** A secure WebSocket from the board to the cloud, with an envelope format, pings, reconnect with backoff and certificate checking.
- **Why a physical worker needs it:** A physical worker must hear its devices and, later, reach them. The link is the only path in, so it is also the first thing an attacker tries.
- **The contract:** Every message is an envelope (`type`, `id`, `sent_at`, `body`); the board talks only to a server whose certificate checks out; a drop never pauses the rules; reconnects back off and add jitter.
- **Where it runs:** The client in `firmware/board-*/`; the envelope types in `contracts/` (Zod in the cloud, serde in Rust), shared by both sides.

## What you will learn

- How a WebSocket differs from HTTP requests, and why a device that must be reachable keeps one open
- How the board checks a server's certificate, and what happens if it doesn't
- How to design a small envelope both Rust and TypeScript can validate
- How to reconnect with exponential backoff and jitter without blocking the rules

## What you will build

A first Worker (`pai-step-05-link`) that accepts WebSocket connections at `/device` and logs what arrives; a WebSocket client on your board (laptop board first, then QEMU, Wokwi or the bench) that sends the reference day's readings as envelopes every 60 s, answers pings, reconnects with backoff and refuses a server with a wrong certificate; and shared envelope schemas in `contracts/`.

## Key concepts

- **WebSocket:** a connection that stays open so either side can send at any time, started as an HTTP request and upgraded
- **Certificate bundle:** a set of trusted root certificates in the firmware that the board checks the server's certificate against
- **Envelope:** a small, typed wrapper around every message: its type, an id, when it was sent and its body
- **Backoff with jitter:** waiting longer after each failed reconnect, plus a random part, so many boards don't retry in step

## Prerequisites

- [Step 04](../step-04-rules-that-need-no-model/README.md) finished and tagged `step-04-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Readings reach a Worker over a secure WebSocket every 60 s, the board refuses a server whose certificate doesn't check out, and unplugging the network for ten minutes changes nothing about the store's safety, only about what the cloud hears.

### The architecture

- `contracts/`: `envelope` and `reading` schemas, with a Zod version (`contracts/ts/`) and a serde version (`contracts/rs/`) and a test that the same sample messages pass both.
- `firmware/board-*/link.rs`: Wi-Fi (or the laptop's network), the WebSocket client, pings, reconnect; nothing in `rules/` imports it.
- `cloud/link/`: the Worker `pai-step-05-link`, which upgrades `/device`, validates every envelope with Zod and logs it.
- Certificate checking: ESP-IDF's certificate bundle on the chip, the operating system's roots on the laptop board; both refuse a wrong host.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Certificates are checked on every build, including development builds. No `skip verification` flag exists in the code.
- The rules never wait for the link: a drop, a slow server or a hung send can't delay the vent rule or the stop.
- Nothing secret in the repo: the Wi-Fi name and password live in a git-ignored `firmware/wifi.env` that you type yourself (never Claude), written to NVS at the bench; QEMU and the laptop board need no Wi-Fi.

### Instructions

**1. Start the step.** Start a new session for step 5. Copy step 4 into `step-05-devices-on-the-network/` with the copy rules in `AGENTS.md` (renamed resources `pai-step-05-<part>`, today's date in UTC, every test passing first). Have Claude read the pinned `esp-idf-svc` version's WebSocket client docs before it writes any client code, because agents often remember an older API.

```text
This is step 05 of the Physical AI Workers bootcamp. Read AGENTS.md and step-05-devices-on-the-network/README.md first. Then copy step-04-rules-that-need-no-model/ into step-05-devices-on-the-network/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-04 to pai-step-05; set compatibilityDate to today's date in UTC. Start step-05-devices-on-the-network/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How often should the board retry, and what does it send first after a reconnect?** Choose the first wait, the growth and the cap for reconnects, and what the board sends first when it gets back (a hello with its firmware version and the latch state, the latest reading, or everything it missed). The sharp question for Claude: if 40 boards on one site lose Wi-Fi at the same moment, what does your choice do to the Worker when the Wi-Fi returns? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 05 in the Decisions table of step-05-devices-on-the-network/NOTES.md. The question is: How often should the board retry, and what does it send first after a reconnect? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the envelope and reading schemas in `contracts/`, with sample messages that both the Zod and the serde versions accept and reject alike.

```text
Read AGENTS.md's code layout. In contracts/, write an envelope schema (type, id, sent_at, body) and a reading body, twice: in Zod 4 in contracts/ts/ and with serde in contracts/rs/. Add contracts/samples/ with six JSON messages (three valid, three invalid: a missing id, a wrong unit, a value out of range) and a test on each side that accepts and rejects exactly the same ones. Run both tests and show me.
```

**4.** Deploy the `pai-step-05-link` Worker (Claude runs `cf`; you approve) and test it with a WebSocket client from your laptop.

```text
In cloud/link/, write a Worker pai-step-05-link that upgrades GET /device to a WebSocket, validates every message against the Zod envelope and logs it, and replies with a clear error envelope to a bad one. Add a Vitest test that sends a malformed envelope. Then run the Cloudflare CLI to deploy it: show me each cf command and what it does before you run it, and wait for my approval. If cf says the account has no workers.dev subdomain, stop and tell me: I choose one myself under Workers & Pages in the Cloudflare dashboard.
```

**5.** Build the WebSocket client on the laptop board: connect, send the 07:30 reading, answer pings, log each envelope.

```text
In firmware/board-host/, add a WebSocket client (tokio-tungstenite with rustls and the operating system's roots) in its own task, separate from the rules task. Connect to wss://<my Worker>/device, send the 07:30 reading as an envelope, answer pings, and log each envelope sent and received. Show me the task layout first, then run it against my deployed Worker and show the log.
```

**6.** Add certificate checking and prove it fails closed against a server with the wrong name (for example `wrong.host.badssl.com`). Record the refusal in `serial.log`.

```text
Prove certificate checking fails closed. Point board-host at wss://wrong.host.badssl.com/ and show the refusal in the log. Then read the pinned esp-idf-svc docs for EspWebSocketClient and write the same client in board-esp32s3 with the certificate bundle attached (crt_bundle_attach) and no option that skips verification. Create ONE client for the whole run and let it reconnect on its own (closing it and making a new one after a drop can hang the board), and treat the event type that the pinned esp-idf-svc doesn't recognise from the newer ESP-IDF WebSocket library as a log line, not a failure. If an import from esp_idf_svc::hal fails, check the pinned docs: Peripherals is under hal::peripherals, not hal::prelude. Search the code and show me that no skip-verification setting exists anywhere.
```

**7.** Add reconnect with backoff and jitter, then unplug the network for ten minutes while the reference day plays 12:30: the vent still opens on the board's own rule.

```text
Add reconnect with exponential backoff and jitter, using the first wait, growth and cap from my design call in NOTES.md, with cargo tests for the wait sequence and the jitter range. On the ESP32-S3, apply each wait by setting the one client's reconnect delay, not by making a new client. Then run board-host playing the reference day from 12:20 to 12:40 and cut the network at 12:25 for ten minutes (tell me how to cut it on my machine). Show that the vent still opened at 12:30 and the link came back with backoff.
```

**8.** Run the same client on the chip in QEMU, Wokwi or on the bench, and record the free heap before and after the link opens.

```text
Build board-esp32s3 for <QEMU with emulated Ethernet | Wokwi | the bench>. For QEMU, write sim/qemu-run.sh so I never do the set-up by hand: build with a qemu feature that uses QEMU's emulated Ethernet (open_eth) instead of Wi-Fi, make the merged flash image with this project's own bootloader, apply the eFuse setting QEMU needs so start-up doesn't hang on analog calibration (QEMU has no analog inputs), and start qemu-system-xtensa -machine esp32s3. Explain each line. Log the free heap (internal and PSRAM) before the link opens and a minute after. Save serial.log without any secret and put the heap figures in a table I can paste into NOTES.md.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-05-devices-on-the-network. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-05-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `contracts/` with both schema versions and the shared samples
- `serial.log` showing a good connection, a refused wrong-host server and a reconnect after a drop
- The free-heap figures in `NOTES.md`
- `run.md` naming which way you ran the chip code

## Acceptance: tests and evals

**Tests:** the shared samples pass and fail alike in Zod and serde; `cargo test` covers backoff (first wait, growth, cap, jitter range); a Vitest test sends the Worker a malformed envelope and gets a clear refusal. **Evals:** none yet. **The reference day:** 07:30 reaches the Worker; 12:30 holds with the network unplugged.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me how the board knows that it is talking to my server and not to somebody else's. Then ask me what forty boards do when the network comes back at the same moment. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-05.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Nine village clinics

> Kelimutu Care looks after medicines in nine village clinics on Flores. Each clinic has a vaccine fridge, and a cupboard for other medicines. One board reads both temperatures every minute, and sends them to a cloud service. On 1 March 2027 the service moves to a new certificate issuer, Toduk. A new list of issuers for the boards is ready.
>
> Four jobs run in the cloud today. It starts a small fan in the cupboard when the cupboard gets warm. It writes to the nurse when a fridge gets warm. It lists the day's temperatures, and it calls the nurse when a board has been silent for an hour.
>
> Each message has an ID. The cloud ignores a message if this board has already used its ID.
>
> **Constraints**
>
> 1. Each fridge has its own thermostat and siren, which work without the board. A nurse lives next door.
> 2. The medicines in the cupboard spoil after 20 minutes above 30 degrees. At noon nobody is there.
> 3. On rainy days the link can be gone for three hours, and often the power too. A board that starts again gets the right time before its first reading. Its program can't write to its flash.

**1.** After a storm, one board doesn't come back. Its log shows:

```text
board's clock         4 March 2027, 09:12
server's name         as expected
issuer                Toduk, not in the board's list
certificate valid     1 March 2027 to 1 March 2028
result                refused, unknown issuer
```

What should happen next? *Choose one.*

- **A.** Load the new list of issuers by cable, and connect again
- **B.** Keep the link closed, and report a possible fake server
- **C.** Get the time from the time service, and run the same check again
- **D.** Let the board accept this certificate, and load a list later

**2.** The team has time to move one of the four cloud jobs onto the board this week. Which one should it be? *Choose one.*

- **A.** The warning about a warm fridge
- **B.** The start of the cupboard's fan
- **C.** The call about a silent board
- **D.** The list of the day's temperatures

**3.** After a power cut at one clinic, the link is back within a minute. The temperatures look like this:

```text
Sent by the board        Kept by the cloud
ID 2309    5.1           ID 2309    5.1
ID 2310    5.2           ID 2310    5.2
--- power cut ---
ID 1       5.9           nothing
ID 2       5.8           nothing
```

From what should the board make its IDs? *Choose one.*

- **A.** The temperature that it read, and a message number
- **B.** The date and time of the reading, and the name of the sensor
- **C.** Its own name, the name of the sensor, and a message number
- **D.** A count of its starts, kept in flash, and a message number

#### Case 2: Freezers in a hospital cellar

> Vidda Cold makes monitors for plasma freezers. A hospital in Bodo has 60 of them in its cellar, all on the hospital's network. Each freezer has a board that measures the temperature, and watches the door. A WebSocket carries the readings to Vidda's server, and once or twice a day it brings a command back.
>
> Each board pings the server every 20 seconds. On the board, the rules and the link run in two separate tasks. A beeper tells the staff that a door has been open for 60 seconds.
>
> **Constraints**
>
> 1. The hospital's firewall ends every connection after 90 seconds, also a busy one. The hospital won't change this before autumn.
> 2. In Vidda's tests, a board hung after about 200 reopened WebSockets. Short HTTPS requests ran for three weeks without a fault.
> 3. Vidda's server blocks a hospital for an hour when more than 30 tries come from it in one second. After a repair, all boards must be back within 30 seconds.
> 4. The beeper must sound within three seconds of its time. Staff often leave the cellar right after that.

**4.** The boards at this hospital hang several times a day. What should Vidda change there this summer? *Choose one.*

- **A.** Let the boards ask the server over HTTPS, at random every 5 to 15 seconds
- **B.** Let the boards ping the server every 5 seconds, not 20
- **C.** Let the boards wait longer before they open the next WebSocket
- **D.** Let the boards open a port, so that the server can call them

**5.** Vidda's server is down for one hour, and every board tries again and again to reach it. How long should a board wait before each new try? *Choose one.*

- **A.** A wait of exactly 10 seconds each time, on every board
- **B.** A random wait each time, between 10 and 20 seconds
- **C.** A random wait each time, between 1 and 2 seconds
- **D.** A random wait that doubles each time, up to 5 minutes

**6.** One door was opened at 10:00:00. The board's log shows:

```text
10:01:00   door open for 60 s
10:01:00   sending alarm to server
10:01:31   server has the alarm
10:01:31   beeper on
```

What should Vidda change? *Choose one.*

- **A.** Move the door rule into a task of its own, away from the link
- **B.** Send the alarm as a short HTTPS request of its own
- **C.** Stop waiting for the server's answer after five seconds
- **D.** Sound the beeper first, and send the alarm after that

#### Single questions

**7.** A firm in Olomouc makes boards that watch the drying cabinets of opticians. It tests whether a board refuses a server with the wrong certificate. The report says:

```text
test            wrong-certificate server
step 1          look up the server's name
error           name not found
link            not opened
result          PASS, the board has refused
```

What does this run show, and what should the firm do? *Choose one.*

- **A.** The check works here: repeat it on the other boards
- **B.** Nothing yet: run it with the right server instead
- **C.** Nothing yet: make the name work, and run it again
- **D.** The check works: keep the report as the evidence

**8.** A pharmacy in Sligo has a board on its vaccine fridge. When the link comes back, the board must be connected again within two minutes, or a guard drives out. A failure can last ten hours, and the mobile plan allows 900 tries in that time. Each wait is twice the last one, up to a highest wait. Then up to a quarter is added at random. Which highest wait keeps both limits? *Choose one.*

- **A.** 120 seconds
- **B.** 90 seconds
- **C.** 30 seconds
- **D.** 300 seconds

**9.** In a pharmacy in Tlemcen, staff can ask an AI worker to change the fan of the storeroom. The board keeps the room below 25 degrees by itself, so a wrong request costs only some noise. The owner has a new rule: trainees may ask for the fan only before noon, and pharmacists at any time. The staff change nearly every month. Where does the new rule belong? *Choose one.*

- **A.** In the gate, before a request goes on
- **B.** In the worker's instructions, with a list
- **C.** In the twin, beside the fan's state
- **D.** In the board, beside its own rule

**10.** A dental practice in Udine wants a board in its X-ray room, behind walls with lead in them. In the emulator, the chip's program kept its secure link for a week. In the workshop, the real board did the same. The dentist asks whether the link will hold. Which run should come next? *Choose one.*

- **A.** The emulator again, with random breaks in the link
- **B.** The laptop program, on the network of the practice
- **C.** The real board, for some days in the X-ray room
- **D.** The real board, for a month on the workshop bench

**11.** A laboratory in Suva will decide on Friday about new monitors for its sample fridges. It asks for proof that the chip itself refuses a server with a wrong certificate. So far, only the laptop version was tested. It refused, using the laptop's own list of issuers. The first real board arrives in two weeks. What should the maker do by Friday? *Choose one.*

- **A.** Run the chip's program in an emulator against that server
- **B.** Send the laptop's log, since both versions share the rules
- **C.** Ask for two weeks more, until a real board is on the bench
- **D.** Run the laptop version again with the chip's list of issuers

**12.** A clinic in Nakuru wants its fridge board to save readings while the link is gone. The board has 210 KB of free memory. The secure link holds 44 KB at all times, also while it is gone, and the screen takes 40 KB. The maker always keeps 60 KB free. An hour of readings needs 7 KB, and the longest failure so far was eight hours. For how long a failure can the maker promise to save every reading? *Choose one.*

- **A.** Nine hours
- **B.** Fifteen hours
- **C.** Eight hours
- **D.** Eighteen hours

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** The service changed its issuer on 1 March, and this board still has the old list. With the new list, the same check passes. Loading it by cable needs neither the link nor the board's own program. (B) is right when an unknown issuer turns up and nobody has announced a change. Here the service has moved to this issuer. (C) is right when the clock is wrong after a power cut. This clock lies well inside the certificate's dates. (D) opens the link by leaving out one part of the check. A fake certificate would then pass too. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff). Read:* [Key concepts](#key-concepts)

**2. B.** The link can be gone for three hours, and the medicines in the cupboard spoil after 20 minutes (constraints 2 and 3). Nothing else starts that fan. (A) sounds more urgent, because vaccines are worth more. But the fridge has a siren that needs no network, and the nurse hears it (constraint 1). (C) can't move there. A board without a link can't report that it has no link. (D) can wait until the link is back. A late list spoils nothing. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [Step 4, The brick: the reflexes](../step-04-rules-that-need-no-model/README.md#the-brick-the-reflexes)

**3. B.** The numbers begin at 1 again after each start, and the cloud already has an ID 1 from this board. A date and time never come back, and the board has the right time before its first reading (constraint 3). (A) still repeats whenever the same number and the same temperature come together again. (C) helps when several boards share one list. The cloud already keeps the IDs of each board apart, and the number still begins again. (D) is the usual cure, and it needs no clock. But this program can't write to its flash, so the count would be the same after each start (constraint 3). *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once). Read:* [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/)

**4. A.** A cut every 90 seconds makes 200 new WebSockets in five hours, and then a board hangs (constraints 1 and 2). Short requests end by themselves, and they can fetch commands too. At random times, 60 boards make about 6 requests a second, far below the server's limit (constraint 3). (B) is right when a firewall ends connections that are silent. This one also ends busy ones. (C) makes the hangs rarer, but each wait is a gap in which no command arrives. The connection is still cut each time. (D) lets anything on the hospital's network talk to a freezer's board. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff). Read:* [Kit and costs: 3. Wokwi in the browser](../docs/kit-and-costs.md#3-wokwi-in-the-browser)

**5. B.** With 15 seconds on average, 60 boards make about 4 tries a second, and each one is back within 20 seconds (constraint 3). (A) fits on average. But the server fails for all boards at once, so all 60 try in the same second. (C) brings the boards back sooner, but 60 boards with 1.5 seconds on average make about 40 tries a second. (D) is the usual advice, and it spares the server most. But after an hour, a board may wait five minutes more. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff). Read:* [Key concepts](#key-concepts)

**6. D.** The rule turned the beeper on only after the server's answer. The beeper has three seconds (constraint 4), and it needs no server. (A) is the usual cure when a slow message stops the rules. Here the rules and the link have separate tasks already, and the order of the two actions would stay wrong. (B) may open faster than a broken WebSocket. The beeper would still wait for an answer that can take any time. (C) makes the delay shorter, but five seconds are still more than three (constraint 4). *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network). Read:* [The rails](#the-rails)

**7. C.** The board never saw a certificate, because it didn't find the server. It would fail in the same way with no check at all. (A) spreads a test that has not yet tested anything. (B) is a useful second test, and it shows that the link can open. It can't show that a wrong server is refused. (D) is right when the log says that the certificate has the wrong name. Here the run ended before that. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff). Read:* [42.1 A secure link: one WebSocket per device, its own key, its certificate checked](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/a-secure-link/)

**8. B.** With 90 seconds, the longest wait is 112.5 seconds, and ten hours bring only about 400 tries. (A) looks like two minutes exactly. With the random quarter, a wait can last 150 seconds. (C) reconnects soonest, but ten hours bring between 960 and 1,200 tries. (D) uses the fewest tries, and it fits when nobody waits for the board. Here the guard would be on the road. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff). Read:* [Key concepts](#key-concepts)

**9. A.** The rule is about who may ask for what, and that is the gate's check. The staff list can change there without new firmware. (B) helps the worker to explain the rule, but instructions are only a request. A trainee could talk the worker round. (C) is right for a rule about the state of the site, such as a request made on an old view. This one is about a person's role. (D) is right for a rule that must hold for everybody, also with no network. This one depends on the person, and the board doesn't know the staff. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks). Read:* [Safety rules: The rails in the system](../docs/safety-rules.md#the-rails-in-the-system)

**10. C.** Program and board are proven. The open question is the radio behind those walls, and only a board in that room can answer it. (A) is right for testing how the program comes back after a break. It has no radio, so it can't say how often breaks come. (B) uses the right network, but a laptop's radio, and not the board's. (D) is a good test of whether the board runs for long. The workshop has no lead in its walls. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [Kit and costs: 2. QEMU, Espressif's emulator](../docs/kit-and-costs.md#2-qemu-espressifs-emulator)

**11. A.** An emulator runs the chip's own program, with its own certificate check, and it is ready before Friday. (B) is enough for the rules that both versions share. The certificate check is not one of them, because each version uses its own. (C) gives good proof, and it is needed for radio and wiring. This question doesn't need them, and the answer would come too late. (D) tests the right list, but still in the laptop's program. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps). Read:* [The architecture](#the-architecture)

**12. A.** 210 - 44 - 40 - 60 leaves 66 KB. Nine hours take 63 KB, and ten would take 70 KB. (B) leaves 60 KB free, but it forgets the screen: 210 - 44 - 60 is 106 KB. (C) is the longest failure so far, which says how much the clinic needs. The memory has room for one hour more. (D) uses all 126 KB that link and screen leave, and nothing stays free. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets). Read:* [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/)

</details>

## Submission checklist

- [ ] Envelope schemas in Zod and serde with shared samples
- [ ] The board refuses a server whose certificate doesn't match, shown in `serial.log`
- [ ] Reconnect with backoff and jitter, and the rules unaffected by a ten-minute drop
- [ ] Free heap before and after the link opens, in `NOTES.md`
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-05-done` and pushed to your fork.

## References

- [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/)
- [Rust on the board](../docs/rust-on-the-board.md)
- [Safety rules](../docs/safety-rules.md)

---

[← Step 04](../step-04-rules-that-need-no-model/README.md) · [Roadmap](../README.md#roadmap) · [Step 06 →](../step-06-the-site-twin/README.md)
