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
