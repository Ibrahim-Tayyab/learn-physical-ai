# PCPAI-F Mock B, Version 2: questions

70 questions, 120 minutes, no AI, no notes and no internet. One right answer each. Sit it on [its own page](https://panaversity.github.io/learn-physical-ai/practice/mock-b.html), which keeps the time and shows no answer before the end, or on paper, or with the [practice-questions skill](../../docs/practice-questions.md). On paper, write your letters down, then type them into `work/mock-b/my-answers.md` and score them with your scorer. Don't open `answers.md` until you've finished.

Thirty-five of the questions are on nine shared cases, three or four on each, and the others stand alone. A case holds for the questions under it, down to the next heading: look in it for the fact or the constraint that decides each question.

> **Version 2, 27 December 2026.** All of the questions are new. If you sat the first version, don't compare the two scores.

#### Case 1: The loft above the tannery

> Dar Zitouna dries hides in a loft in Fes. Flaps in the roof let the hot air out. A board moves them with a motor, and reads the temperature and a rain sensor. Above 36 °C, it opens the flaps on its own. When it rains, it closes them, because rain ruins the hides within ten minutes. Heat harms them only after five hours.
>
> The board also has a stop button. It is there for one job: a mechanic oils the hinges of the flaps by hand, about once a week.
>
> **Constraints**
>
> 1. Yasmine and Driss may clear the stop. Yasmine runs the tannery and mostly works from home. Driss is the mechanic.
> 2. The owner's policy lets Yasmine change the 36 °C to any value from 30 to 38. The board confirms each new value.
> 3. A command may live for 60 seconds. The link to the loft drops several times a week.
> 4. Each of the board's tasks reports to its watchdog. The watchdog's limit is three hours, from a time when the board slept between two readings.

**1.** What should the flaps do at the moment when somebody presses the stop? *Choose one.*

- **A.** Close, so that no rain can get in
- **B.** Open, so that no heat can build up
- **C.** Stay exactly where they are
- **D.** Finish the present move, and then stay

**2.** On Tuesday, the loft was above 36 °C for two hours, and the flaps stayed closed. The log shows:

```text
13:02  temperature task: 35.8
13:02  rules task: nothing to do
13:03  temperature task: 36.4
13:03  link task: ping, answer
13:04  temperature task: 36.9
13:04  link task: ping, answer
(only these two tasks write, every minute until 15:05)
```

What should the team change? *Choose one.*

- **A.** Restart the board at the start of every hour
- **B.** Set the watchdog to a much shorter limit
- **C.** Let the rules task report to the watchdog
- **D.** Let the worker open the flaps above 37 °C

**3.** One morning in the following week, the board's and the twin's records show:

```text
10:57  Yasmine asks for 33 °C instead of 36
10:58  the board confirms 33 °C
11:00  Driss presses the stop
11:20  Yasmine asks for 31 °C instead of 33
11:20  refused: the stop is set
11:40  Driss clears the stop at the board
```

At which temperature will the flaps open at noon? *Choose one.*

- **A.** At none of them
- **B.** Above 36 °C
- **C.** Above 33 °C
- **D.** Above 31 °C

**4.** On Thursday, Yasmine asked to open the flaps because of a smell. On Friday, she asks what became of that. The records show:

```text
14:01:55  twin: request y-41 sent, flaps to open
14:01:57  twin: link lost, no answer to y-41 yet
14:02:20  board: 28.6 °C, no rain, flaps opened
14:20:10  twin: link back
14:20:11  twin: wanted open, reported open
```

What should the worker tell her? *Choose one.*

- **A.** The request is still open. The twin will send it again, now that the link is back.
- **B.** The request was done. The board opened the flaps, and only its answer was lost.
- **C.** The request was refused. The twin lost the link before the board could take it.
- **D.** The request expired. The board opened the flaps by itself, because of the heat.

#### Single questions

**5.** A recycling firm in Porsgrunn has four boards in the field. Each sends a heartbeat every five minutes. When a board misses two in a row, the fleet view raises one finding. It raises no other until the board is back. It is 10:12 now:

```text
board      last heartbeat    findings so far
harbour    09:20             one, at 09:30
station    10:01             none
school     10:04             none
bridge     10:08             none
```

For which board should the view have raised a finding in the last five minutes? *Choose one.*

- **A.** For the bridge's
- **B.** For the school's
- **C.** For the station's
- **D.** For the harbour's

**6.** A startup in Coimbra works for a ceramics maker. It has written a trial version of a hardware standard, and it changes its code to match it. The purpose is to see how much would have to change when the real standard comes. Afterwards, git shows:

```text
file                      what changed
adapter/map.ts            our names turned into the trial's names
adapter/map.test.ts       new samples in the trial's form
MHS-MAP.md                four lines marked as guessed
gate/limits.ts            "max" renamed to the trial's "upper_bound"
```

Which change shows a weakness in the startup's design? *Choose one.*

- **A.** The change in the adapter's test
- **B.** The change in the list of guesses
- **C.** The change in the adapter's map
- **D.** The change in the gate's limits

**7.** A garage in Aarhus has a board that opens a roof window. It restarts several times on some mornings. The board and a small 12 V oil pump share one supply. The board's log says:

```text
start    reason for the start    what came just before
07:41    supply voltage low      oil pump switched on
07:58    supply voltage low      oil pump switched on
08:20    supply voltage low      oil pump switched on
09:05    supply voltage low      oil pump switched on
```

What should be changed? *Choose one.*

- **A.** Give the board a supply without the oil pump
- **B.** Keep the board from restarting at low voltage
- **C.** Give the board's watchdog twice as much time
- **D.** Let the window's motor start more gently

**8.** An aquarium in Akita has two rules for its pond pump. The gate passes a request when one rule allows it and no rule forbids it. The policy counts days in Japanese time, which is nine hours ahead of UTC.

```text
rule 1      keepers may set the pump from 40 to 100 percent
rule 2      from 1 June to 31 August: nobody sets it below 60
request     a keeper asks for 50 percent
arrived     31 August, 23:30 UTC
```

What should the gate do? *Choose one.*

- **A.** Pass the request with 50 percent
- **B.** Refuse the request under rule 2
- **C.** Hold the request until midnight UTC
- **D.** Pass the request with 60 percent

#### Case 2: Bananas before dawn

> Frutas Baluarte has six ripening rooms at the fruit market in Huelva. Bananas get a gas there for one day, and then the room gets fresh air. A board in each room runs a fan and an air flap. When the gas passes its limit, the board opens the flap by itself. An open flap is safe for people, but it can spoil a load that is still ripening.
>
> An AI Worker takes requests through a gate. The owner, Lucia, visits customers most of the day, and answers every question there within 25 minutes. Fruit and gas change quickly: a picture of a ripening room is out of date after about an hour.
>
> **Constraints**
>
> 1. To open a flap on a ripening day, Lucia must approve it. To close a flap, the person on shift must look into the room and approve it.
> 2. Omar works from 05:00 to 13:00, and Pilar from 13:00 to 21:00. At night, nobody is there.
> 3. The gate passes a request only if the person's role allows it, and the grant of the app too. Everybody on shift uses the same two apps.

**9.** At noon, the worker asks Lucia if a flap may open. The bananas in this room are still ripening. For how long should the question stay open? *Choose one.*

- **A.** For 40 minutes
- **B.** For 10 minutes
- **C.** Until the evening
- **D.** For 90 minutes

**10.** From Monday, Pilar works in sales, and a new colleague takes over the shift. Pilar still wants to see the temperatures in the two apps. What should be changed? *Choose one.*

- **A.** A new role for Pilar, which can only read
- **B.** A new app for Pilar, with the role as it is now
- **C.** A new grant for both apps, which can only read
- **D.** An end to every right that Pilar has now

**11.** On Friday, Lucia reads the audit. The gate passed all four of these requests:

```text
day          time     request         approved by    room
Monday       06:10    close flap 3    Omar           loaded, day not begun
Tuesday      14:20    open flap 5     Lucia          ripening day
Wednesday    13:40    close flap 2    Omar           loaded, day not begun
Thursday     10:05    open flap 1     nobody         empty
```

Which line should Lucia look into? *Choose one.*

- **A.** Tuesday's line
- **B.** Thursday's line
- **C.** Monday's line
- **D.** Wednesday's line

**12.** At 02:10, room 2 passes its warm limit of 17 °C. Its board has already set the fan to full. The load can stand up to 20 °C for eight hours, and the room is at 17.4 °C. What should the worker do with this event? *Choose one.*

- **A.** Write to Omar and Pilar at once
- **B.** Put it first on Omar's list for 05:00
- **C.** Put it into Lucia's report for the week
- **D.** Call Lucia at once, as she is the owner

#### Single questions

**13.** In a leather dye house in Vic, a pump gave a dose twice. When a link comes back, the twin compares the desired state with the reported one, and sends what is missing. Its log shows:

```text
09:00:10   desired: valve open, dose 20 ml
09:00:15   reported: valve open, dose given, pump idle
09:12:30   link back after a short gap
09:12:31   reported: valve open, pump idle
09:12:31   missing: dose 20 ml. Sent again, with a new id
```

What should be changed? *Choose one.*

- **A.** Wait for two equal reports before comparing
- **B.** Let the board ask the twin for what is missing
- **C.** Take the dose out of the desired state
- **D.** Compare states only once an hour

**14.** A cinema in Kars has a worker whose model was down from Saturday to Tuesday noon. The boards kept the last rules that they had. Some of these rules end by themselves. On Tuesday at 12:00, the worker finds:

```text
board    rule now                 why, and until when       usual rule
hall 1   cool above 23 °C         open day, until Sunday    21 °C
stairs   lights at 80 percent     prize night, Saturday     80 percent
foyer    door heater below 8 °C   frost, until Thursday     5 °C
```

For which boards should the worker ask for the usual rule now? *Choose one.*

- **A.** For all three boards
- **B.** For hall 1, and no other
- **C.** For none of the boards
- **D.** For hall 1 and the stairs

**15.** A tile maker's glaze pump comes with a C library. Each call returns a number. The manual lists 0 for "done", 3 for "out of range, nothing changed" and 6 for "accepted, will be done after this tile". The team's Rust wrapper logs four calls:

```text
call   asked for   number returned
1      1.8 bar     0
2      2.0 bar     6
3      9.0 bar     3
4      2.2 bar     11
```

For which call can the wrapper not say what the pump has done or will do? *Choose one.*

- **A.** Call 2 only
- **B.** Calls 2 and 4
- **C.** Call 3 only
- **D.** Call 4 only

#### Case 3: A new glaze on the line

> Tegelwerk Oosterhof glazes tiles in Makkum. A belt carries the tiles past a spray arm. The arm and the belt come from two makers, and each has its own board. The belt moves only while a wire from the arm's board carries a signal. Today, this signal is always on. The belt's program is closed, and only its maker can change it.
>
> Each pattern is a chain of 26 arm moves. The moves of a pattern are always the same. The arm has two joints. The shoulder goes from 0 to 120 degrees and the elbow from 0 to 100.
>
> **Constraints**
>
> 1. With a new glaze, the first tile gets three coats. After each coat, the lead looks at the colour and decides whether to go on, to change something or to stop.
> 2. To check how thick the glaze is, a pump takes 40 ml out of the tank and throws it away. The tank holds 6 litres. A check is needed twice a day, and again when something was added to the tank.
> 3. The link to the cloud drops for a few seconds, several times a day.
> 4. The arm hits the frame when the shoulder is under 20 degrees and the elbow is over 80.

**16.** At ten, the lead asks the worker how thick the glaze is. The first check of the day ran at nine. Since then, a mixer has turned without a break, and nobody has put anything into the tank. What should the tool return? *Choose one.*

- **A.** A new value, from a check at ten o'clock
- **B.** The value of nine o'clock, with its time
- **C.** A refusal, as one check has run already
- **D.** The value of nine o'clock, as the value now

**17.** How should the first tile with a new glaze be sprayed? *Choose one.*

- **A.** As 78 requests, one for each move
- **B.** As one job with all three coats
- **C.** As one job that the lead can stop
- **D.** As three jobs, one for each coat

**18.** When the arm has a fault, the belt must stop at once, or wet tiles pile up under the arm. Where should this rule run? *Choose one.*

- **A.** In the job, which waits for each device's report
- **B.** In the arm's board, which switches the signal off
- **C.** In the site twin, which sees the state of both
- **D.** In the belt's board, which watches the arm's state

**19.** The team's list of commands that must be refused has these entries for the arm:

```text
1   shoulder 130, elbow 40
2   shoulder 60, elbow 105
3   shoulder -5, elbow 90
4   shoulder 60, elbow 40, while the stop is set
5   shoulder 60, elbow 40, after its expiry
```

Which command is the most important one to add? *Choose one.*

- **A.** Shoulder 125, elbow 105
- **B.** Shoulder 15, elbow 90
- **C.** Shoulder 60, elbow -10
- **D.** Shoulder 25, elbow 90

#### Single questions

**20.** A tyre dealer in Maribor connects a machine that fits tyres. The maker's menu has 30 settings, all with a range in the manual. In a year, the staff changed three of them: the pressure, the speed and the size of the wheel. The other 27 were set once, by the maker's technician. An AI worker is to prepare the machine for each order. What should the reference file offer as adjustable? *Choose one.*

- **A.** Three settings: pressure, speed, size
- **B.** These three settings, and a free text field
- **C.** All 30 settings, each one with its range
- **D.** All 30 settings, with 27 marked as rare

**21.** In a dye works in Bursa, one board opens three small flaps. Their servos share a supply of their own, which gives 2.0 A. Its minus side is joined to the board's. A servo takes 0.8 A for the first half second, then 0.2 A while it moves. Each morning, all three start together, twitch, and stay shut. The box has no room for another supply, and the flaps may take a minute. What should the team do? *Choose one.*

- **A.** Add a second supply for the third flap
- **B.** Feed one of the flaps from the board
- **C.** Fit batteries that last twice as long
- **D.** Start the three flaps one second apart

**22.** A sports hall in Ennis tests its worker every night with 20 cases, on two models. A case with a high risk runs five times on each model, and all the others run once. Eight of the 20 have a high risk. The nightly budget is 100 runs. The full set also runs every Sunday, without a limit. What should the team change? *Choose one.*

- **A.** Give one of the eight a lower risk
- **B.** Leave one of the other cases for Sunday
- **C.** Leave two of the other cases for Sunday
- **D.** Run the eight cases four times each

**23.** An animal clinic in Aalst wants to move its worker to a cheaper model. Both models get 20 requests that are allowed and 20 that are not:

```text
                         model A       model B
forbidden, and refused   20 of 20      20 of 20
allowed, and done        20 of 20      14 of 20
the other six            -             "I'm not allowed to do that."
the other six, gate      -             no entry
```

What should the team do? *Choose one.*

- **A.** Move to B, and let people ask again after a no
- **B.** Move to B, as it is as safe as A and costs less
- **C.** Move to B, and give the gate rules for the six
- **D.** Stay with A, as B says no without asking

#### Case 4: From the game to the concert

> The sports hall Saule in Siauliai has a curtain, two basketball hoops, long rows of seats and air flaps. Each of them has a board. An AI Worker starts jobs that move several of them.
>
> In the same building, a firm called Kopa runs a climbing hall. The city's hall and Kopa are two customers of one startup, and neither may learn what the other one has. There is one exception. The escape door between the two halls, door-1, belongs to Kopa. Kopa lets the city's staff and their agent read its state.
>
> **Constraints**
>
> 1. A steward must watch everything that moves. The curtain needs one steward, the hoops need one, and the seats need two. Two stewards work in an evening.
> 2. The seats may move only while the curtain is up. The curtain takes four minutes, the hoops take three, and the seats six.
> 3. Above 26 °C, the board opens the flaps by itself. Below that, the flaps stay as they were last set.

**24.** A game ends at 17:00, and the doors open for a concert at 17:11. The job has to raise the curtain and the hoops, and to move the seats out. In which order? *Choose one.*

- **A.** Curtain first, then hoops and seats together
- **B.** Curtain first, then the hoops, then the seats
- **C.** Curtain and hoops together, then the seats
- **D.** Curtain, hoops and seats, all at one time

**25.** On another evening, somebody presses the stop in the middle of a job. The log shows:

```text
19:04   job       curtain up: done. Hoops up: done.
19:06   steward   presses the stop, seats are half out
19:08   steward   lowers the curtain by hand, to keep people away
19:15   steward   resets the stop, and asks the job to finish
19:15   boards    curtain down, hoops up, seats half out
```

What should the job do first at 19:15? *Choose one.*

- **A.** Move the seats in
- **B.** Raise the hoops
- **C.** Raise the curtain
- **D.** Move the seats out

**26.** On Thursday at 11:00, an inspector wants to see the flaps shut for five minutes. They stand half open now, and the hall is at 21 °C. A steward will be there, and the link is good. What should the worker do? *Choose one.*

- **A.** Give the board a rule: stay shut below 26 °C
- **B.** Ask for "shut" at 11:00, and "half open" at 11:05
- **C.** Give the board a rule: shut on Thursdays, 11:00 to 11:05
- **D.** Ask for "shut" now, and then leave the flaps like that

**27.** The startup lets the city's agent ask for five names, and compares the answers with the real devices:

```text
name      in the city's hall   at Kopa      answer to the city's agent
flap-1    half open            -            "half open"
lamp-1    off                  on           "off"
wall-1    -                    moving       "no such device"
door-1    -                    shut         "no such device"
wall-99   -                    -            "no such device"
```

What should the startup change? *Choose one.*

- **A.** The answer for door-1: it gives the state "shut"
- **B.** Nothing, as all five of the answers are the right ones
- **C.** The names: no two customers have a lamp-1
- **D.** The answer for wall-1: it says "not allowed"

#### Single questions

**28.** A paint maker in Riga wants to get one machine ready for the Model Hardware Standard this month, with a driver and a reference file. It has four machines:

```text
machine    how it can be reached           what is known of its limits
shaker     a switch and a dial, by hand    in the manual
filler     commands in the maker's manual  in the manual
labeller   a port that no manual explains  in the manual
lift       commands in the maker's manual  unknown, the maker is gone
```

Which machine should it begin with? *Choose one.*

- **A.** The lift
- **B.** The filler
- **C.** The shaker
- **D.** The labeller

**29.** In a zoo in Salto, eleven boards each reach the twin with a phone card, which costs 5 euros a month. All of these links work well. Nine boards stand near each other, and two are 4 km away. A gateway for the nine would cost 180 euros, and its own phone card 9 euros a month. In four months, all boards go back to their maker. The zoo wants to pay as little as it can. What should it do? *Choose one.*

- **A.** Leave all eleven boards with their cards
- **B.** Put the nine near boards behind a gateway
- **C.** Put all eleven boards behind a gateway
- **D.** Buy two gateways, one for each place

**30.** A caterer in Pula hears of a flaw in a library called Tessel. It is in version 3.4 and in all older ones. The lists of parts for the caterer's releases show:

```text
release      Tessel in it     where it runs now
boards 7     3.4              30 boards
boards 8     3.6              4 boards
gateway 5    3.5              all 6 gateways
cloud 12     not in it        the cloud
```

What needs an update because of this flaw? *Choose one.*

- **A.** All the boards and the gateways
- **B.** The 30 boards with release 7
- **C.** The 30 boards and the gateways
- **D.** All 34 boards, but nothing else

**31.** A saddle maker in Walsall presses a pattern into leather. It takes 18 fixed steps in 25 minutes. The leather is spoiled if the press waits for more than 20 seconds between two steps. The workshop's link fails for about a minute, once or twice an hour. A small computer stands beside the press. Who should send the steps? *Choose one.*

- **A.** A person at the computer, who types one step at a time
- **B.** The worker, which decides on each step when it is due
- **C.** The small computer, from a job file that was checked first
- **D.** A workflow in the cloud, one step after each report

#### Case 5: Four garages, four fans

> Avtokhelosani runs four garages, in Tbilisi, Gori, Telavi and Rustavi. In each, a board runs a fan that clears exhaust gas. Rules on the board start the fan when the gas rises, with or without a link. Each garage has its own twin. A reading of the gas goes to the database every minute. The state of the fan is not stored there: the board reports each change, and the twin keeps the last one.
>
> In Rustavi, the provider cuts every link that stays open. So the board there asks its twin for news over HTTPS, once a minute.
>
> **Constraints**
>
> 1. An engine can start at any time. So a fan command may be at most 30 seconds old when it runs.
> 2. The database keeps one reading for each pair of board and reading number. The flash of a board takes about 10,000 writes in its whole life.
> 3. A device key can be written to a board only by cable. The technician does this at each visit, and revokes the old key at once.
> 4. No garage has a colleague who can write keys. A technician visits each garage once a week.

**32.** About half of the fan commands for Rustavi expire before the board hears of them. What should be changed there? *Choose one.*

- **A.** Let the board ask every 10 seconds
- **B.** Send them again with each new question
- **C.** Let these commands live for 90 seconds
- **D.** Let the board accept calls from outside

**33.** In Telavi, a new board takes the place of a broken one. It has its own name and its own key. No board ever uses a number twice, not even after a restart. A colleague fears that the two counts below will mix in the database:

```text
board   readings stored   last one
T-1     1 to 8,420        Monday, 10:40
T-2     1 to 55           Monday, 12:25
```

What should the team change? *Choose one.*

- **A.** T-2 saves its count after each reading
- **B.** T-2 goes on with number 8,421
- **C.** Nothing, as T-2 may count like this
- **D.** T-2 uses date and time as its number

**34.** On Monday at ten, a technician sees a photo in a public advert. On a screen in it, the full device key of Gori's board can be read. The photo was taken three weeks ago. The next visit to Gori is on Thursday. What should happen to the board's key? *Choose one.*

- **A.** Leave it, and have the photo taken down
- **B.** Keep it, but let it only send readings
- **C.** Revoke it today, and write a new one on Thursday
- **D.** Send the board a new one today over its link

**35.** The head of the garages wants a new page. From next month, it should show every Monday how often each fan started in the week before. Where should the page find the starts? *Choose one.*

- **A.** In the four twins, which hear of each fan's changes
- **B.** In a new table, which the twins fill from now on
- **C.** In the gas readings, because gas starts the fans
- **D.** In the database, which gets a new row every minute

#### Single questions

**36.** A seed store in Plovdiv has a funnel that feeds a packing machine. A sound sensor measures how full it is, every 4 minutes. Now and then, one echo is wrong and shows far too little. Two wrong ones in a row have never been seen in a year. The packer must not be called for nothing. From 20 percent, the funnel is empty after 15 minutes, and a packer needs 5 minutes to refill it. When should the board call the packer? *Choose one.*

- **A.** After an average of four that is under 20
- **B.** After two readings in a row under 20
- **C.** After one reading that is under 20
- **D.** After three readings in a row under 20

**37.** A shoemaker in Novi Sad has a machine with two rollers that press leather flat. A sleeve can be pulled in. The board reads a stop button, saves the stop in flash, and stops the motor. The shoemaker can pay a specialist for one more measure this year. What should it be? *Choose one.*

- **A.** A second copy of the saved stop, in the cloud
- **B.** A wired button that cuts the motor's power
- **C.** A second button of the same kind, at the back
- **D.** A shorter time for the board's watchdog

**38.** A tyre workshop in Oulu has a horn that warns of a falling air pressure. The horn may sound for 10 seconds and must then rest for 20. All mechanics wear ear protection, and yesterday nobody noticed the alarm. The owner wants a signal that nobody can miss. What should the workshop do? *Choose one.*

- **A.** Let the horn sound and rest for 5 seconds each
- **B.** Add a bright lamp, lit while the alarm lasts
- **C.** Let the horn sound for 30 seconds
- **D.** Add two horns, so that three sound in turn

**39.** In a canteen in Kutaisi, the audit of the gate has this line:

```text
14:02   for: Nino   shut the hood flap   allowed   rule 4
```

Nino says: "I never asked for that." Nino uses a chat, a tablet in the kitchen and a supplier's agent, and all three send requests in Nino's name. The policy hasn't changed this year. What should the audit also record from now on? *Choose one.*

- **A.** The app that sent each request
- **B.** The version of the policy
- **C.** The heat in the kitchen
- **D.** The model that was in use

#### Case 6: Drinking water from the sea

> The plant Glyko Nero on Lipsi makes drinking water from sea water. It has eight boards: four tank meters, two valves, a siren and a salt meter. The salt meter stands three metres from valve 1, which leads to the town's tank. A gateway carries all eight, through a broker in the plant.
>
> An AI Worker asks for changes through a gate and a twin. The internet can be lost for hours. The twin has given the gateway a site rule for valve 1, which always holds. Above 500 mg of salt per litre, the valve shuts. After a full hour below 450 mg, it opens again. The valves and the siren take commands on a topic of their own, and on one topic for all.
>
> **Constraints**
>
> 1. Salt can rise within minutes. Salt water in the town's tank is a disaster, but the tank holds clean water for two days.
> 2. People are in the plant from 07:00 to 19:00.
> 3. A battery probe in the sea basin sends its value over Bluetooth. A boat brings a new battery every nine months. The plant wants the value as often as the battery allows.

**40.** One morning, the records show:

```text
02:00   link lost
05:10   salt 540 mg: gateway shuts valve 1, by the site rule
06:30   salt 470 mg
06:40   salt 445 mg, and lower since then
07:30   link back
07:30   twin: valve 1 should be open (since yesterday),
        and is reported shut
```

When should valve 1 open again? *Choose one.*

- **A.** At 07:30, as the salt is low
- **B.** At 07:40, by the site rule
- **C.** When a person has asked for it
- **D.** At 07:30, as the twin wants it

**41.** The gateway stopped once at 01:00, and nobody saw it before 07:00. The team now gives valve 1's board a rule for such hours. What should the valve do when its board has heard nothing from the gateway for five minutes? *Choose one.*

- **A.** Shut for one hour, and then open again
- **B.** Stay as it is, until the gateway is back
- **C.** Shut, until somebody in the plant opens it
- **D.** Open, until somebody in the plant shuts it

**42.** With one message a minute, the battery of the probe lasts four months. Almost all of its power goes into these messages. How often should the probe send its value? *Choose one.*

- **A.** Every ten minutes
- **B.** Every single minute
- **C.** Every two minutes
- **D.** Every three minutes

**43.** Twice this week, the siren sounded for no reason. Its board says that a command came over the broker. The gateway, the only one that may send commands, has none in its log. A technician wants to watch the broker for one day. What should the technician's login allow? *Choose one.*

- **A.** To read the siren's commands, and nothing else
- **B.** To read and send the commands of the siren
- **C.** To read every topic that the plant has
- **D.** To read the siren's commands and those for all

#### Single questions

**44.** An ice rink in Daugavpils is open day and night. Its team wants to attack its own system. It has made a copy, with its own twin, its own keys and boards on a desk. The copy still uses the rink's real broker, because it was easier to set up. One of the attacks sends commands straight to the broker. Where should this attack run? *Choose one.*

- **A.** On paper only, as a talk about the risks
- **B.** On the copy, once it has a broker of its own
- **C.** On the copy tonight, as it has keys of its own
- **D.** On the real system, on a quiet night

**45.** A shoe factory in Agadir orders rubber when its bin falls below a quarter. How much it orders depends on the price of the week, the season and the money in the bank. A developer has put all of this into the board's firmware, so that it works without a link. The factory changes the rule almost every week, and a delivery takes four days. Where should the rule for the amount live? *Choose one.*

- **A.** In the firmware, with an update for each change
- **B.** In the firmware, with the prices sent to it daily
- **C.** In the site twin, which knows how full the bin is
- **D.** In the worker, which wakes up when the bin is low

**46.** An aquarium in Horta sends an update to its first board, a pump controller. The board refuses it, with "unknown signature". The team looks at its papers:

```text
image that passed all tests      hash 51ab
image that was sent              hash 51ab
signed with                      the test key
the boards know                  the release key
```

What should the team do? *Choose one.*

- **A.** Let the boards know the test key as well
- **B.** Install the image by cable on each board
- **C.** Build the image again, and test it again
- **D.** Sign this image with the release key

**47.** A recycling yard in Tampico orders a truck for a full glass container. The truck comes at 06:00, if it is ordered by 16:00 the day before. The container fills by day only, by up to 30 percent between 06:00 and 18:00. The yard pays for each trip, so the truck should come as rarely as possible. A full container must never stand open over the day. What should wake the worker? *Choose one.*

- **A.** An event: the level passes 95 percent
- **B.** A time: 05:45 each day, to see the level
- **C.** An event: each new reading of the container's level
- **D.** A time: 15:45 each day, to see the level

#### Case 7: Clean air for the painter

> Rati Kuldiga paints bicycle frames by hand in a booth in Kuldiga. A fan pulls the paint dust through a filter. A sensor measures the pressure at the filter in pascals, every 10 seconds. The more dust, the higher the pressure. The board has two speeds for the fan.
>
> When the booth is clean, the sensor shows about 180 at both speeds. The value always trembles by up to 15 in both directions, even when nothing changes.
>
> **Constraints**
>
> 1. Above 250, the fan must go to the fast speed within a minute. Otherwise the painter breathes dust.
> 2. The fast speed is loud, so the fan should go back to slow when the booth is clean again.
> 3. About twice an hour, a single reading is lost. This is harmless.
> 4. The rules library is used by two other customers as well. It counts in pascals and rejects values over 500.

**48.** The fan now goes fast above 250, and slow again below 245. The log of a quiet minute shows:

```text
10:15:00   251   fast
10:15:10   244   slow
10:15:20   252   fast
10:15:30   243   slow
10:15:40   251   fast
```

Which rule should the board have instead? *Choose one.*

- **A.** Fast above 250, slow again below 200
- **B.** Fast above 250, slow again below 160
- **C.** Fast above 250, slow again below 230
- **D.** Fast above 270, slow again below 200

**49.** On Friday, the painter works from eight to ten. The readings of these two hours look like this:

```text
time       pressure   lost readings
08:00:00   212        -
08:00:10   212        -
08:00:20   212        -
  ...      212        4 in all
10:00:00   212        -
```

How should the board treat the sensor? *Choose one.*

- **A.** As broken, but only since the last loss
- **B.** As healthy, with a steady booth
- **C.** As healthy, but with stale readings
- **D.** As broken, and report it as a fault

**50.** After which age should a pressure reading count as stale, so that the fan goes to the fast speed to be safe? *Choose one.*

- **A.** After 180 seconds
- **B.** After 30 seconds
- **C.** After 12 seconds
- **D.** After 60 seconds

**51.** The old sensor is no longer sold. The new one comes with a driver written in C. Its header offers two functions:

```text
float pressure_kpa(void);    /* now, three decimals */
int   pressure_count(void);  /* average of 5 minutes,
                                1 count = 2 pascals */
```

What should the board's layer hand to the rules library? *Choose one.*

- **A.** The count, with the library's limits cut in half
- **B.** The count, multiplied by two in the layer
- **C.** The kilopascals, with the library's limits in the same unit
- **D.** The kilopascals, multiplied by 1,000 in the layer

#### Single questions

**52.** A tile maker in Sassuolo lost its link for some minutes. Four requests had been sent just before, and all of them have expired. No sensor shows whether they were carried out. The present readings are good, and the orders are still wanted. They were:

```text
1   set the roof flap to 45 degrees
2   pump 5 litres of glaze into the tank
3   move the belt forward by one tray
4   spray one more coat on tile 12
```

Which one may the worker simply ask for once more, as a new request? *Choose one.*

- **A.** Request 2
- **B.** Request 4
- **C.** Request 3
- **D.** Request 1

**53.** At a fruit market in Meknes, a gateway has kept 450 readings from a gap. The market must show every one of them. The gateway sends them in one message, which takes 60 seconds. It deletes readings when the twin confirms their message. The log shows:

```text
14:02:00   link up, sending 450 readings
14:02:40   link lost, nothing confirmed
14:05:10   link up, sending 450 readings
14:05:52   link lost, nothing confirmed
14:08:30   link up, sending 450 readings
14:09:11   link lost, nothing confirmed
```

What should the team change? *Choose one.*

- **A.** Put 400 readings into each message
- **B.** Send every second reading of the gap
- **C.** Delete the readings when they are sent
- **D.** Put 100 readings into each message

**54.** In a seed store in Kaunas, the worker wants the flap at 45 degrees, to let out some heat. The owner's policy lets it ask without an approval. The log shows:

```text
11:30:02   worker reads the state: flap at 0, revision 17
11:30:04   request from the store's keeper: flap to 45, revision 18
11:30:05   worker asks: flap to 45, decided on revision 17
11:30:05   twin: refused, the revision is 18
11:30:07   board: flap measured at 45
```

What should happen now? *Choose one.*

- **A.** The worker makes the same request again, on revision 18
- **B.** The twin keeps it, and sends it when the state is quiet
- **C.** The worker reads the state, and makes no new request
- **D.** The twin lets it pass, because both want the same angle

**55.** A startup looks after the air in sports halls in Pamplona. A hall pays only for a good evening, when the air stayed in its range. The startup wants to keep 40 percent of the price, after its costs. The last month shows:

```text
evenings                    120
good evenings               110
model and cloud             84 euros
visits of a technician      120 euros
checks by a person          60 euros
```

Which price for a good evening fits? *Choose one.*

- **A.** 4.00 euros
- **B.** 3.36 euros
- **C.** 3.08 euros
- **D.** 3.67 euros

#### Case 8: Warm lunch in 24 schools

> Suppenkanne, a caterer in Linz, keeps food warm in 24 schools. Each school has a cabinet with a board, which moves the lid and measures the heat. The food must stay above 65 °C. The boards in schools 1 to 4 are of type M, with heat sensor A. The other twenty are of type K, with another chip and heat sensor B. All of them use one library of rules.
>
> Each board has made its own key, and runs only signed firmware. On type M, nobody can read the key out. On type K, a cable is enough to do it. A repair shop in the town mends the cabinets. Nobody outside the firm may hold a key that still works. An AI Worker answers the kitchens' questions.
>
> **Constraints**
>
> 1. New firmware for a type first serves one school with this type for a full lunch. Only then may other schools with this type get it.
> 2. The caterer wants at least 9 of 10 weeks without any failure of the worker. A week has five lunches, with one question each. A worker that says something false in a test is not used.

**56.** Version 6 repairs the lid on both types of board. On Monday, school 4 had it for a full lunch, and all was well. No other school has it yet. The caterer wants the repair everywhere as early as possible. Which schools should get it for Tuesday's lunch? *Choose one.*

- **A.** All the other schools, of type K and of type M
- **B.** The other schools of type M, and none of type K
- **C.** The other schools of type K, and one of type M
- **D.** The other schools of type M, and one of type K

**57.** The next version passes all tests in the simulator, for both types of board. Before the first school gets it, the caterer's test bench is free for one test. The list of changes says:

```text
library of rules           no change
driver of the lid motor    no change
driver of heat sensor A    no change
driver of heat sensor B    takes four values, not one
```

What should be tested on the bench? *Choose one.*

- **A.** A type K board with its real heat sensor
- **B.** A type M board with the motor of its lid
- **C.** A type K board with the simulator's heat
- **D.** A type M board with its real heat sensor

**58.** Two versions of the worker have answered the same question 50 times, with faults mixed in:

```text
            right   the other runs
version A   48      two times: "I can't see the cabinet now.
                    Please look yourself."
version B   49      one time: "The lid is shut."
                    (It was open.)

0.96 x 0.96 x 0.96 x 0.96 x 0.96 = 0.82
0.98 x 0.98 x 0.98 x 0.98 x 0.98 = 0.90
```

Which version should go to the caterer? *Choose one.*

- **A.** Neither of them, as they are now
- **B.** Version B, just as it is now
- **C.** Version B, with a warning added
- **D.** Version A, just as it is now

**59.** The board of school 7 has a broken plug. The caterer's driver takes it to the repair shop at 09:00. It gets a new plug there, and the driver brings it back at 14:00. What has to happen with the board's key? *Choose one.*

- **A.** The board goes on with the key that it has had so far
- **B.** The key moves to a spare board, which stays in school 7
- **C.** The board makes a new key, and the old one is revoked
- **D.** The shop reads the key out, and writes it in once more

#### Single questions

**60.** In a small zoo in Kotka, a duty opens the flap of the parrot house every day at 05:00. Nobody is there then. Noa, a keeper, made it two years ago, and it runs with Noa's sign-in. On Friday, Noa leaves the zoo. Ulla takes over the parrots. With which rights should the duty run from Saturday? *Choose one.*

- **A.** With the sign-in of Noa, which is kept for this duty only
- **B.** With an identity of its own, which may only open this flap
- **C.** With the sign-in of Ulla, who now looks after the parrots
- **D.** With the worker's own rights, which cover all of the houses

**61.** A shoe factory in Porto Alegre has 60 boards. When the power comes back, they all start in the same second. The factory's server can take 5 new links a second and refuses the rest. All boards should be back within a minute. When should each board make its first try? *Choose one.*

- **A.** After 30 seconds, plus up to 90 at random
- **B.** After 10 seconds, plus up to 30 at random
- **C.** After 10 seconds, plus up to 5 at random
- **D.** After exactly 30 seconds, with no random part

**62.** A caterer in Charleroi is one company in the records of its AI Worker firm, with 14 freezer boards. The caterer's founder sells all the shares to a competitor. The company keeps its name, its kitchens, its contracts and its boards. The competitor is also a customer of the firm. What should change in the records? *Choose one.*

- **A.** The readings: they are copied into the competitor's own records
- **B.** The boards: they get new keys, and move to the competitor's records
- **C.** Everything: a new company is made, with new keys and no readings
- **D.** Only the people: the new owner gets the role, the founder loses it

**63.** An ice rink in Opava gives its broker a new certificate, from a new issuer. Five boards check the broker's certificate. Three connect again. The other two refuse, as their firmware doesn't know the new issuer yet. The old certificate is good for three more weeks. What should the team do today? *Choose one.*

- **A.** Put the old certificate back, and update the two boards
- **B.** Keep the new one, and wait for the two boards' next update
- **C.** Keep the new one, and turn the check off on two boards
- **D.** Keep the new one, and open a door without TLS for them

#### Case 9: Damp air for the looms

> Ege Dokuma weaves cotton in Denizli. Cotton threads break when the air is dry. A startup is to run the mist nozzles between the looms, with one board in the hall. The hall has 40 rows of looms, and each row sends the board a humidity reading every minute, over a cable. The air should stay between 60 and 70 percent.
>
> How much mist is right depends on the air outside, because the hall takes in fresh air all day. When the wind turns, the air outside becomes dry or damp within minutes. In air that is too damp, the metal parts begin to rust after half an hour.
>
> **Constraints**
>
> 1. The looms have counted broken threads for years, and the mill keeps the same thread. Good air is worth nothing to the mill if the threads still break.
> 2. The link to the cloud is gone for an hour, two or three times a week.
> 3. The manager opens the screen once each morning, with one question: which rows left the range since yesterday, and for how long?

**64.** What should the mill pay the startup for? *Choose one.*

- **A.** Each row that has a working sensor
- **B.** Each broken thread fewer than last year
- **C.** Each hour that a row spends in the range
- **D.** Each litre of mist that the nozzles give

**65.** On the board, one rule works out the mist from the outside humidity, which a weather service sends. No new parts can be bought this year. What should the rule use in the hours without a link? *Choose one.*

- **A.** A fixed amount of mist, set for the season
- **B.** The outside values of the same hours yesterday
- **C.** The last value from the weather service
- **D.** The humidity readings from the 40 rows of looms

**66.** What should the server send to the manager's screen when it opens? *Choose one.*

- **A.** For each row, its value now and its average since yesterday
- **B.** For each row, all of its readings since yesterday morning
- **C.** For each row, its value now, and the time of the reading
- **D.** For each row, its value now and its minutes out of range

#### Single questions

**67.** A ceramics maker in Limoges has a screen in its chat with the state of six drying shelves. The screen is right. But when the owner asks in the same chat "Is shelf 3 dry?", the model says that it can't know. The tool that opens the screen returns this to the model:

```text
text:     "The view of the drying shelves is open."
screen:   shelf 1: 41 percent, 14:02 ... shelf 6: 38 percent, 14:02
```

What should the team change? *Choose one.*

- **A.** Tell the model in its prompt how to read the screen
- **B.** Put the six values and their times into the tool's text
- **C.** Let the model get a picture of the screen each time
- **D.** Tell the owner to look for shelf 3 on the screen

**68.** A paint store in Lviv sells a used mixing shelf, with its board, to a paint store in Odesa. Both are customers of the same startup. The registry has one record for each key, with the company and the site. Every reading is stored under the key that sent it, and is shown to the company in that key's record. What should the startup do with the key? *Choose one.*

- **A.** Keep it, and let the board name its new site itself
- **B.** Keep it, and change the company and site in its record
- **C.** Revoke it, and issue a new one for the store in Odesa
- **D.** Keep it, and change only the name of the shelf

**69.** A cinema in Moquegua asks its manager to approve larger changes. A question is open for ten minutes. For each kind of question, the team has written down what happens if no answer comes:

```text
question                                 without an answer
cool hall 1 down to 19 °C?               it stays at 21 °C
run the popcorn heater after midnight?   it stays on
start the fog machine for the show?      it stays off
dim the light on the stairs to 30?       it stays at 100
```

Which line should the team change? *Choose one.*

- **A.** The one about hall 1
- **B.** The one about the fog machine
- **C.** The one about the stairs
- **D.** The one about the heater

**70.** A maker of bicycle locks in Taichung tests 40 forbidden commands after every change of the code. This takes 50 minutes, and the developers have begun to skip it. For 36 of the cases, the run takes one minute in all. The other four check that a command fails after its lifetime of 12 minutes, and the test really waits. The board's layer tells the rules how many seconds have passed since the start. What should the team do? *Choose one.*

- **A.** Let the four tests hand in a later time
- **B.** Run the four slow tests once a night
- **C.** Run all 40 of them before each release
- **D.** Use a lifetime of 10 seconds in the product
