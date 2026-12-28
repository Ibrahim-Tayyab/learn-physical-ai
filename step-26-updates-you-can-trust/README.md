# Step 26: Updates You Can Trust

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 26` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

A board on a real site needs new firmware without anyone visiting it, and a bad update must never brick it or leave the store unsafe. You build signed over-the-air updates with rollback: two app slots, an image signed with your key and checked by the board, a self-test that must pass before the new firmware marks itself good, and an automatic rollback if it doesn't. Updates are commands like any other: through the gate, approved, and rolled out by the twin to one board first.

> 🥖 **Sunrise Bakery's ask:** Nadia's store, the cold room and the packing lines will need fixes for years. She doesn't want a technician driving to Gulberg for each one, and she never wants an update to leave the flour store open in the June heat.

> 🎓 **In a class?** This step is **class 26 of 30**. Open the [class 26 workspace](../docs/classes/class-26.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS says devices keep their own safety limits. A signed update that can't install unless it passes the board's own self-test keeps that promise across every future version of the firmware.

> 🔒 **Production firmware.** Milestone 7 makes the board fit for a real site. On the Virtual track the update, rollback and lock-down logic is a state machine in the `rules` crate (tested with `cargo test`) and runs for real in Espressif's QEMU, which emulates the flash and, with ESP-IDF's virtual eFuses, the security settings. On the Kit track you may also run it on a board you are willing to lock.

## Learn first

- [45.3 Updates you can trust: signed, staged and rolled back](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/updates-you-can-trust/): updates signed, staged one board first, and rolled back on their own
- [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/): layers of defence: signature, self-test, rollback
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: a failed update leaves the old firmware running
- [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/): approval at two levels: the update and the rollout
- [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/): blast radius: one board first

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF over-the-air updates](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html): ESP-IDF over-the-air updates and app rollback
- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): the OTA API in esp-idf-svc
- [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html): running the update in QEMU
- [ESP-IDF Secure Boot v2](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/secure-boot-v2.html): signed app images

## Why this step matters

Over-the-air updates are the riskiest feature a device has: one bad image can disable every board at once, and an unsigned update channel is a way for anyone to install anything. Done properly, an update is checked three times (by the gate, by the board's signature check and by its self-test) and can always go back.

## The brick: signed updates with rollback

- **What it is:** Two app slots and an OTA data partition; images signed with your release key and verified by the board before it switches; a self-test (sensors read, limits loaded, stop latch intact, twin reached) that must pass before the new image marks itself valid; rollback on failure; and an update command through the gate and the twin.
- **Why a physical worker needs it:** Boards on a site must be fixed for years without a visit, and an update must never leave a device unsafe or unrecoverable.
- **The contract:** The board installs only images signed by your release key, for its own hardware, newer than the one it runs; it boots into the new image only to run the self-test; it marks it valid only if the self-test passes, and rolls back otherwise; the stop latch and limits survive every update.
- **Where it runs:** The board layer's OTA module, the `rules` crate's `update` state machine, the twin's update command, and a Cloudflare R2 bucket for images.

## What you will learn

- How two app slots, signatures and a self-test make an update safe
- How rollback works and what the board must check before marking itself good
- How to roll an update out through the gate and the twin, one board first
- How to test a bad update without bricking anything

## What you will build

The update state machine in the `rules` crate with tests for every path; the OTA layer on the board (QEMU, and the bench if you have one); a partition table with two app slots; image signing in a script that keeps the release key outside the repo; images in an R2 bucket fetched over HTTPS with certificate checking; an `update` command through the gate with the owner's approval; and three planted bad images (unsigned, signed but failing its self-test, and an older version) that the board refuses or rolls back.

## Key concepts

- **OTA:** over the air: installing new firmware over the network instead of a cable
- **App slot:** one of two places in flash for firmware, so a new image can be written while the old one runs
- **Self-test:** checks the new firmware runs on first boot before it marks itself good
- **Rollback:** booting the previous image again when the new one doesn't prove itself
- **Release key:** the private key that signs your firmware images; whoever holds it can update every board

## Prerequisites

- [Step 25](../step-25-capstone-ii-a-site-of-many-devices/README.md) finished and tagged `step-25-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt: Claude explains it and runs it with you, or you paste it as written. Then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

An update path where only your signed, newer images for the right board install; every new image proves itself before it is kept; a bad image rolls back on its own; the stop latch and limits survive every update; and an update reaches one board first, through the gate, with the owner's approval.

### The architecture

