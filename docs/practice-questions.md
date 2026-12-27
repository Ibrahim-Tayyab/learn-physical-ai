# The practice-questions skill

The **practice-questions** skill (in [`skills/practice-questions/`](../skills/practice-questions/)) comes with your fork, in `.claude/skills/` for Claude Code and `.agents/skills/` for Codex and OpenCode. Ask for it by step:

```text
Practice questions for step 11.
```

**Without an AI:** every step's questions also have [their own page](https://panaversity.github.io/learn-physical-ai/practice/), and so do the two mocks. A case stays on the screen beside its questions, and you see the answer and the reasons after each one (in a mock, only at the end). A step's page also gives you the two lines for `NOTES.md`. Use the page to answer, and the skill when you want an explanation, more questions or the book's quizzes.

## How it works

1. It finds the step's PCPAI-F questions (twelve in each of steps 1 to 29, ten in each of steps 30 to 32).
2. It asks them one at a time, exactly as written, and waits for your letter. A question that belongs to a case comes with its case.
3. It says whether you are right, why, why each other option is wrong, and the objective it practises.
4. It never shows the next question, or any answer, before you have answered.
5. At the end you get your score by PCPAI-F domain and two lines for the step's `NOTES.md`: `Practice: 9 of 12 (1 B, 2 D, 3 A, …)` and `Missed: 4 (Domain 3, 3.2, re-read Key concepts), …` ([the layout](notes-template.md)).

The practice questions aren't graded. Answer each on your own first: the point is to find what you don't know yet. Step 30 draws a timed diagnostic from them, and step 31 a pace drill, to find your weak objectives.

**In the chat tab.** If you aren't at your clone, upload `skills/practice-questions-skill.zip` in **Settings → Capabilities**, turn on code execution, and start a new chat; it works the same way, with the step's README attached. Sit the mocks on their own pages, on paper or in a session in your fork, not in the chat tab, because it can't save your answers in your fork.

## More questions, and a new mock

- **New questions.** Ask for more ("write 10 more questions for step 7") and Claude writes a set on that step's content only, with its key written first and checked by code before you see a question. They are Claude-written, and their keys aren't checked by an expert.
- **A new mock.** Ask for one and it writes 70 questions in the exam's domain counts, saved in `step-32-timed-practice/work/mock-c/`, and runs it timed. A generated mock never counts toward step 32's readiness gate.

## The two mocks, timed

It can run step 32's **Mock A** and **Mock B** as timed sittings: 70 PCPAI-F questions in 120 minutes each, Mock B at least two days after Mock A. Say "Sit Mock A now" when you are ready; it shows no question before the sitting starts, gives no verdict or help until it ends, and writes your answers to `step-32-timed-practice/work/mock-a/my-answers.md` (and `work/mock-b/`) for your scorer. You may also sit a mock with every AI app closed, on its own page ([Mock A](https://panaversity.github.io/learn-physical-ai/practice/mock-a.html), [Mock B](https://panaversity.github.io/learn-physical-ai/practice/mock-b.html)) or on paper. The page keeps the time, and at the end it gives you the lines to copy into the same file.

---

[Back to the README](../README.md) · [PCPAI-F exam guide](../exam/pcpai-f-guide.md)
