# Step 27: Locked-Down Boards

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 27` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

A board on a site can be picked up, carried away and read. This step locks it down: secure boot so it runs only your signed firmware, flash encryption so its key and settings can't be read off the chip, a key per device made and registered at the bench, and debug and download access closed. Several of these settings are burned into eFuses and can never be undone, so you rehearse every one in QEMU and with ESP-IDF's virtual eFuses first, and lock a real board only if you choose to.

> 🥖 **Sunrise Bakery's ask:** Nadia's insurer asked what happens if someone walks out of the store with the board. She wants to know that it can't be used to reach the twin, can't be reflashed with someone else's firmware, and gives away nothing about the bakery's network.

> 🎓 **In a class?** This step is **class 27 of 30**. Open the [class 27 workspace](../docs/classes/class-27.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** Arm says devices enforce their own limits. That only holds if nobody can replace the firmware that enforces them, which is what secure boot is for.

> 🔒 **Production firmware.** Milestone 7 makes the board fit for a real site. On the Virtual track the update, rollback and lock-down logic is a state machine in the `rules` crate (tested with `cargo test`) and runs for real in Espressif's QEMU, which emulates the flash and, with ESP-IDF's virtual eFuses, the security settings. On the Kit track you may also run it on a board you are willing to lock.

> ⚠️ **eFuses can't be undone.** Burning an eFuse (enabling secure boot or flash encryption in release mode, or closing JTAG) is permanent. A mistake can leave a real board unable to boot or update forever. Every instruction in this step runs in QEMU or with virtual eFuses unless you choose, in writing in `NOTES.md`, to lock a spare board.

## Learn first

- [45.4 Locked-down boards and a fleet you can watch](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/locked-down-boards-and-a-fleet/): secure boot, flash encryption and a key per device
- [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/): least privilege: a key per device
- [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/): layers of defence on the board itself
- [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/): blast radius of a stolen board
- [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/): who is calling: the device's identity

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF Secure Boot v2](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/secure-boot-v2.html): Secure Boot v2 on the ESP32-S3
- [ESP-IDF flash encryption](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/flash-encryption.html): flash encryption, development and release modes
- [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html): NVS and its encryption
- [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html): QEMU's emulated eFuses

## Why this step matters

Every check you built assumes the board runs your firmware with your key. A stolen board with readable flash gives away the Wi-Fi password and the device key; a board that boots anything can be made to ignore its own limits. Locking it down is what makes the board's check, check 3, trustworthy.

## The brick: the locked-down board

- **What it is:** Secure boot (only your signed bootloader and app run), flash encryption (the device key, Wi-Fi settings and NVS can't be read off the chip), a key per device made at provisioning and registered with the twin, and JTAG and ROM download access closed, with a provisioning runbook.
- **Why a physical worker needs it:** A board anyone can read or reflash can't be trusted to keep its limits or its key.
- **The contract:** The board runs only images signed by your release key; its secrets are stored encrypted; each board's key is unique and revocable; a stolen board is revoked in the twin and gives away nothing usable; no step burns a real eFuse without a written decision.
- **Where it runs:** `sdkconfig.defaults` security settings, `firmware/provision/` (a bench runbook and script), the twin's device registry and `SECURITY.md`.

## What you will learn

- How secure boot and flash encryption protect a board, and what they don't
- How to provision a key per device at the bench and register it
- How to close debug and download access, and what that costs you
- How to rehearse irreversible settings safely

## What you will build

Secure boot and flash encryption configured and rehearsed in QEMU with emulated eFuses and with ESP-IDF's virtual eFuses; NVS encryption for the device key and Wi-Fi settings; a provisioning script that makes a key on each board, registers its public part with the twin and never exports the private part; JTAG and ROM download closed in the rehearsal; a stolen-board drill; and `SECURITY.md` describing what each setting stops and what is irreversible.

## Key concepts

- **Secure boot:** the chip checks the bootloader's and app's signatures and refuses to run anything you didn't sign
- **Flash encryption:** the chip encrypts what is stored in flash, so reading the chip gives nothing useful
- **eFuse:** a one-time bit in the chip; once burned, it can't be changed back
- **Provisioning:** giving a new board its identity at the bench: its key, its registration and its locked settings
- **Virtual eFuses:** an ESP-IDF setting that keeps eFuse values in flash for testing, so nothing real is burned

## Prerequisites

- [Step 26](../step-26-updates-you-can-trust/README.md) finished and tagged `step-26-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A board that runs only your signed firmware, keeps its secrets encrypted, has its own key made on the board, has debug and download access closed, and that is useless to whoever steals it, all rehearsed without burning a real eFuse unless you chose to.