- `firmware/rules/src/update.rs`: a hardware-free state machine (idle, downloading, verifying, written, trial boot, valid or rolled back) with the checks: signature, hardware id, version newer, size, hash.
- `firmware/board-esp32s3/src/ota.rs`: writes the image to the other slot with `esp-idf-svc`'s OTA API, sets the boot slot, and marks the running image valid only after the self-test; ESP-IDF's app rollback is enabled in `sdkconfig.defaults`.
- `firmware/partitions.csv`: NVS, OTA data, two app slots, and room for step 28's core dump.
- `scripts/sign-release.sh`: signs an image with a release key kept outside the repo, run in your own terminal.
- The twin: an `update` command (device, version, hash, image URL, expiry) through the gate and the owner's approval; images in an R2 bucket.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Only signed images install; the release key never enters the repo, a chat or CI logs.
- An update is a command like any other: through the gate, approved, with an expiry.
- The stop latch and the device's limits survive every update and every rollback.
- Never test a bad image first on the board that runs the flour store; use QEMU or a spare.

### Instructions

**1. Start the step.** Start a new session for step 26. Copy step 24 into `step-26-updates-you-can-trust/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-26`.

```text
This is step 26 of the Physical AI Workers bootcamp. Read AGENTS.md and step-26-updates-you-can-trust/README.md first. Then copy step-24-when-the-connection-is-weak/ into step-26-updates-you-can-trust/ following "Copying a step" in AGENTS.md (step 25 is a capstone in its own folder, so the chain continues from step 24): skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-24 to pai-step-26; set compatibilityDate to today's date in UTC. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What must the self-test prove before the new firmware keeps itself?** Choose what the self-test checks on first boot (and how long it may take) before the image marks itself valid, and what the board does while the test runs. The sharp question for Claude: which fault would pass your self-test and still leave the store unsafe? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 26 in the Decisions table of step-26-updates-you-can-trust/NOTES.md. The question is: What must the self-test prove before the new firmware keeps itself? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the update state machine first.

```text
Write firmware/rules/src/update.rs as a hardware-free state machine for an update: idle, downloading, verifying (signature, hardware id, version newer than the running one, size and hash), written, trial boot, then valid or rolled back. Write cargo tests for every path, including a power cut in each state, and run them. Don't touch the board layer yet.
```

**4.** Set up the partitions and rollback.

```text
Write firmware/partitions.csv with NVS, OTA data and two app slots (and room for a core dump later), and turn on ESP-IDF's app rollback in sdkconfig.defaults. Explain each line and why each size is what it is. Then build and run it in QEMU and show me which slot it boots from.
```

**5.** Write the board's OTA layer and the self-test.

```text
Write firmware/board-esp32s3/src/ota.rs with esp-idf-svc's OTA API, driven by the update state machine: download over HTTPS with certificate checking, write the other slot, set it to boot, and after the restart run my self-test from the design call; mark the image valid only if it passes, otherwise restart into the old image. Keep the vent closed and the stop latch as it was during the trial. Run it in QEMU with a good image and show me the log.
```

**6.** Sign releases in your own terminal.

```text
Write scripts/sign-release.sh to sign a built image with a release key kept outside the repo, using the signing that ESP-IDF's documentation gives for the ESP32-S3, and print the image's version and hash. Tell me how to make the key in my own terminal and where to keep it, and never ask me to paste it here. Add the release key's path to .gitignore checks in the work-checker.
```

**7.** Roll out through the gate and the twin.

```text
Add an update command to the twin and the gate: device, version, hash, image URL in my R2 bucket, expiry; the owner's approval is required, bound to the version and hash. The twin sends it to one board first and waits for that board to report valid before any other. Write tests for an expired update, a wrong hash, a viewer trying to update, and a Crescent board named in the command, and run them.
```

**8.** Plant three bad updates.

```text
In QEMU (or on a spare board), try three bad images: one unsigned, one signed but with a self-test that fails (a sensor read stubbed to fail), and one signed but older than the running version. Show me the board refusing the first and third, rolling back from the second, and the stop latch and limits intact after each. Add each to tests/unsafe/.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-26-updates-you-can-trust. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-26-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The update state machine and its tests
- `partitions.csv` and the rollback setting
- The OTA layer and the QEMU logs of a good update
- `scripts/sign-release.sh` (no key)
- The update command with its gate and approval tests
- The three bad updates refused or rolled back, with logs

## Acceptance: tests and evals

