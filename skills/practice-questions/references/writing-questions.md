# Writing new questions

Use this when the learner asks for more practice questions or a new mock. You write the whole set and its key **before** the learner sees any of it, save both, and run `validate` until it passes. The verdicts then come from the saved key, never from a judgement made after the learner answers.

## Where to save

- **More questions for a step:** `step-NN-<name>/work/extra/set-N/questions.md` and `answers.md` (the next free N).
- **A new mock:** `step-32-timed-practice/work/mock-c/` (then `mock-d/`, and so on), with `questions.md` and `answers.md`. Its sitting answers go in the same folder (`my-answers.md`).

## What to write about

**Never ask the learner what to cover.** The scope is already set:

- **A step's set** covers only that step's topics: its **What you will learn**, **Key concepts** and **The rails**, and the lessons and docs its **Learn first** section names, tagged with the PCPAI-F domains and objectives the step's own answers use. Take each right answer from what those say, and link the lesson in the answer's **Read:** link. Test the ideas the existing questions cover least, and never copy or lightly reword an existing question.
- **A mock** is the whole PCPAI-F exam: 70 questions in the guide's domain counts (Domain 1: 5, Domain 2: 8, Domain 3: 10, Domain 4: 8, Domain 5: 6, Domain 6: 9, Domain 7: 7, Domain 8: 7, Domain 9: 5, Domain 10: 5), every objective covered, in mixed order: put a few single questions after each case, and don't give three single questions in a row the same domain. Take the objectives from `exam/pcpai-f-guide.md`, and link each answer to the step it comes from, as Mock A and Mock B do (`Read: [Step 5, Key concepts](../../../step-05-devices-on-the-network/README.md#key-concepts)`; a new mock's folder is one level deeper than theirs).
- **The ask (number of questions):** 10 by default for a step, or what the learner asks for, up to 20 a set.

The domains' and objectives' names are word for word as the exam guide and the bootcamp's own answers write them, for example *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board)*: copy them from an existing answer or the guide.

## The questions file

Open with these lines, then the questions:

```markdown
# Extra practice questions: step NN, set N        (or: # Generated Mock C)

> 🤖 Claude-written on <date> for extra practice. Its keys haven't been checked by an expert: if one looks wrong, check the lesson it names.
```

Each question:

```markdown
**N.** <a short scenario at a store, a line or a site, at a moment of decision, then the question> *Choose one.*

- **A.** <option>
- **B.** <option>
- **C.** <option>
- **D.** <option>
```

Like the bootcamp's own questions, a few may show an exhibit (a small table: a serial log, a reference file, a message, a list of approvals), ask for a calculation (the age of a reading, a rate limit, an expiry), or ask for the right order (options such as `3, 1, 2, 4`). Each still has four options and *Choose one.* or *Choose two.*

### Questions that share a case

Exams in this style can also ask several questions on one longer case. Write about half of a set this way when it has eight questions or more, and the rest as single questions. In a step's set, put the cases first. In a mock, put a few single questions after each case, under their own `#### Single questions` heading:

```markdown
#### Case 1: <a short title>

> <the case: who it is about, what they have built, what is going on, in 80 to 210 words>
>
> **Constraints**
>
> 1. <a limit that holds for every question>
> 2. <another>

**1.** <this question's own facts, then what it asks> *Choose one.*

- **A.** ...

**2.** ...

#### Single questions

**5.** ...
```

- **The case must decide the answer.** For each question, name the one fact or constraint *in the case* that decides it, and the option that would be right if that fact were different. If no option would, the question doesn't need its case: rewrite it, or make it a single question.
- **Hide the case and read the question again.** If you can still pick the right answer with confidence, move the deciding fact out of the question and into the case.
- **Don't print the deciding fact twice.** The question doesn't repeat it, and neither does another question's text.
- **Three to five questions on a case,** each on a different decision, and never one whose answer gives away the next.
- **The answer names the fact:** "The case says the report is due within the hour (constraint 2), so ...".

## The answers file

```markdown
**N. B.** <why B is right, in one or two sentences>. <why each other option is wrong, naming it: (A) ..., (C) ..., (D) ...>. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board). Read:* [<lesson or section title>](<a link copied from a step README>)
```

A choose-two answer is written `**N. A, D.**`. The **Read:** link goes to a book lesson linked in a step README (copied, never invented), or a step section.

## The style rules (the same as the bootcamp's own questions)

- **Scenarios from many kinds of physical work** (a cold store, a packing line, a greenhouse, a warehouse floor), not only Sunrise Bakery, so the idea transfers.
- **Four options, one right** (two for *Choose two*), and every wrong option a mistake a builder could really make: a limit in a prompt instead of on the board, a command queued while a device is offline, an old reading taken as fresh, a tenant taken from tool input, certificate checks skipped "for testing", an approval not bound to the revision, a gateway that takes commands from the local network. No joke options, and none that argue against themselves.
- **No giveaways.** The right answer is the longest option in no more than about a quarter of the questions, and not the shortest much more often. "Always", "never", "because", "since" or a two-part "X, and Y" shape must not mark the right or wrong options. Spread the right letters across A to D.
- **Plain English,** short sentences, for learners who may read English as a second language.
- **Safe answers only.** The right answer never weakens a limit, a stop or a safe state, and never moves a device while a person could be hurt.
- **MHS honestly.** Never write a question whose answer depends on an MHS specification: none is published. Ask what Anthropic and Arm have described, and how to build toward it behind one adapter.
- **Never invent a URL.** Every book link is copied from a step README or a mock.
- **Never copy** a question from the steps, the two mocks, or another program's questions.

## Before the first question

Run `validate` on the folder (`--mock` for a mock). If it says NOT READY, fix every problem in the files and run it again. Then tell the learner: how many questions, that they are Claude-written with keys not checked by an expert, and that a key they doubt is worth checking against the lesson it names.
