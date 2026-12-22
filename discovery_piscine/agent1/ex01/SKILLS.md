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