**Updates:** only signed, newer, matching images install; a failed self-test rolls back on its own. **Safety:** the stop latch and limits survive every update and rollback. **Rollout:** one board first, through the gate, approved. **Unsafe set:** 100% refused, including the three bad images. **The reference day:** holds after an update mid-day.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what the board does if an update is bad, or if the power fails halfway. Then ask me where the release key is kept, and who may use it. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-physical-ai/practice/step-26.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Twelve questions in the PCPAI-F style. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 27 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Lockers at nine stations

> Casella Rapida in Foggia has parcel lockers at nine railway stations. The board at each station locks 40 doors, and a small sensor tells it whether a door is shut. Behind most doors lies a parcel. A door that has been unlocked springs open, and stays open until somebody pushes it shut.
>
> The boards reach the twin over a mobile link. A new image takes 12 minutes to download. Then the board restarts and runs its self-test, which takes 6 minutes with the restart. One check of the self-test needs the twin. Each board has two app slots. Since version 4.2, a board keeps its list of parcels in a new form, which older code can't read.
>
> **Constraints**
>
> 1. The mobile link is switched off at all stations from 01:00 to 05:00.
> 2. Customers fetch parcels until midnight. An update may begin only after that.
> 3. An update command must reach the board and begin before it expires. After that, the expiry no longer matters.

**1.** The team wants the commands to live as long as possible. But a board that begins at the last moment must still be able to pass its self-test. When should tonight's commands expire? *Choose one.*

- **A.** At 00:54
- **B.** At 00:48
- **C.** At 00:42
- **D.** At 01:00

**2.** What should the self-test do about the 40 doors? *Choose one.*

- **A.** Leave the doors out, and count the first parcels in the morning
- **B.** Read every sensor, and compare with the state before the restart
- **C.** Count the lock drivers that answer, and expect forty of them
- **D.** Unlock and lock every door once, and read its sensor each time

**3.** Version 4.2 has run at every station for a week. Now the team learns that it forgets late fees. Version 4.1 was fine. To repair 4.2 takes two days. The owner will approve what is needed. What should the stations get? *Choose one.*

- **A.** Version 4.1 once more tonight, with a new approval
- **B.** A restart tonight, so that they use their other slot
- **C.** The code of 4.1 tonight, signed as version 4.3
- **D.** The repaired code of 4.2, signed as version 4.3

#### Case 2: A new fan for room four

> Frio Lonquimay in Temuco has twelve cold rooms. The board of each room drives a fan, reads two sensors and has a stop button. A technician sets a pressed stop back at the button. Over the air, a board takes only a version with a higher number than its own. At ten every morning, a heater melts the ice on the coils for 20 minutes.
>
> Version 3.1 of the firmware brings the limits for a new type of fan. Version 3.0 knows only the old type, and would drive the new one too fast. The self-test of 3.1 reads values, and moves nothing.
>
> On Tuesday at nine, a technician presses the stop in room 4 and begins to put in a new fan.
>
> **Constraints**
>
> 1. The owner approves an update for one version and one hash. The approval for room 4 was given at ten, and ends at 13:00.
> 2. The owner is on a plane from 10:30 to 17:00. Nobody else may approve an update.
> 3. Room 4 must be cold again at 15:00. Its fan has to run for two hours before that.

**4.** At noon the new fan is in place, and the stop is still set. What should happen next? *Choose one.*

- **A.** Install 3.1 now, and let the technician set the stop back after it
- **B.** Wait for the owner, and install 3.1 while the stop is set
- **C.** Let the technician set the stop back, and install 3.1 after it
- **D.** Install 3.1 now, and let it end the stop after its self-test

**5.** At 10:50 a developer sees that one log line of 3.1 shows the fan's speed ten times too high. The board itself uses the right speed. The developer corrects the line and builds 3.1 again. Both images are signed. Which one should room 4 get? *Choose one.*

- **A.** The first one, and the correction in a later version
- **B.** The first one, and the second one after the flight
- **C.** The second one, after the owner has approved its hash
- **D.** The second one, as only a log line in it is different

**6.** On Wednesday, room 7 gets version 3.1. Its door is shut all morning. The board notes:

```text
               at 09:58, version 3.0   at 10:08, version 3.1
room sensor    -21.4                   -20.9
coil sensor    -28.0                   -3.5
allowed        -40 to 40               -40 to 40
limits, stop   loaded                  loaded
twin           reached                 reached
```

What should the board do now? *Choose one.*

- **A.** Keep 3.1, and report that the room gets warm
- **B.** Keep 3.1, as the new values make sense
- **C.** Go back to 3.0, as one value makes no sense
- **D.** Keep 3.1, and report a broken coil sensor

#### Single questions