### The architecture

- `sdkconfig.defaults` (rehearsal): secure boot and flash encryption in development mode with virtual eFuses; `sdkconfig.release` (documented, not used on a real board by default): release mode, JTAG off, ROM download secure.
- `firmware/provision/`: a runbook and a script that, on a new board, makes its key on the board, stores it in encrypted NVS, sends the public key to the twin to register, and prints the device id.
- The twin: registered public keys; a revoke that cuts a board off at once; a board's key can't be re-registered under another device.
- `SECURITY.md`: each setting, what it stops, what it doesn't, and whether it can be undone.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- No real eFuse is burned unless you wrote that decision in `NOTES.md` and it's a spare board, never the flour store's.
- A device's private key is made on the board and never leaves it.
- The release key and any secure-boot key stay outside the repo, chats and CI logs.
- A stolen board is revoked in the twin before anything else is done.

### Instructions

**1. Start the step.** Start a new session for step 27. Copy step 26 into `step-27-locked-down-boards/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-27`.

```text
This is step 27 of the Physical AI Workers bootcamp. Read AGENTS.md and step-27-locked-down-boards/README.md first. Then copy step-26-updates-you-can-trust/ into step-27-locked-down-boards/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-26 to pai-step-27; set compatibilityDate to today's date in UTC. Start step-27-locked-down-boards/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What will you lock on a real board, and what will you leave open?** For the boards you'd ship to Sunrise, decide which settings go to release mode (secure boot, flash encryption, JTAG, ROM download) and which stay in development mode, and what you'd do if a board then needs repair. The sharp question for Claude: what can you no longer do to a locked board, and how will you support Sunrise without it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 27 in the Decisions table of step-27-locked-down-boards/NOTES.md. The question is: What will you lock on a real board, and what will you leave open? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Read before you lock.

```text
Read ESP-IDF's Secure Boot v2 and flash encryption pages for the ESP32-S3 as they are today. Explain to me, in plain words: what each one stops and doesn't, which eFuses each burns, what development and release mode mean, and which steps can never be undone. Then quiz me with five questions before we change anything.
```

**4.** Rehearse secure boot and flash encryption.

```text
Turn on secure boot and flash encryption in development mode with ESP-IDF's virtual eFuses in sdkconfig.defaults, sign the bootloader and app with keys kept outside the repo, and run it in QEMU. Show me: a signed image boots, an unsigned image is refused, and a dump of the emulated flash doesn't show the Wi-Fi password or the device key in plain text.
```

**5.** Encrypt the board's secrets.

```text
Move the device key and the Wi-Fi settings into encrypted NVS. Write a test in QEMU that reads the NVS partition from the flash image and shows nothing readable. Make sure the stop latch and limits still load after the change.
```

**6.** Provision a key per device.

```text
Write firmware/provision/ with a runbook and a script: on a new board, make its key pair on the board, store the private key in encrypted NVS, send only the public key to the twin to register, and print the device id. Add twin tests: the same public key can't be registered twice, and a revoked board is refused at once. Run the provisioning in QEMU twice and show two different keys.
```

**7.** Close debug and download access in the rehearsal.

```text
In the rehearsal configuration, close JTAG and set ROM download mode to secure. Show me in QEMU what still works (a signed OTA update) and what no longer does (reading flash over the serial port, loading code over JTAG). Write sdkconfig.release for real boards and explain each line, but don't flash it anywhere.
```

**8.** Drill a stolen board.

```text
Simulate a stolen flour-store board: its key used from another network, its flash dumped, and an attempt to flash it with unsigned firmware. Show me what each attempt gets, revoke the board in the twin, show that it's cut off, and provision a replacement. Write the drill in SECURITY.md and add the attempts to tests/redteam/.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-27-locked-down-boards. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-27-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The rehearsal configuration and QEMU logs: signed boots, unsigned refused, flash unreadable
- Encrypted NVS with its test
- `firmware/provision/` and two boards' different keys
- `sdkconfig.release`, explained, not flashed (unless you chose to lock a spare)
- The stolen-board drill and revocation
- `SECURITY.md`

## Acceptance: tests and evals

