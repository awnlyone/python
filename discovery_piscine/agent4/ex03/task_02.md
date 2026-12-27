# Study Helper

## Task Name
Study Helper

## Context
I study technical topics every week, like Azure Fundamentals (AZ-900) and the AI course at 42, and I end up with long notes. I need to review them quickly and test if I really understood before an exam or an evaluation.

## Input
My study notes, pasted in the terminal. They can be messy and have many lines.

## Expected Output
A review sheet of 220 words maximum, with these labels in this order:
- SUMMARY: 3 to 5 short bullets
- KEY TERMS: 2 to 4 terms with a simple meaning
- QUIZ: 3 questions
- ANSWERS: 3 answers with a short reason

Simple words and short sentences, in the same language as my notes.

## Constraints
- Use only what is in my notes, and never add outside facts. This is the most important rule, because if the AI adds something wrong I will study it as if it is true.
- If something in my notes looks wrong or unclear, say it in a CHECK: line and do not change it silently.
- Questions must test understanding, not only memory.
- No greeting, no conclusion and no Markdown symbols.

## Example
**Input:**
IaaS = rent servers, you manage the OS. PaaS = you only manage your app and data. SaaS = ready software, like Outlook. Pay as you go means you pay only for what you use.

**Ideal output:**
SUMMARY:
- IaaS, PaaS and SaaS are 3 ways to use the cloud.
- The difference is how much you manage yourself.
- With pay as you go, you pay only for what you use.

KEY TERMS:
- IaaS: you rent servers and manage the operating system
- PaaS: you manage only your app and data

QUIZ:
1. You want to deploy an app without managing the operating system. Which one do you choose?
2. Why is Outlook an example of SaaS?
3. When does pay as you go save money?

ANSWERS:
1. PaaS, because you only manage your app and data.
2. It is ready software that you just use.
3. When you do not use the service all the time.

---

## Tool 02

**Prompt used to generate tool_02.py:**

I used Claude to write the code:

```
Based on my working tool_01.py, write tool_02.py, following my task_02.md.
Keep the same structure, and change only the prompts, the input message and the
output marker.

- Input: I paste study notes in the terminal, with many lines, and type END on a
  new line to finish. If I paste nothing, show a clear error and stop.
- System prompt: a study helper that answers with exactly these labels in this
  order: SUMMARY (3 to 5 bullets), KEY TERMS (2 to 4), QUIZ (3 questions),
  ANSWERS (3, each with a short reason). 220 words maximum.
- Rules: use only my notes, never add outside facts, add a CHECK: line if
  something looks wrong, answer in the language of the notes, no Markdown.
- Model openai/gpt-oss-120b, temperature 0.3, because I want it to stay close to
  my notes.
- Output: print it, and put it in dashboard/index.html between
  TOOL_02_OUTPUT_START and TOOL_02_OUTPUT_END. Find the dashboard from the folder
  of the script, escape HTML symbols, and make it work many times in a row.
```

**How this prompt differed from the one you wrote in Exercise 01 and why:**

The first prompt said what I wanted but not the details, so things broke. This one starts from a script that already works and says exactly how the input ends, how the output looks, which model to use and what to do when there is an error. That is why the script worked in the first version.

**How this tool complements the first one in your daily life (2 sentences):**

The first tool shows me which skills are missing when I apply for a job, and this one helps me learn them faster. One helps me get the interview and the other helps me be ready for it.

---

## Dashboard

**Prompt used to generate the dashboard design:**

```
Create a complete dashboard/index.html with its own style.css for my AI toolkit.

Content:
- Header with my name, Awn Ersheidat, and this tagline: "Two small agents that help
  me get my first job and pass my exams."
- Two tool cards side by side: Cover Letter Writer and Study Helper. Each one has
  its name, a short description, the command to run it, and a place for the output.
- My SKILLS.md collection with 6 cards: Journalist, HR Recruiter, Communications,
  Sales, Cover Letter Writer and Study Helper, each with a one-line description.

Design: clean and easy to read. Dark green header with a yellow detail, light
background and white cards. My 2 personal files have a light yellow background so
they stand out. On a phone, everything goes in one column. No external fonts or
libraries, so it works offline.

In the Tool 01 card, add the lines <!-- TOOL_01_OUTPUT_START --> and
<!-- TOOL_01_OUTPUT_END --> where the output should appear. Do the same in the
Tool 02 card with TOOL_02_OUTPUT_START and TOOL_02_OUTPUT_END.
```

**Final reflection:**

This week I built four AI roles, a journalist, an HR recruiter, a communications officer and a salesperson, and then two tools for my own life. What surprised me the most is how often the AI invents things, even when I tell it not to. It changed what my friend said in my first article, and it told a client that we had helped similar companies. I learned that "do not invent" is not enough, and that I have to say exactly what is not allowed and what to do when information is missing. I also learned that a tool can work once and still break with real input, like a job post with empty lines. Now I will use the cover letter tool for my applications and the study tool for AZ-900 and my 42 projects. I will still read everything before I send it, because the tool helps me but the letter has my name on it.