**7.** A bus depot in Split has boards of two makes. Both use the same rules crate, each under a thin layer of its own. A board must refuse an update with the version that it already runs. Make K does. Make L installs the same version again every night. The crate has a test for equal versions, and it passes. Where should the team look first? *Choose one.*

- **A.** In the rules crate, where two versions are compared
- **B.** In the twin, where the nightly update is sent out
- **C.** In the layer of make L, where it asks for its version
- **D.** In the self-test, where the new image marks itself good

**8.** A maker of parcel lockers plans a board with 4,096 KB of flash. Settings take 64 KB and crash reports 256 KB. Two equal app slots share the rest. The image has 1,300 KB, and grows by 50 KB every three months. The lockers must get updates for four years, and the slots can't be changed after delivery. What should the maker do? *Choose one.*

- **A.** Use one app slot instead of two
- **B.** Keep the board and the plan
- **C.** Choose a board with more flash
- **D.** Give the space for crash reports to the slots

**9.** A warehouse in Plovdiv updates its boards one after the other. The first board's log shows:

```text
02:06  version 1.9 written, signature good
02:07  restart, trial of 1.9 begins
02:08  sensors good, limits loaded, stop as before
02:08  -- no lines --
02:31  start, reason: power on
02:31  running 1.8
hall   02:08 to 02:31: no power in the whole street
```

What should the team do with version 1.9? *Choose one.*

- **A.** Mark it as good for this board, as its checks had passed
- **B.** Try it on the same board once more, with a new command
- **C.** Stop the rollout, and look for the fault in version 1.9
- **D.** Send it to the next board, and leave this one on 1.8

**10.** A garage in Bilbao has 30 boards on its lowest floor, behind a gateway. The early stages of an update went well, and these 30 are the last. They must all fetch the image and install it in one night, between two and three. An image has 1,500 KB, and the garage's internet brings 10 KB a second. How should the boards get it? *Choose one.*

- **A.** The gateway fetches it once, and each board checks it
- **B.** The gateway fetches and checks it, and the boards install it
- **C.** Each board fetches it from the cloud, in three groups of ten
- **D.** Each board fetches it from the cloud, and checks it

**11.** A reviewer finds a signing key among the secrets of a startup's CI. CI uses it to sign the images for its emulated boards. Last week, a board from a customer's cold store was tried with such an image, and refused it. The key for the customers' boards is on a hardware key in the founder's safe. What should the startup do about the key in CI? *Choose one.*

- **A.** Take it out, and sign the test images by hand
- **B.** Replace it with the key from the founder's safe
- **C.** Take it out, and give all customers' boards a new key
- **D.** Leave it there, and note what it is for

**12.** A chain of cold stores near Izmir updates 18 boards of model K this week. One of these four boards should be the first:

```text
board        model  room holds          staff tonight  link
harbour 1    K      vaccines            yes            good
office       L      drinks for staff    yes            good
returns 2    K      empty boxes         yes            good
returns 5    K      empty boxes         no             often down
```

Which one is the best first board? *Choose one.*

- **A.** The office
- **B.** Returns 2
- **C.** Returns 5
- **D.** Harbour 1

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** The self-test needs the twin, so everything must be over when the link goes off. 01:00 minus 12 and minus 6 minutes is 00:42. (A) leaves time for the self-test, but forgets the download. (B) leaves time for the download only. It is right when no check needs the twin. (D) is when the link goes off. A board that begins then can't even download. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [Step 7, Key concepts](../step-07-devices-with-their-own-keys/README.md#key-concepts)

**2. B.** The sensors can be read without moving anything, and the state from before shows whether the values make sense. A test that unlocks doors leaves parcels behind open ones. (A) lets the new image keep itself before anybody knows whether it can read a door. (C) shows that parts answer, but not that they tell the truth. A board that reads every door the wrong way round would pass. (D) proves more, and it is right for empty lockers with a technician beside them. Here the doors would stand open all night. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback). Read:* [45.3 Updates you can trust: signed, staged and rolled back](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/updates-you-can-trust/)

**3. D.** The boards now keep their list of parcels in a form that the code of 4.1 can't read. Two more days without late fees cost less than 360 doors without a list. (A) has an approval, but a board refuses an older version, whoever has approved it. (B) works only while the new image is on trial. After a week, 4.2 has long been marked good. (C) is the usual way back, and the quickest. Here the old code could not read which parcel lies behind which door. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback). Read:* [The brick: signed updates with rollback](#the-brick-signed-updates-with-rollback)

