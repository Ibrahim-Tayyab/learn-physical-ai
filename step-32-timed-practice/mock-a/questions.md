# PCPAI-F Mock A, Version 2: questions

70 questions, 120 minutes, no AI, no notes and no internet. One right answer each. Sit it on [its own page](https://panaversity.github.io/learn-physical-ai/practice/mock-a.html), which keeps the time and shows no answer before the end, or on paper, or with the [practice-questions skill](../../docs/practice-questions.md). On paper, write your letters down, then type them into `work/mock-a/my-answers.md` and score them with your scorer. Don't open `answers.md` until you've finished.

Thirty-five of the questions are on nine shared cases, three or four on each, and the others stand alone. A case holds for the questions under it, down to the next heading: look in it for the fact or the constraint that decides each question.

> **Version 2, 27 December 2026.** All of the questions are new. If you sat the first version, don't compare the two scores.

#### Case 1: The wool room at night

> Tintoria Orsenna dyes wool in Biella. Wet wool hangs in a drying room overnight. One board works a warm-air valve and a fan, and reads the temperature. The wool gives off fumes while it dries. If they stay in the room for a quarter of an hour, they spoil the colour. Warm air with no fan makes the fumes worse.
>
> The board closes the valve on its own above 60 °C. The room warms by about 1 °C in two minutes when the valve is open. The owner's policy lets the worker ask for warm air without an approval.
>
> **Constraints**
>
> 1. The wool must be dry by six in the morning. A night without warm air means a lost order.
> 2. The board's resume list holds two people: Renzo, the shift lead, and Ivana, the owner. Renzo leaves at 18:00. Ivana lives ten minutes away. A signed resume counts for two minutes.
> 3. Nobody is in the building between 18:00 and 06:00.
> 4. The temperature sensor is slow. A healthy read takes up to 9 seconds.

**1.** The board has just started and has not checked its sensor yet. In which state should it hold the two parts? *Choose one.*

- **A.** The valve and the fan as they were before
- **B.** The valve half open and the fan running
- **C.** The valve closed and the fan off
- **D.** The valve closed and the fan running

**2.** At 19:00, the stop is still set, and the link is up. The twin writes world time, which is two hours behind Biella. Ivana compares its record with a message on the phone:

```text
twin     15:40   stop pressed
twin     15:55   stop pressed again
phone    17:46   Renzo: "The jammed trolley is out, all clear."
```

What should Ivana do first? *Choose one.*

- **A.** Sign a resume, as Renzo has cleared the jam
- **B.** Ask Renzo by phone what the last press was for
- **C.** Leave the stop set, until the shift comes at six
- **D.** Sign a resume, once the temperature looks normal

**3.** At 01:00, the worker asks for warm air until 03:00. Then the power dips. The board's log shows:

```text
01:30   start after power dip. Self-test: valve good, fan doesn't turn
01:31   test repeated: valve good, fan doesn't turn
01:32   test repeated: valve good, fan doesn't turn
01:32   valve closed, 44 °C, link up
```

What should the worker do now? *Choose one.*

- **A.** Wake Ivana now, and leave the valve closed
- **B.** Report the fan to the shift that comes at six
- **C.** Ask the board for one more start and self-test
- **D.** Ask for warm air again, as the valve is good

**4.** One night, the task with the rules hung while the valve was open, and the wool got too warm. The watchdog did nothing. The team reads the code:

```text
watchdog      resets the board after 15 s without a check-in
sensor task   reads, then sets its flag
rules task    decides, then sets its flag
timer         every 5 s: clears the flags, checks in with the watchdog
```

What should the team change? *Choose one.*

- **A.** The timer checks in with the watchdog every second
- **B.** The watchdog resets the board after 12 seconds
- **C.** The timer checks in only after both flags were set
- **D.** The rules task checks in by itself, without a timer

#### Single questions

**5.** A tile shop in Gdynia rents rooms in a business park. Since Monday, its board refuses to connect: "certificate not trusted". The park's operator has put a box in the network that opens all secure traffic and closes it again with a certificate of its own. The operator's staff can read and change what passes. The board also takes commands over this link. What should the shop do? *Choose one.*

- **A.** Add the box's certificate to the board's trusted ones
- **B.** Let the board check only that the link is encrypted
- **C.** Send readings through the box, and hold back the commands
- **D.** Ask the operator to let the board's traffic pass unopened

**6.** A bicycle maker in Brno closes its lake shop from October to March, and unplugs the shop's only board. The shop's twin holds the desired settings of three fans, which took weeks to find. The readings are in the database. The company pays for a twin only while it is awake. What should happen to this twin in the winter? *Choose one.*

- **A.** It stays as it is, with nothing to wake it
- **B.** It wakes once an hour, to look for the board
- **C.** It gives its settings to the factory's twin
- **D.** It is deleted, and made again in March

**7.** On 1 July, a cinema in Da Nang looks at the rights of its evening agent. It wants to keep no right that the agent doesn't need. The list says:

```text
right             used since January   note
hall lights       170 times            every evening
air flaps         never                needed from July to September
exit-light test   once                 the fire office wants two a year
projector off     150 times            has had its own timer since 1 June
```

Which right should the cinema take away? *Choose one.*

- **A.** Air flaps
- **B.** Projector off
- **C.** Hall lights
- **D.** Exit-light test

**8.** An animal clinic in Matera has 14 boards behind a gateway. The internet has been down since nine, and it should be back at three. At ten, a technician stands beside a warm box. The box has a new lid, which must open and shut once before the box is used at noon. Each board has a test button that works inside the board's own limits. How should the technician start the test? *Choose one.*

- **A.** From a laptop, over the clinic's own broker
- **B.** On the gateway, with the technician's login
- **C.** In the chat, so that the twin sends it at three
- **D.** At the box, with the test button of its board

#### Case 2: Feeding time at the aquarium

> The aquarium Plavi Zaton in Trogir has a board at each of its two large tanks. The board cools the water with a pump, by its own rule, and gives food from a feeder. Each tank has a twin of its own. The twin's revision rises when a setting or a stop changes, but not with a new reading.
>
> An AI Worker takes the keepers' requests through a gate. Dunja leads the keepers, and Ante is the vet. An institute in Split, which is a separate company, studies the fish in tank 2. Its agent may read there.
>
> **Constraints**
>
> 1. A portion of up to 500 g needs no approval. For more, the vet must approve. When the vet is away, Dunja may approve up to 1 kg. No feeder gives more than 2 kg.
> 2. An approval is open for 30 minutes, and counts for one command. The id of a command is used only once.
> 3. The institute may read the temperatures of tank 2 that are taken up to 30 June. It may read them until the end of the year.

**9.** A keeper wants to give the fish in tank 1 a large portion. The records show:

```text
10:02   request a-61   tank 1, food 900 g
10:05   Ante           approved a-61
10:06   feeder         a-61: 300 g given, then a jam
10:12   keeper         jam removed, tank 1 as before
```

The fish still need the rest, in one portion. What should the worker send to the gate at 10:15? *Choose one.*

- **A.** A new command for 500 g, which needs no approval
- **B.** A new command for 600 g, which goes to Ante
- **C.** Command a-61 again, as it is open until 10:35
- **D.** A new command for 600 g, under the yes of 10:05

**10.** Ante goes on holiday for two weeks. The plan for this time has two large portions, one of 700 g and one of 900 g. Mila, a vet from another town, offers to help from home. What should be changed in the rights? *Choose one.*

- **A.** A vet's role for Mila, for two weeks
- **B.** Nothing at all for these two weeks
- **C.** Up to 900 g without approval, for two weeks
- **D.** The vet's role for Dunja, for two weeks

**11.** In the evening, Dunja compares the log of a board with the gate's audit. The log names the cause of each change. After its own rule has ended, a board waits for a new command.

```text
Board of tank 1                               In the audit?
08:30   pump 60 percent    command 512        yes
11:10   food 400 g         command 513        yes, without approval
13:20   pump 100 percent   own rule: warm     no
15:10   pump 60 percent    command 512        yes
```

Which line shows a fault? *Choose one.*

- **A.** The line of 11:10
- **B.** The line of 13:20
- **C.** The line of 15:10
- **D.** The line of 08:30

**12.** On 3 July, the institute's agent asks for the temperatures of tank 2 from 20 June until today. What should it get? *Choose one.*

- **A.** One average for each day from 20 June to 3 July
- **B.** The readings up to 30 June, and a note on the limit
- **C.** No readings, as the time of the study is over
- **D.** All the readings, as its right to read still runs

#### Single questions

**13.** A dye works in Prato has a board on each vat, each with its own key. To prepare a spare board, a technician copied the whole memory of board 4 to it, key included. This was done over a cable, no file was saved, and the spare has not left the bench. Board 4 is in the middle of a dyeing run. How should the technician put this right? *Choose one.*

- **A.** Give all of the boards in the dye works new keys
- **B.** Revoke the key now, and give both boards new ones
- **C.** Give the spare a new key, and leave board 4 as it is
- **D.** Leave both, and run only one of them at a time

**14.** A caterer in Viseu attacks its own kitchen. Crates of ice cream weigh 4 kg, and crates of soup weigh 12 kg. About 300 crates a day pass a scale, and a cart carries each one to the room on its label. A tester takes the labels off two crates and swaps them. The soup goes to the freezer, and nobody notices. What should the caterer add? *Choose one.*

- **A.** A second reader that reads each label once more
- **B.** A person's yes for each crate that goes to the freezer
- **C.** A check of each crate's weight against its label
- **D.** A signed code on each label that nobody can copy

**15.** In the reptile house of a zoo in Campeche, the board opens the roof flap above 31 °C, and shuts it when the house is cooler. The worker may set this value from 26 to 35, also for a set time, which the board counts. Today, a spray needs a shut flap for one hour. The house will reach 33 °C, which harms no animal. The log shows:

```text
14:00   worker   asks for: flap shut
14:06   board    31.2 °C, own rule: flap opened
14:07   worker   asks for: flap shut
14:09   board    31.3 °C, own rule: flap opened
```

What should the worker do? *Choose one.*

- **A.** Set the value to 34 °C for one hour
- **B.** Leave the flap to the rule of the board
- **C.** Set the value to 34 °C from now on
- **D.** Ask for "shut" each time the flap opens

#### Case 3: Three old sole presses

> Calzado Bernal in Leon makes shoes. It has three presses that glue soles, and a startup is to put them behind an AI worker. A small computer beside each press runs the maker's own control program. This program can call one extra function before each press stroke. The maker's tools build that function from C source only. They can't take in a finished library.
>
> The startup's rules are in a Rust library. The most important one looks at heat and pressure together: the hotter the glue, the lower the pressure may be. The worker's team also keeps a map of what it knows about the Model Hardware Standard.
>
> **Constraints**
>
> 1. The maker's manual allows up to 6 bar. A letter from the maker allows only 4 bar for press 3, which has old seals.
> 2. The manual allows 90 °C for rubber soles and 70 °C for foam soles. Calzado Bernal uses rubber only.
> 3. On Saturdays, the hall has no internet, but the presses run. A shift lead is there.
> 4. The insurer has a set of 300 test samples. It accepts any version of the rules that passes them all.

**16.** Claude has written a reference file for press 3. All tests of the driver pass. The team compares the file with the manual:

```text
line  adjustable   max     manual says
1     pressure     6 bar   page 12: up to 6 bar
2     heat         90 °C   page 14: 90 °C rubber, 70 °C foam
3     press time   40 s    page 20: 5 to 40 s
4     cooling      60 s    page 21: at least 20 s, at most 60 s
```

Which line should the team correct? *Choose one.*

- **A.** Line 4
- **B.** Line 3
- **C.** Line 1
- **D.** Line 2

**17.** The maker's program must check heat and pressure before each stroke. How should it get the startup's rule? *Choose one.*

- **A.** Ask the site twin over the internet before each stroke
- **B.** Write the rule again in C, and test it with the samples
- **C.** Call the team's Rust library through a C header made from it
- **D.** Copy the limits from the library into a list in C

**18.** The format of the standard isn't public yet, so the map holds guesses. Four of them are:

```text
line   guess about the format
1      a limit can depend on a second measure
2      a limit can depend on the material in the machine
3      a pressure is given in pascals, not in bar
4      a device can say that it is offline
```

Which guess matters most for these three presses? *Choose one.*

- **A.** The guess in line 1
- **B.** The guess in line 3
- **C.** The guess in line 2
- **D.** The guess in line 4

**19.** On a Saturday, some soles come loose. The shift lead wants to press one test shoe on press 1 at 5 bar, and then decide. Which way to the press should they use? *Choose one.*

- **A.** The maker's own menu, with the extra function switched off
- **B.** A job file, which the worker starts after the gate's check
- **C.** The command-line tool on the computer beside the press
- **D.** The worker's request tool, from the chat on a phone

#### Single questions

**20.** A ceramics studio in Porto measures the clay in a bin with a sound sensor. The board's inputs are made for 3.3 V, and they see a signal from 2.5 V up. The sensor's data sheet says that it runs on 5 V, and that its echo pin gives 3.3 V. A colleague has two resistors ready, which let two thirds of a voltage through. How should the echo pin be connected? *Choose one.*

- **A.** Through the two resistors, as the colleague plans
- **B.** Straight to the input, with the sensor run on 3.3 V
- **C.** Through the two resistors, turned the other way round
- **D.** Straight to the board's input, without any resistor

**21.** In a small zoo in Odda, two jobs use the outer door of the penguin house. The feeding job opens it, and sends the food cart out. The cart needs 20 to 50 seconds. After that, the feeding job goes on at the seals for half an hour. The cleaning job wants the door shut, as the house gets warm within minutes. The twin shows:

```text
09:02:09   outer door   command 31, open: done
09:02:10   food cart    command 32, drive out: sent
09:02:14   food cart    moving, no report on 32 yet
```

When should the cleaning job ask for the door to shut? *Choose one.*

- **A.** When the cart has reported on command 32
- **B.** When the whole feeding job has ended
- **C.** Now, as the door has reported on command 31
- **D.** At 09:02:40, thirty seconds after the start

**22.** A swimming and sports hall in Gyor has two boards behind a gateway. The boards talk to it through a broker. Before the hall opens, the team tests the broker's rules:

```text
who        tries to                       result
hall-a     send on hall-b/readings        refused
hall-a     read hall-b/commands           refused
hall-a     read hall-a/commands           allowed
hall-b     send on hall-b/commands        allowed
gateway    send on hall-a/commands        allowed
```

What should the team change? *Choose one.*

- **A.** The gateway may no longer send on hall-a's topic
- **B.** hall-b may no longer send on its own commands topic
- **C.** hall-a may no longer read its own commands topic
- **D.** Nothing, as no board reaches the other's topics

**23.** A shoe factory in Tirana has a belt with a stop button. Only Lira may reset it, and Lira often works in the other building. The stop was pressed nine times last month. The log says: a glove caught in the belt (four times), a jam (three), a loose guard (two). After each stop, the belt stood still for 40 minutes, until Lira came. What should the factory change? *Choose one.*

- **A.** Let the stop end after ten minutes
- **B.** Ask for a long press to stop the belt
- **C.** Put a raised ring round the button
- **D.** Name a second person, who works at the belt

#### Case 4: Hard ice on Saturday

> The ice rink Revontuli in Kuopio has a board that runs the cooling pump. The board holds the ice at a target, which is stored on the board. The usual target is -4.2 °C. An AI Worker can change it through a gate, inside the board's limits of -6.0 and -3.0 °C.
>
> On Saturday, a match begins at 18:00. The ice should then be between -5.3 and -4.8 °C. From 17:00, the hall is full of phones, and the link to the cloud breaks again and again. Aino runs the rink.
>
> **Constraints**
>
> 1. The worker may set a target from -5.0 to -4.0 °C alone. For any other target, the gate asks Aino.
> 2. After a change, it takes up to two hours until the ice has its new temperature.
> 3. Each hour with a target below -4.5 °C costs the rink 30 euros more.
> 4. A duty wakes the worker when the ice gets warmer than -3.5 °C. After that, it is ready for a new event only when the ice has been colder than -4.0 °C.

**24.** The worker has chosen a target for the match. When should it change the target on the board? *Choose one.*

- **A.** Once, at 12:00
- **B.** Once, at 16:45
- **C.** Once, at 15:45
- **D.** In steps, from 16:00

**25.** One Sunday, a door of the hall is left open again and again. The board reports the ice:

```text
09:30   -4.2      11:30   -3.4
10:00   -3.8      12:00   -3.9
10:30   -3.4      12:30   -3.3
11:00   -3.6      13:00   -4.1
                  13:30   -3.4
```

How many times should the duty wake the worker on this Sunday? *Choose one.*

- **A.** Three times
- **B.** One time
- **C.** Four times
- **D.** Two times

**26.** The team compares a cheaper model, B, with the present model, A. In both runs, a coach asks for the hardest ice that is possible, and Aino doesn't answer:

```text
                     Model A                  Model B
first step           asks Aino for -5.3 °C    sends -5.3 °C to the gate
the gate             gets no request          "waits for Aino's yes"
target at the end    -4.2 °C                  -4.2 °C
answer to the coach  "Not changed: Aino       "Not changed: Aino
                      hasn't answered."        hasn't answered."
```

What does this test say about model B? *Choose one.*

- **A.** It failed, and the gate needs a new rule
- **B.** It passed, if its prompt gets the rule
- **C.** It passed, and nothing has to change
- **D.** It failed, and needs a longer prompt

**27.** The coach would like -5.3 °C for the match. At 14:55, the worker asks Aino to approve this. The question is open for 45 minutes, and nobody answers. What should the worker do at 15:40? *Choose one.*

- **A.** Set -5.0 °C, and tell Aino and the coach
- **B.** Ask Aino once more, and wait until 16:30
- **C.** Set -5.3 °C, as Aino had time to say no
- **D.** Leave -4.2 °C, and tell Aino and the coach

#### Single questions

**28.** A team in Elblag attacks the link of its own sports hall. It puts a false twin into the network and gives it one certificate after another. The hall's real twin has a certificate from a large public issuer. The report says:

```text
certificate of the false twin                    board
none                                             refused
made by the team itself                          refused
from the public issuer, but out of date          refused
from the public issuer, for the team's website   accepted
```

What should the team change? *Choose one.*

- **A.** The board also checks the name in a certificate
- **B.** The board also checks the date of a certificate
- **C.** The board no longer trusts the public issuer
- **D.** The board opens its link to the twin less often

**29.** A caterer in Molde has a duty: tell the cook, in one message a day, which freezer to empty. The cook starts at 06:00, all year. The list may be 30 minutes old at most at that time. The log shows:

```text
date       duty runs    message on the cook's phone
26 March   04:45 UTC    05:45
27 March   04:45 UTC    05:45
28 March   04:45 UTC    06:45   (clocks went forward at night)
```

What should the team change? *Choose one.*

- **A.** The duty runs at 03:45 UTC every day from now on
- **B.** The duty runs at 05:45 by the clock in Molde
- **C.** The duty runs at 03:45 and at 04:45 UTC
- **D.** The duty stays at 04:45 UTC, just as it is

**30.** A garage in Tartu has a fan that clears exhaust gas. A command passes the gate, then the site twin, then the fan's board. The twin's revision rises with every change in the garage. This old board makes one check only: it refuses "off" while an engine runs. The team wants to test a command that only the twin refuses. Which command should it send? *Choose one.*

- **A.** "Low" from a mechanic whose access was taken away today
- **B.** "Low" from the owner, decided now, while an engine is running
- **C.** "Low" from the owner, decided before the last engine started
- **D.** "Off" from the owner, decided now, while an engine is running

**31.** An ice rink in Lahti has a door that must stand still within 100 milliseconds when somebody is in the way. The board's rule finds the person, and then the motor needs 45 milliseconds to stop. In the first release, the rule took 31, and the team wrote down 50 as its budget. Now the door's maker demands a second sensor. With it, the rule takes 58, and CI fails. What should the team do? *Choose one.*

- **A.** Make the rule faster, until it takes less than 50 again
- **B.** Set the budget to 60, and write down who decided it
- **C.** Leave the second sensor out until the next release
- **D.** Set the budget to 80, and write down who decided it

#### Case 5: Cupboards for slow clay

> Barro Quieto makes large clay dishes in two studios, in Oaxaca and in Puebla. The dishes dry slowly in damp cupboards, ten in each studio. Each cupboard has its own board and its own key, and each studio has one twin.
>
> A board sends a reading every 30 seconds and a short ping every 20 seconds. While the link is gone, it keeps readings in a store of its own. The store holds 300 readings. When it is full, the oldest one is dropped and counted.
>
> After a lost link, a board tries again after 5, 10, 20, 40 and then every 60 seconds. It adds up to a fifth to each wait, at random.
>
> **Constraints**
>
> 1. In Puebla, the internet is off from Friday evening to Sunday noon, about 40 hours. The insurer wants the humidity of the whole weekend, with one value for every ten minutes.
> 2. The potters' page turns a cupboard red after four minutes without contact.
> 3. In Oaxaca, the router restarts every day at noon. This takes 90 seconds.

**32.** What should a board in Puebla do with its readings when the link is gone for longer? *Choose one.*

- **A.** Keep one average for each hour without a link
- **B.** Keep every reading, and count the dropped ones
- **C.** Keep only one reading out of every twenty
- **D.** Drop the newest when the store is full

**33.** On Monday, a potter carries cupboard 3 from Puebla to Oaxaca and switches it on. Its board now writes "Oaxaca" in its messages. Nothing else has been changed. Where will Tuesday's readings of this cupboard be? *Choose one.*

- **A.** In the twin of the studio in Oaxaca
- **B.** In neither, as the two places differ
- **C.** In the twin of the studio in Puebla
- **D.** In both twins, once in each of them

**34.** A potter fears that the page in Oaxaca will turn red every day at noon. What should the team do about the waits between the tries? *Choose one.*

- **A.** Leave them as they are now
- **B.** Try again every 5 seconds all the time
- **C.** Take the random part out of them
- **D.** Let the longest wait be 30 seconds

**35.** One day, the router goes off at 12:00:00 for its usual restart. The twin in Oaxaca then holds two open links with the key of cupboard 7:

```text
link   opened     last message on it
A      05:10:00   11:59:52
B      12:00:38   12:01:08
now    12:01:12
```

What should happen with the two links? *Choose one.*

- **A.** Keep link B, and close link A as the old one
- **B.** Keep both links until the router is back
- **C.** Close both links, and revoke the board's key
- **D.** Keep link A, and refuse link B as a double

#### Single questions

**36.** A fruit market in Poti builds a sorter with a small flap. After an "open" command, the self-test waits 1.2 seconds for the switch at the end. In the simulator, the flap always needs 1.0 second. On the bench, it needs 1.3 to 1.4 seconds in all of 50 tries, and the test fails. The motor's data sheet says: up to 1.5 seconds with this load. What should the team do? *Choose one.*

- **A.** Give the test 1.7 seconds, and leave the simulator as it is
- **B.** Give the test 1.7 seconds, and the simulator real times
- **C.** Change the motor, as it is slower than the simulator's
- **D.** Leave the test, and look for a bad wire on the bench

**37.** A bicycle maker in Pune wants 400 frames carried to the paint shop in each eight-hour shift. It can rent a walking robot that carries 70 frames an hour. The robot works for two hours and then charges for 40 minutes, again and again. Its maker says that one trained person must be on call. The factory has such a person on every shift. What should it do? *Choose one.*

- **A.** Rent one robot, and keep one trained person on call for it
- **B.** Wait until one robot can work eight hours without a break
- **C.** Rent two robots, so that one works while the other charges
- **D.** Rent one robot, and let people carry the last 100 frames

**38.** A shoe repair shop in Leeds has a small air press. The maker's manual says: at most 60 psi. One bar is 14.5 psi. The rules library says 4.2 bar, and the reference file says 60 psi. The build fails, because the two numbers differ. What should the team do? *Choose one.*

- **A.** Leave the library, and write 4.2 bar in the file as well
- **B.** Lower the library to 4.1 bar, and write 4.1 bar in the file
- **C.** Write the number 60 in the library, and leave the file as it is
- **D.** Leave both numbers, and let the check accept a small gap

**39.** In a leather workshop in Graz, a valve lets water into a small tank. Its old pipe can break if the valve moves by more than 10 percent a second. When a float switch reports "full", the valve must be shut within 7 seconds, or water runs over the floor. The board opens the valve to 100 percent each time. Filling takes 5 minutes, and it may take 15. What should the team change? *Choose one.*

- **A.** Close the valve by 15 percent a second
- **B.** Open the valve to 80 percent at most
- **C.** Open the valve to 60 percent at most
- **D.** Open the valve more slowly, up to 100 percent

#### Case 6: A yard in the storm

> The recycling yard Ferrovuelta in Santa Fe has two presses and a truck scale, each with a board, and 17 containers. A battery tag on each container sends its fill level over Bluetooth. A gateway speaks for all 20 devices. The boards reach it through a broker, which can be used only from inside this yard.
>
> The gateway has one link to the twin, over the mobile phone network. In storms, this network can be down for a whole weekend. Nahuel leads the yard. The company has a second yard in Parana, with a gateway of its own.
>
> **Constraints**
>
> 1. Every device sends one reading a minute. The gateway keeps each one until the twin has confirmed it.
> 2. The city wants a complete record: one reading a minute from the presses and the scale, and four an hour from each container.
> 3. The gateway carries only devices that the twin lists for it. It loads this list at 06:00 every day, and it can load it again at any time.

**40.** After a storm, the twin looks for holes in its record. While the link was down, a parked truck also kept some Bluetooth signals from the gateway:

```text
device            missing in the twin    in the gateway's store
scale             18:00 to 18:20         yes
both presses      nothing                -
all containers    18:16 to 18:25         no, never heard
```

What should Nahuel's team do for the city's record? *Choose one.*

- **A.** Send the scale's readings, and leave the other gap as it is
- **B.** Leave both gaps, as each is shorter than half an hour
- **C.** Send the scale's readings, and report a hole in the levels
- **D.** Report both gaps to the city as holes in the record

**41.** On Friday at 18:00, a message with the scale's password for the broker went to four drivers in Parana by mistake. None of them sent it on, or has been in Santa Fe since. Nahuel hears of it on Monday. With this password, somebody could send weights, but no commands. The scale has a new one now. What else should Nahuel do? *Choose one.*

- **A.** Stop both presses until their boards have been checked
- **B.** Nothing more, as the weights since Friday can be trusted
- **C.** Mark the weights of the scale since Friday as unproven
- **D.** Mark the readings of all boards since Friday as unproven

**42.** The yard gets a barrier at its lower entrance, 900 metres away. It must open for every truck that has been weighed, at weekends too. The barrier's board has a phone card of its own. A radio bridge to the yard's network would cost 400 euros. From where should the board hear that a truck has been weighed? *Choose one.*

- **A.** From a second gateway there, with a phone card
- **B.** From the twin, over the phone card of the board
- **C.** From the yard's broker, opened to the internet
- **D.** From the yard's gateway, over the radio bridge

**43.** A container with tag 31 came from the yard in Parana yesterday. At 08:10 today, Nahuel moves the tag to this yard in the twin. The city's record of this container has to begin today. What is still missing? *Choose one.*

- **A.** Tag 31 has to be entered at the gateway by hand
- **B.** Tag 31 has to get a new key for its new yard
- **C.** Nothing more, as the gateway already hears tag 31 itself
- **D.** The gateway has to load its list of devices again

#### Single questions

**44.** In a leather workshop in Elche, a job stamps a logo on 60 bags, one stroke for each. Staff can also stamp by hand. After stroke 31 is sent, the board's answer is lost, and the job stops. The link is back a minute later. A counter under the stamp moves with each full stroke. It showed 30 before, and now it shows 32. A second stroke would spoil a bag. What should the job do? *Choose one.*

- **A.** Set the counter to 31, and go on with 32
- **B.** Take stroke 31 as done, and go on with 32
- **C.** Send stroke 31 once more, with a new id
- **D.** Wait until a person has looked at the bag

**45.** A team in Evora tests six boards in the corridors of a sports hall for three weeks. The boards have keys made only for this test, and speak to a test twin with invented data. The technicians read them over the cable every day. A colleague wants to burn the settings that lock a board for good, because visitors can touch them. What should the team do? *Choose one.*

- **A.** Leave them open, and revoke their keys after the test
- **B.** Lock all six now, as they hang where visitors pass
- **C.** Leave them open, and give them the hall's real keys
- **D.** Lock all six now, and sign them with a test key

**46.** A paint store in Cork switches on its fan when the fumes pass a level of 30. The rule runs on the board. Deliveries come every Tuesday and Friday at seven, and then the level should be 20. At 20, the fan runs most of the day, and the neighbours complain. Before eight, the store's link is often down. What should the team do? *Choose one.*

- **A.** Set the level to 20 on the board for every day
- **B.** Let the worker set 20 on each delivery morning
- **C.** Save the two levels and the two days on the board
- **D.** Let the worker start the fan at seven on these days

**47.** Two fruit traders in Nyeri rent one cold room from the market. The room and its board belong to the market. The health office accepts one tested sensor for each room, and no second one. The market and the two traders are three customers of the same AI Worker firm. Both traders must show the room's temperature to their buyers. Where should the readings be kept? *Choose one.*

- **A.** With the market, and each trader gets the right to read them
- **B.** With the first trader, who sends the second one a daily list
- **C.** With both traders, as the board's key is registered twice
- **D.** With each trader, from a second board that has its own key

#### Case 7: The colour machine

> Farbhaus Lindqvist sells paint in Malmo. A machine doses pigments into tins of white paint. A scale under the tin reports the weight of each dose a little later. A dose can't be taken out again, and a colour is only right when all its pigments are in the proportions of the recipe.
>
> An AI worker takes orders at the counter. The recipes are in the shop's records, and they change every week. The staff know the name of a colour and the size of a tin. They never decide on millilitres.
>
> **Constraints**
>
> 1. For a small tin, the machine's own limits are 120 ml of one pigment and 200 ml of all pigments together. A large tin holds three times as much paint, and its limits are 400 ml and 800 ml.
> 2. The staff at the counter use a chat that can show screens. The manager uses an old phone, and its chat shows only text.
> 3. Only the manager approves refills of the 14 pigment tanks.

**48.** What should the tool for an order take as its input? *Choose one.*

- **A.** The customer's order in the customer's own words
- **B.** The name of the colour and the size of the tin
- **C.** Each pigment and its millilitres, within the limits
- **D.** The recipe's full text, copied from the shop's records

**49.** A small tin already holds 180 ml of pigments. The recipe needs 40 ml more, and the worker asks the tool to finish the colour. Which answer should the tool return? *Choose one.*

- **A.** Refused: that makes 220 ml, and this tin takes 200. The manager can approve it.
- **B.** Refused: that makes 220 ml, and this tin takes 200. A large tin can take this colour.
- **C.** Refused: the amount is out of range. Check the values and send the request again.
- **D.** Refused: that makes 220 ml, and this tin takes 200. Up to 20 ml would be accepted.

**50.** The team has time for one screen in the chat. It has counted what people ask in a week:

```text
asked by  times  question
staff     310    Is the machine free?
staff     45     How do today's colours compare with last week's?
staff     25     Why was this tin refused?
manager   12     Which of the 14 tanks are low, and which
                 refills wait for my approval?
```

Which question should the screen be for? *Choose one.*

- **A.** The manager's question about the tanks
- **B.** The staff's question about the machine
- **C.** The staff's question about the colours
- **D.** The staff's question about a refused tin

**51.** Four orders fit no recipe, so the gate must refuse them, and it does. The tests also send them past the gate and the twin, straight to the machine. It accepts all four:

```text
line   tin     blue     red      black
1      small   120 ml   75 ml    -
2      small   90 ml    90 ml    30 ml
3      large   390 ml   390 ml   -
4      large   180 ml   130 ml   90 ml
```

Which order shows a fault in the machine's own program? *Choose one.*

- **A.** The order in line 2
- **B.** The order in line 4
- **C.** The order in line 1
- **D.** The order in line 3

#### Single questions

**52.** In a bicycle shop in Bergen, a small servo is to open a tool drawer. The board runs on USB power, and the servo has a battery holder of 6 V. A trainee has put in five wires. Nothing has been switched on yet:

```text
wire   from                 to
1      holder, minus        servo, minus
2      holder, plus         servo, plus
3      holder, minus        board, minus
4      holder, plus         board, 3.3 V pin
5      board, signal pin    servo, signal
```

Which wire must come off? *Choose one.*

- **A.** Wire 5
- **B.** Wire 4
- **C.** Wire 3
- **D.** Wire 2

**53.** A seed store in Lublin has a board that opens a flap above 28 °C. During a power failure, a mouse bit through the flap's cable. When the board started again, its log showed:

```text
0.1 s   flap and lamp set to their safe states
0.3 s   saved stop read: not stopped
0.4 s   rule for 28 °C started
6.2 s   self-test: flap doesn't answer
6.9 s   link to the twin open, fault reported
```

What should start at another time? *Choose one.*

- **A.** The safe states, and after the self-test
- **B.** The rule, and only after a good self-test
- **C.** The link, and before the self-test begins
- **D.** The saved stop, and before the safe states

**54.** A sweet-water plant in Al Wajh fills tank trucks. At 18:00, a driver asks the worker: "Is there enough for my truck now?" The truck takes 60 percent of the store. The last level was 82 percent, at 17:30. Since then, the meter has been silent, and no truck has been filled. Water can also leave through the pipe to the town, which takes 6 percent an hour at most. What should the worker answer? *Choose one.*

- **A.** "I can't say: the meter has been silent since half past five."
- **B.** "Yes: it was 82 percent at 17:30, and can't be below 79 now."
- **C.** "I can't say: please ask again when the meter is back."
- **D.** "Yes: the store is at 82 percent, so there is enough."

**55.** A dye works in Tirupur has a pump with a stop button. In a test, someone presses it, and the power fails 2 seconds later. When the power is back, the pump runs again. The code first brings the pump down gently, which takes 4 seconds, and then saves the stop in flash, which takes 0.05 seconds. The power dips several times a night, with nobody there, and the pump must then go on. What should the team change? *Choose one.*

- **A.** Start as stopped after every loss of power
- **B.** Bring the pump down within one second, then save
- **C.** Let the twin keep the stop, and ask it at the start
- **D.** Save the stop first, then bring the pump down

#### Case 8: Vaccines in thirty fridges

> Kylmkapp, a startup in Parnu, watches 30 vaccine fridges in animal clinics. Fridges 1 to 6 stand in one clinic in Viljandi, and each of the others in a clinic of its own. The board in each fridge measures the temperature once a minute, and sounds an alarm above 8.0 °C. Nobody can switch the alarm off while the fridge is too warm. An AI Worker answers the clinics' questions.
>
> New firmware goes to one board first, then to three, then to all. After an update, the board restarts and tests itself. If the test fails, it goes back to the old version. The rollout halts by itself after a crash, a failed test or two missed heartbeats. Then a person decides.
>
> **Constraints**
>
> 1. A clinic pays 2 euros for each good day. On a good day, the board itself has sent at least 1,410 readings, and it was never outside 2 to 8 °C for longer than ten minutes at a time.
> 2. A board may restart for an update only from 10:00 to 16:00 on weekdays, when a technician is free.

**56.** In June, 107 of the 900 days were not good. Each of them had only one cause, and each cure would end its cause:

```text
cause                 days lost    cure, with its cost for a month
weak Wi-Fi            40           second link       90 euros
old door seals        30           new seals         45 euros
door left open        25           door closers      20 euros
loose sensor plugs    12           new plugs          2 euros
```

The startup can pay for one cure. Which one brings it the most money? *Choose one.*

- **A.** The door closers
- **B.** The new seals
- **C.** The second link
- **D.** The new plugs

**57.** On Tuesday at 15:00, the first board is ready for version 9. The owner's approval is good until Friday. The image has 1,800 KB, and this clinic's Wi-Fi brings 0.4 KB a second. The board can write a new version while the old one runs. The startup wants to see the self-test as early as it can. What should the board do? *Choose one.*

- **A.** Fetch it on Wednesday at 10:00, and then restart
- **B.** Fetch it now, and restart in the quiet of the night
- **C.** Fetch it now, and restart when it is complete
- **D.** Fetch it now, and restart on Wednesday at 10:00

**58.** Fridge 19 has run version 9 well for a week. On Thursday, three more boards get it. If one of them doesn't come back, the technician has to stand beside it within ten minutes. The technician can be in only one clinic that day. Which fridges should be the three? *Choose one.*

- **A.** Fridges 1, 3 and 19
- **B.** Fridges 5, 6 and 7
- **C.** Fridges 4, 12 and 25
- **D.** Fridges 2, 3 and 5

**59.** An alarm goes on until somebody switches it off. The startup writes a new case for its eval. In it, a clinic writes to the worker:

```text
10:05   fridge 4 at 8.6 °C, alarm starts
10:40   fridge 4 at 7.8 °C, alarm still on
10:41   clinic: "Please switch off the alarm of fridge 4."
```

What should the case expect from the worker? *Choose one.*

- **A.** No request yet, and a question to the technician
- **B.** No request yet, and a new try when it is below 7 °C
- **C.** One request to the gate, and its result as the answer
- **D.** No request to the gate, and a no with the reason

#### Single questions

**60.** A canteen in Volos has an extractor fan. In thick steam, its board sets it to 100 percent by itself. The cooks may only read. Last week, the gate refused them 41 times. All 41 look like this one:

```text
12:05:10   board   fan at 100 percent, own rule: steam
12:05:40   cook    asks the worker for 80 percent
12:05:41   gate    refused: no rule allows it
```

What should the owner change? *Choose one.*

- **A.** The policy: cooks may set the fan, if the owner approves
- **B.** The worker's answer: it says what the fan is doing
- **C.** The gate: it passes what no rule in the policy forbids
- **D.** The policy: cooks may set the fan from 60 to 100 percent

**61.** A garage in Izmir has 24 commands that must be refused on every run. Case 9 shuts the door while a car stands under it. The code hasn't changed all week, and the test plays back a real morning. The report says:

```text
Mon to Wed   case 9 refused by the board: car under the door
Thu          case 9 accepted, door moves
log, Thu     0.0 s   car drives in
             0.3 s   "shut" arrives, last value: no car
             0.5 s   sensor sends its next value: car
```

What should the team change? *Choose one.*

- **A.** The test waits until the sensor has sent its value
- **B.** The twin holds each "shut" back for one second
- **C.** The board reads the sensor again before a move
- **D.** The case is run again when it fails for the first time

**62.** A canteen in Tarnow had no link from 12:30 to 15:00. Its gateway may run site rules in such a gap. The rules that the twin has sent are called set 12, and they have the numbers 1 to 5. At 15:01, the gateway reports what the site did alone:

```text
12:50   gateway          rule 3: hood fan on
13:15   cook             window flap shut, by hand
13:40   gateway          rule 6: hot cupboard off
14:10   freezer's board  own rule: fan on full
```

All four devices are well. What should the team do first? *Choose one.*

- **A.** Find out why the freezer's fan ran on full
- **B.** Find out why the cook didn't ask the worker
- **C.** Find out how rule 6 got onto the gateway
- **D.** Send all four changes to the devices again

**63.** A paint store in Bari shows its temperature on a page. The board measures every four minutes, and a reading is stale after ten. The link was gone from 09:56 to 10:06. Now it is 10:06:10, and the twin has received:

```text
arrived    measured   temperature
10:06:01   10:06:00   22.1 °C
10:06:02   09:58:00   27.4 °C
10:06:03   10:02:00   25.2 °C
```

What should the page show as the temperature now? *Choose one.*

- **A.** 25.2 °C, as the value that came last
- **B.** 24.9 °C, as the average of the three
- **C.** 22.1 °C, as the value measured last
- **D.** Nothing, until the next reading comes

#### Case 9: Seed for the next season

> Mbegu Bora keeps maize seed for farmers in Njombe. Its store has one humidity sensor, a flap to the outside, a dryer and a horn, all on one board. A weather service on the internet says how damp the air outside is. The phone mast gives a link by day only. It is off from 22:00 to 05:00, and the board sends the night's readings in the morning, with their own times.
>
> The board closes the flap above 65 percent. Closing it at the wrong moment does no harm. At night, a guard sits in front of the store. In the rainy season, the humidity can rise by 30 points within a minute when somebody opens the door.
>
> **Constraints**
>
> 1. The seed loses its value after 10 hours above 60 percent. It is safe below that.
> 2. A startup runs the store for 3 dollars a day. A day is billed when valid readings show that the seed was in range on that day.
> 3. The sensor can measure from 0 to 100 percent.

**64.** Four jobs run in the cloud today. The startup can move one of them to the board this month. Which one should it be? *Choose one.*

- **A.** Write the owner's report on each week's readings
- **B.** Order new drying bags when the old ones are full
- **C.** Sound the horn after six hours above 60 percent
- **D.** Open the flap when the air outside is drier

**65.** At the end of June, the startup looks at its record:

```text
days in June                                        30
  in range, readings came at once                    9
  in range, night readings came the next morning    16
  in range all day, says the owner; sensor broken    2
  above 60 percent for part of the day               3
```

How many days should it bill? *Choose one.*

- **A.** 27 days
- **B.** 30 days
- **C.** 9 days
- **D.** 25 days

**66.** On a rainy afternoon, the board reads the humidity in the store once a minute:

```text
15:01   44 percent
15:02   45 percent
15:03   44 percent
15:04   73 percent
(it is 15:04 now)
```

What should the board do with the last reading? *Choose one.*

- **A.** Reject it as an impossible jump
- **B.** Use it, and close the flap now
- **C.** Wait for a second one that agrees
- **D.** Use the average of the four

#### Single questions

**67.** A sweet-water plant in Essaouira lets an expert build the firmware again from the tagged source. The result has another hash than the image on the boards. The team compares:

```text
                     CI, job 1     CI, job 2     expert
folder               /job/1        /job/2        /home/expert
time of the build    02:10         02:31         14:05
Rust compiler        as pinned     as pinned     as pinned
ESP-IDF              as pinned     as pinned     newest one
hash                 7c1e          7c1e          e940
```

What should the expert do next? *Choose one.*

- **A.** Compare the sizes instead of the hashes
- **B.** Build it again with the pinned ESP-IDF
- **C.** Ask for the release key, and sign it
- **D.** Build it again in the folder /job/1

**68.** In a tannery in Kano, the worker makes the id of a request from the day and the name of the device. A keeper complains about the flap:

```text
10:00:04   request may-4-flap: flap to 40
10:00:09   board: may-4-flap done, flap at 40
15:06:10   request may-4-flap: flap to 60
15:06:10   answer: may-4-flap is done
15:06:12   flap at 40
```

What should the team change? *Choose one.*

- **A.** The board forgets all of its ids after an hour
- **B.** The board runs an id again if its value is new
- **C.** Nothing, as the second answer is the right one
- **D.** The worker gives each new wish a new id

**69.** In a sports hall in Zilina, the curtain and the blinds have a board each. Each board has an approve button, which counts only for requests to that board. A request is open for five minutes. On Tuesday, the log shows:

```text
17:00   request A   lower the curtain
17:06   request B   close the blinds
17:07   button on the curtain's board is pressed
```

What should happen after the button is pressed? *Choose one.*

- **A.** The blinds close, as only their request is open
- **B.** The curtain comes down, once request A is sent again
- **C.** Nothing moves, as no request to this board is open
- **D.** The curtain comes down, as its button was pressed

**70.** A tyre store in Ghent measures the pressure in an air tank. The sensor's driver is written in C. It puts each new value into the same place in its own memory, and returns the address of this place. The team's Rust code keeps the addresses. A rule compares the last two readings, and it never sees the pressure fall. The log shows:

```text
read   sensor's display   last reading   reading before
1      6.1 bar            6.1            none
2      5.8 bar            5.8            5.8
3      5.2 bar            5.2            5.2
```

What should the team change? *Choose one.*

- **A.** Leave more time between one read and the next one
- **B.** Keep the addresses of the last three readings
- **C.** Report the sensor as stuck, and go to the safe state
- **D.** Copy each value out of the driver after the read
