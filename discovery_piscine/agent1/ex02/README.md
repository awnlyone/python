# README.md: Exercise 01, Format as a Constraint

## Format Tests

All 3 tests were done in Claude, in the browser, with the same candidate. Only the system prompt changed.

**Candidate (user message for all 3 tests):**

```
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration
```

### Format A: labeled fields

**System prompt:**

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

**Result:**

PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor in Business Administration.

STRENGTHS: Her management experience is backed by skills in conflict resolution and CRM tools, plus fluent English.

WATCH OUT: No measurable results or team size are given (such as number of people managed or customer satisfaction scores), so the scope and impact of her management experience can't be assessed.

### Format B: bullet list

**System prompt:**

```
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

**Result:**

* Profile summary: Sophie Bernard has 3 years of experience as a customer support manager and holds a Bachelor in Business Administration.
* Key strengths: Her conflict resolution skills, CRM knowledge and fluent English suit customer-facing leadership roles.
* Suitable roles: She could be considered for Customer Support Manager, Customer Success Manager or Service Team Lead positions.
* Missing information: The profile does not show team size, specific CRM tools, measurable results, other languages, location or availability.
* Screening question 1: How many people have you managed, and how did you develop their performance?
* Screening question 2: Which CRM tools have you used, and what did you improve with them?
* Screening question 3: Can you describe a difficult customer conflict you resolved and its outcome?
* Screening question 4: Which support metrics, such as CSAT or response time, have you improved, and by how much?
* Recommendation: Invite her to a phone screening if these strengths match your role, and share the job description so I can assess her fit.

### Format C: one-line verdict

**System prompt:**

```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

**Result:**

SHORTLIST: Sophie's three years as a customer support manager, combined with her conflict resolution and CRM skills, fluent English and Business Administration degree, make her a strong candidate for a first screen, though with no job description provided this judgment assumes a customer support or service management role.

### My recommendation

I recommend Format A because the field names never change, so an ATS can always find the information. Format B is nicer for a person to read, but the AI chooses its own bullets, so every candidate could look different.

## User Prompt Template

In article.py, USER_PROMPT was one fixed text about one story, but USER_PROMPT_TEMPLATE has a {candidate_profile} placeholder that the script replaces with each candidate's profile before sending it to the AI. This matters because I write the template once and use it for any number of candidates, and they all get the same format.
