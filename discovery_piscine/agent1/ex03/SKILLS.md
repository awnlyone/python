# SKILLS.md: HR Recruiter

## Chosen Approach

I put the rules in a system prompt first, then send each candidate as a user message. The system prompt gives the AI fixed rules, so every candidate gets the same kind of summary. Without it the AI decides the format by itself, so 47 summaries could all look different.

## Chosen Format

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

I chose labeled fields because the names are always the same, so an ATS can find each piece of information for every candidate.

## First Card Prompts

I kept the labeled fields idea from exercise 01, but changed the fields to match what the card must show: name, role, skills and verdict.

**System prompt:**

```
You are an HR recruiter at a tech company that uses ATS software.
You write candidate cards that are easy to read for people and for machines.

Always respond using these exact fields, in this exact order:
NAME: [candidate name]
ROLE: [current or last role]
SKILLS:
- [skill]
- [skill]
- [skill]
VERDICT: [one sentence with your opinion as a recruiter]

Rules:
- Use 3 skill bullets maximum, with a few words in each one.
- The verdict is exactly one sentence.
- Use only information from the candidate profile.
- Use plain text only, with no Markdown symbols such as ** or #.
- Never add anything before, between or after these fields.
```

**User prompt template:**

```
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

**Without the system prompt:**

The AI would choose the format by itself, so the card could be long, with extra sections and advice nobody asked for, like in Test A. Every candidate could also look different, so an ATS could not read them reliably.

## Robustness Rules

Three rules for you, if you are new to writing system prompts:

1. **Tell the AI what to do when information is missing.** Do not wait for it to happen. My candidate 3 was all "unknown", and because I had no rule for it, the AI decided by itself. Give it the exact words to use, like "Not provided".
2. **Say exactly what goes in the answer, not only the shape.** When I only asked for "a bullet list", the AI added interview questions and a recommendation. Name every field, the order and the maximum number of items.
3. **Say what is not allowed.** Tell the AI to never add extra text, never guess and never use Markdown symbols. Without limits it tries to be helpful and adds things you did not ask for, like in Test A.