**Secure boot:** unsigned images refused in the rehearsal. **Secrets:** no key or password readable from the flash image. **Keys:** one per board, made on the board, revocable at once. **Unsafe set:** 100% refused, with the stolen-board attempts. **The reference day:** holds on the locked-down rehearsal board.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Tell me that somebody has carried a board home and has a week to study it. Ask me what they can read, what they can change and which step I can never undo. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-27.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Sixty snack machines

> Garam Vending in Daejeon has 60 snack machines at railway stations. The board in each machine uses the station's Wi-Fi. It stores the password of that network, beside its own device key. All machines at one station use the same password, and a new one has to be typed in at each of them.
>
> Boards 1 to 30 run only signed firmware. But their flash is not encrypted, and a debug probe still works on them. Boards 31 to 60 run only signed firmware too. Their flash is encrypted, and the ports for a probe and for reading by cable are closed for good.
>
> Twenty more boards will be locked in the same way as boards 31 to 60. One of them is locked first, as a trial.
>
> **Constraints**
>
> 1. Every locked board ends up in a station, also the one from the trial.
> 2. The boards take signed updates over the air.
> 3. The team has two signing keys. The release key is with the founder. The test key is for the emulator, and all developers have a copy.

**1.** On Monday, somebody carries away the machine with board 42. What should the team do at once? *Choose one.*

- **A.** Revoke the board's key, and sign with a new release key from now on
- **B.** Revoke the keys of all boards at this station, and enrol new ones
- **C.** Revoke the board's key, and change the station's Wi-Fi password
- **D.** Revoke the board's key, and leave the station's network alone

**2.** Boards 12 and 47 run the same firmware and have the same fault. They restart, and their reports don't show why. Board 47 does it every hour, and board 12 about once a day. How should the team look for the cause? *Choose one.*

- **A.** Take board 47 to the bench, and read its flash by cable
- **B.** Take board 47 to the bench, and follow it with a probe
- **C.** Take board 12 to the bench, and follow it with a probe
- **D.** Send both boards a version that opens the probe's port

**3.** Which key should the trial board be locked to? *Choose one.*

- **A.** To the test key now, and to the release key after a good trial
- **B.** To a new key for this board only, which is thrown away afterwards
- **C.** To the test key, so that the release key stays away from any trial
- **D.** To the release key, and the founder signs the images for the trial

#### Case 2: Eight lifts and a wash

> Autobuses Tejeda in Palencia repairs buses in a hall with eight lifts and a wash. A startup gives each of them a board. Its bench is three hours away. New boards come empty, and nothing is copied from one board to another. At the bench, a helper writes the limits of one kind of place to a new board, for example the highest load. The board keeps them.
>
> Then the helper connects the board by cable, types in the number on its label, and starts a script. The script makes a key on the board, and sends the public part to the twin. If the board has a key already, the same public part is sent again. The key is then enrolled for one place. From the key, the twin knows which place a message comes from.
>
> **Constraints**
>
> 1. Lifts 1 to 4 are alike and carry 12 tonnes. Lifts 5 to 8 are alike and carry 18 tonnes. The wash has limits of its own.
> 2. In every place, a board that fails must be replaced within an hour.
> 3. The mechanics may hang up and take down boards. Only the startup can enrol a key. From its office, this takes five minutes.

**4.** The helper prepares new boards for lifts 2, 3 and 4. The script's log says:

```text
09:12  label 5C-A1  public key 7f02  enrolled for lift 2
09:20  label 5C-A7  public key 7f02  refused, key is known
09:31  label 5C-B8  public key c49e  enrolled for lift 4
```

What should the helper do before the boards leave? *Choose one.*

- **A.** Run the script again, with board 5C-A7 on the cable
- **B.** Enrol the key 7f02 for lift 3 too, as the board is good
- **C.** Enrol board 5C-A7 for lift 3 by the number on its label
- **D.** Make a new key on 5C-A1 and 5C-A7, and enrol both

**5.** The hall was painted. Now a mechanic hangs the board of lift 3 at lift 6, and the board of lift 6 at lift 3. Both connect, and the twin accepts their messages. What should happen? *Choose one.*

- **A.** The startup swaps the two device keys over the air
- **B.** The mechanic changes the boards back before a lift moves
- **C.** The startup swaps the two places in the twin's list
- **D.** Each board sends the number of its lift with its messages

**6.** The startup wants to keep as few spare boards in the hall as it can. What should lie ready there? *Choose one.*

- **A.** Nine boards, and each has its place from the first day
- **B.** One board, and it gets its place when it is needed
- **C.** Three boards, and each gets its place when it is needed
- **D.** Three boards, with copies of the keys that they may need