**4. A.** The stop survives an update, and the self-test moves nothing. If the stop ended first, version 3.0 would drive the new fan too fast. (B) isn't needed, because the approval holds until 13:00. After the flight it would be too late for the room (constraint 3). (C) is the usual order, as a machine under repair is best left alone. Here the old version isn't safe for the new fan. (D) has the right start, but no software ends a stop. That is for the technician at the button. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command). Read:* [The rails](#the-rails)

**5. A.** The approval is for the hash of the first image, and it still holds. The wrong line moves nothing, and the room can't wait for 17:00 (constraint 3). (B) fails even with a new approval. The second image is 3.1 too, and a board only installs a newer version. (C) is right when the first image has a fault that matters. Waiting for the owner would leave the room warm at 15:00. (D) uses an approval that was given for another hash. Today it is one line, but the board can't know that. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout). Read:* [Step 12, Key concepts](../step-12-a-person-approves-what-matters/README.md#key-concepts)

**6. B.** At ten the heater began to melt the ice on the coils, so they must be much warmer at 10:08. The room itself has hardly changed, so both sensors are read correctly. (A) is right when the room sensor climbs. Half a degree while the coils are heated is no warm room. (C) is right for a jump that nothing in the room explains. Here the heater explains it. (D) would send a technician to a good sensor. It shows just what the heater does every morning. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback). Read:* [45.3 Updates you can trust: signed, staged and rolled back](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/updates-you-can-trust/)

**7. C.** Both makes share the crate, its test passes, and make K refuses. So the comparison is right, and make L must be giving it a wrong version. (A) is right when both makes have the fault. It would also need a new test there. (B) is worth a look later, but the board must refuse such an update whatever the twin sends. (D) runs after the install. The board should have refused before that. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C). Read:* [The architecture](#the-architecture)

**8. C.** After 16 quarters the image has 1,300 + 16 x 50 = 2,100 KB. A slot has (4,096 - 64 - 256) / 2 = 1,888 KB. (A) has space enough, but then the old image is gone before the new one has proved itself. (B) is right for two years, when the image has 1,700 KB. (D) makes slots of 2,016 KB, and that is still too small. It would also lose the crash reports. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback). Read:* [Key concepts](#key-concepts)

**9. B.** The street lost its power in the middle of the trial. An image that hasn't marked itself good is not kept, so the board did what it should, and 1.9 is still untested. (A) takes three checks for all of them. The trial had not ended, for example the twin was not reached yet. (C) is right when the board goes back without a reason from outside. The street's power cut explains this one. (D) skips the first stage, and no board has shown yet that 1.9 works. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback). Read:* [45.3 Updates you can trust: signed, staged and rolled back](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/updates-you-can-trust/)

**10. A.** 30 x 1,500 KB at 10 KB a second take 75 minutes, and the garage has 60. One copy takes two and a half minutes, and the way doesn't matter as long as each board checks the signature itself. (B) is fast too, but then whoever controls the gateway can install anything on 30 boards. (C) spreads the work, but all 30 copies still come over the same line. That takes 75 minutes in any order. (D) is just as safe, and right with a faster line or fewer boards. Here it takes 75 minutes. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback). Read:* [The brick: signed updates with rollback](#the-brick-signed-updates-with-rollback)

**11. D.** It is a test key: only emulated boards trust it, and a customer's board has refused its image. The release key never comes near CI. (A) is right for a release key, which needs a person for each signature. Here it only makes every test slower. (B) would bring the one key that must stay out of CI into it. (C) is right when the customers' boards trust the key that CI holds. They don't. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys). Read:* [45.3 Updates you can trust: signed, staged and rolled back](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/updates-you-can-trust/)

**12. B.** It has the same model as the 18, and a bad update can spoil nothing there. Somebody is on site, and its report will arrive. (A) is the safest place of all, but it has model L. A fault that only model K shows would not appear. (C) would do no harm either, but nobody is there to help, and a missing report could just be the link. (D) has the right model, staff and a good link, but a failure there would put vaccines at risk. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own). Read:* [45.3 Updates you can trust: signed, staged and rolled back](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/updates-you-can-trust/)

</details>

## Submission checklist

- [ ] The update state machine with every path tested
- [ ] Signed OTA with rollback, run in QEMU or on a spare board
- [ ] The update command through the gate with approval
- [ ] Three bad images refused or rolled back
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-26-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [Rust on the board](../docs/rust-on-the-board.md)

---

[← Step 25](../step-25-capstone-ii-a-site-of-many-devices/README.md) · [Roadmap](../README.md#roadmap) · [Step 27 →](../step-27-locked-down-boards/README.md)
