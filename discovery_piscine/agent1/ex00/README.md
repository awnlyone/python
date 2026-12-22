# README.md: Exercise 00, Two Layers, One AI

## System Prompt Observations

Both tests were done in Claude, in the browser.

### Test A: everything in one message

**Prompt:**

```
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
```

**Result:**

Candidate Summary: Alice Martin

Alice is a marketing professional with 5 years of experience, bringing a mix of technical, creative and organisational skills:

* SEO: can support organic visibility and search-driven growth
* Copywriting: can produce content and campaign messaging
* Project management: can coordinate campaigns, timelines and stakeholders

Potential fit: Content Marketing Manager, SEO or Content Lead, or Marketing Project Manager.

To confirm at screening (not covered in the details provided):

* Job titles, employers, industries and B2B or B2C background
* Measurable results, such as traffic growth, rankings or conversions
* Scope of project management: budgets, team size, tools and any certifications
* Familiarity with analytics and SEO platforms
* Education, location, notice period and salary expectations

Recommendation: Worth a screening call if the role needs content and SEO strength. There isn't yet enough information to judge seniority or achievements.

### Test B: system prompt first, then the user message

**System prompt:**

```
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.
```

**User message:**

```
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.
```

**Result:**

Alice Martin is a marketing professional with 5 years of experience. Her skills include SEO, copywriting, and project management.

### What I noticed

Test A was long and added things I never asked for, like job ideas, screening questions and a recommendation. Test B gave only the facts in 2 sentences, because the system prompt set the length and banned extra commentary.