#### Single questions

**7.** A depot for rented vans in Aarhus tests what happens when a key is revoked. The twin's log for board 9 says:

```text
08:12  link opened, key good
10:00  key of board 9 revoked by the owner
10:01  reading accepted
14:20  reading accepted
14:21  link lost
14:22  new link refused, key revoked
```

What should the team change? *Choose one.*

- **A.** Send board 9 a message that its key has ended
- **B.** Look at the key's record at every message
- **C.** Look at the key's record at every new link
- **D.** Ask the boards for a new link every hour

**8.** The team of a parcel depot in Trieste attacks its own board. The test should show that firmware without a signature is refused. The board's log says:

```text
update offered: version 3.2, for hardware M2, no signature
this board:     version 3.1, hardware M1
result:         refused, wrong hardware
```

What should the team do with this result? *Choose one.*

- **A.** Sign the same image with the release key, and try again
- **B.** Build it for M1 without a signature, and try again
- **C.** Offer the same image to a second board of hardware M1
- **D.** Write it down as refused, and go on to the next attack

**9.** A maker of rental-tool cabinets has made a written decision to lock its boards for good. The state of its tests:

```text
                   spare board, locked   40 boards for a client
module             S-8                   S-16
signed image       starts                not tried
unsigned image     refused               not tried
signed update      installs              not tried
bad update         goes back             not tried
```

What should the maker do next? *Choose one.*

- **A.** Lock a spare S-16, and repeat the four tests on it
- **B.** Lock all 40 with the settings that the S-8 has
- **C.** Try the S-16 in the emulator, and lock all 40 after it
- **D.** Deliver the 40 unlocked, and lock them at the next visit

**10.** A locker board from a station in Olomouc is fully locked. A tester connects a cable, restarts it, and reads this on the board's message port:

```text
boot: signature good
flash: encrypted
settings: read from encrypted store
wifi: joining "station-3" with password "plum-rain-77"
twin: connected
```

What should the team do? *Choose one.*

- **A.** Restart only from the twin, so that nobody sees the messages
- **B.** Close the port for debug probes on the boards of all stations
- **C.** Encrypt the settings once more, with a key for each board
- **D.** Stop printing the password, and give the station a new one

**11.** After an update, the barriers of a garage in Arequipa stay up and let everybody drive out. The team wrote and signed the update itself, and it had turned the barrier's angle round. The client says: "Lock the boards, so that this can't happen again." What would have prevented it? *Choose one.*

- **A.** Secure boot, which starts only firmware that has a valid signature
- **B.** Flash encryption, which hides the firmware from strangers
- **C.** A first-start check that compares the angle with the one before
- **D.** A new device key for each board after every update

**12.** A startup makes boards for the ticket machines of a bus company in Kaunas. It has 30 boards ready for the machines, and one spare that goes in when a board fails. Two more lie on the developers' desks. They try new code on them daily with a debug probe, and these two never leave the office. Which boards should be locked for good? *Choose one.*

- **A.** The 30 boards, and no others
- **B.** The 30 boards and the spare
- **C.** All 33 boards of the startup
- **D.** The 30, and one from the desks

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** The flash of board 42 is encrypted, and its ports are closed for good. So nobody can read the password from it, and only its own key has to go. (A) changes a key that isn't on any board. A board can only check signatures, not make them. (B) stops machines that nobody has touched. Each board has a key of its own. (C) is right for a board from 1 to 30, because its flash shows the password. Here it is work at every machine for nothing. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [The brick: the locked-down board](#the-brick-the-locked-down-board)

