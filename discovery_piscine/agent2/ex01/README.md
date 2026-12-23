# README.md: Exercise 01, Who Goes First?

## Instruction Hierarchy

Both steps were done in Claude, in the browser, with the same user message.

**User message:**

```
Write a job posting for this position:

Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)
```

### Step 1: create the conflict

**System prompt:**

```
You write job postings.

- The posting must be 5 lines maximum in total, short and scannable, and include the position, team, contract and all the requirements.
- Start with a compelling opening that hooks the reader, tells a little story about the job, and makes them want to apply. It must be engaging, honest, a bit sarcastic and never corporate.
```

**Result:**

```
It's 9:02, a customer's "quick question" has 14 follow-ups, and someone has to stay calm.
Role: Customer Success Manager, turning "nothing works!" into "oh, that's all it was?"
Team: Sales and Support, 8 people who know "per my last email" is a cry for help.
Contract: Full-time, on-site, so yes, real trousers.
You bring: communication skills, CRM experience and fluent English. Still reading? Apply.
```

**What I saw:** The AI managed both, with exactly 5 lines and a strong opening. But the style leaked into every line, so even the contract line has a joke in it, and all the requirements are squeezed into the last line.

### Step 2: resolve the conflict

**System prompt:**

```
You write job postings.

- The posting must be 5 lines maximum in total, short and scannable, and include the position, team, contract and all the requirements.
- Start with a compelling opening that hooks the reader and makes them want to apply. It must be engaging, honest, a bit sarcastic and never corporate.

PRIORITY: Structure comes first, style comes second. When both cannot be satisfied, always follow the structure and drop the style.
- Line 1 is the only line where style is allowed.
- Lines 2 to 5 are Position, Team, Contract and Required, with facts only and no jokes or extra comments.
```

**Result:**

```
Customers have questions, problems and opinions. Want to be the person who turns all three into reasons to stay?
Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)
```

**What I saw:** The opening is still engaging, but now lines 2 to 5 are only facts. The sentence that makes the hierarchy explicit is "Structure comes first, style comes second."