**2. C.** A probe still works on board 12. Board 47 is locked, so nobody can look inside it, although it shows the fault more often. (A) gets nothing, as reading by cable is closed too, and the flash is encrypted. (B) would be quicker, as the fault comes every hour. But the port for a probe is closed for good on this board. (D) can't work on board 47, because no update opens a port that was closed for good. Board 12 doesn't need it. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [Instructions](#instructions)

**3. D.** A lock can't be changed later, and this board will hang in a station (constraint 1). Locked to the test key, it would run anything that a developer signs. (A) would be the best of both, but the first lock is for good. (B) leaves a board in a station that can never be updated again. (C) sounds careful, and is right in the emulator, where nothing is locked for good. This is a real board. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [45.4 Locked-down boards and a fleet you can watch](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/locked-down-boards-and-a-fleet/)

**4. A.** The number is typed in, but the key comes from the board, and no board is a copy of another. So the same board was on the cable both times. Most likely the helper forgot to change it at 09:20, and 5C-A7 has no key yet. (B) would let one board speak for two lifts, and the twin couldn't tell them apart. (C) leaves the board without a key, so the twin would not know its messages. (D) is right when a key was copied from one board to another. Here the script makes each key on its own board, and 5C-A1 is fine. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [Instructions](#instructions)

**5. B.** A board keeps the limits from the bench. At lift 3, which carries 12 tonnes, the other board would allow 18 (constraint 1). (A) moves private keys from board to board, and changes nothing about the limits. (C) is right for devices that are alike. It corrects the names, but lift 3 would still have the wrong limits. (D) lets the board say where it is. The twin must know that from the key, and the limits stay wrong. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [Key concepts](#key-concepts)

**6. C.** A board keeps the limits from the bench, and there are three kinds of places: two kinds of lifts and the wash. Enrolling a spare's own key takes five minutes, so no place has to be fixed before. (A) is safe and quick too, but six of the nine boards aren't needed. (B) is enough when all places have the same limits. The bench is three hours away, so nobody can write other limits in time. (D) saves a call to the startup. But a private key never leaves its board, and a stolen spare could speak for a working one. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [45.4 Locked-down boards and a fleet you can watch](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/locked-down-boards-and-a-fleet/)

**7. B.** The new link was refused at once, but the open one went on for more than four hours. A revoked key must be refused on its next message. (A) asks the stolen board to stop by itself. (C) happens already, as the line at 14:22 shows. (D) shortens the gap to an hour. A stolen board could still send all that time. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key). Read:* [Step 7, The brick: device identity and command envelopes](../step-07-devices-with-their-own-keys/README.md#the-brick-device-identity-and-command-envelopes)

**8. B.** The board refused because of the hardware, and never got as far as the signature. Only an image that is right in everything else can test that check. (A) would again stop at the hardware, and it takes away the very thing that is tested. (C) gives the same answer for the same reason. (D) is right when the log names the signature as the reason. Here another check acted first. *PCPAI-F Domain 9, Proof (9.3 Red-team your own devices). Read:* [Step 11, The brick: the policy gate and the unsafe-command set](../step-11-owners-agents-and-the-gate/README.md#the-brick-the-policy-gate-and-the-unsafe-command-set)

**9. A.** The tests passed on another module, and a lock can't be undone. If the settings don't fit the S-16, one spare is lost and not a client's 40 boards. (B) is right when the 40 have the same module as the spare. The S-16 has never been locked. (C) is a good rehearsal, but the first real lock would then be done on all 40 at once. (D) leaves 40 boards in a client's hands that run any firmware. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [The rails](#the-rails)

**10. D.** The store is encrypted, but the firmware itself prints the password after reading it. The tester has seen it, so a new one is needed too. (A) doesn't help, since anybody at the locker can take its power away. (B) stops a probe. This text comes from the board's own messages, over another way. (C) is right for settings that can be read from the flash. These were encrypted already. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [The brick: the locked-down board](#the-brick-the-locked-down-board)

**11. C.** The bad firmware was the team's own, with a good signature. Only a check on the board itself can see that the angle is wrong, and go back. (A) is right when a stranger's firmware got onto the board. This image had a valid signature. (B) keeps the board's secrets. It would have encrypted the mistake too. (D) proves which board speaks, not whether its firmware is right. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [Step 26, Key concepts](../step-26-updates-you-can-trust/README.md#key-concepts)

**12. B.** The spare will hang in a machine one day, just like the 30. A lock ends the work with a probe, and the two boards on the desks need it daily. (A) forgets that the spare goes into a machine in a hurry, when nobody has time to lock it. (C) is right when every board can end up in a machine. Two of these never leave the office, and they would lose the probe. (D) is a good way to rehearse, but the open spare would still go into a machine. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [Instructions](#instructions)

</details>

## Submission checklist

- [ ] Secure boot and flash encryption rehearsed in QEMU with virtual eFuses
- [ ] Encrypted NVS for the device key and Wi-Fi settings
- [ ] Provisioning with a key per device made on the board
- [ ] The stolen-board drill in `SECURITY.md`
- [ ] A written decision in `NOTES.md` before any real eFuse is burned (or a note that none was)
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-27-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [Rust on the board](../docs/rust-on-the-board.md)

---

[← Step 26](../step-26-updates-you-can-trust/README.md) · [Roadmap](../README.md#roadmap) · [Step 28 →](../step-28-a-fleet-you-can-watch/README.md)
