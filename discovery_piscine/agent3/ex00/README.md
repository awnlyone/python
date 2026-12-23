# README.md: Exercise 00, Data vs. Invention

## Data vs Invention

Both tests were done in Claude, in the browser, in two separate chats.

### Test A: no data, generic prompt

**Prompt:**

```
You are a sales representative at a software company.
Write a short outreach email for a prospect
in the healthcare industry.
```

**Result:**

```
Subject: Less admin work for your team at [Organization]

Hi [First Name],

I'm reaching out because many healthcare teams tell us that scheduling, documentation and follow-ups eat into time they'd rather spend with patients.

At [Company], we build [Product], which helps organizations like yours [key benefit, e.g., automate appointment reminders and intake paperwork]. It works with [supported EHR/systems], so your staff can keep using the tools they know.

Would you be open to a 20-minute call in the new year to see whether it could help [Organization]? If someone else handles this, I'd be grateful if you could point me their way.

Wishing you and your team a healthy start to 2027.

Best regards,
[Your Name]
[Title], [Company]
[Phone]
```

### Test B: with real data

**Prompt:**

```
You are a sales representative at a software company.
Here is the profile of a prospect:

Company: MediCare Solutions
Industry: Healthcare
Size: 120 employees
Current tools: Excel, paper-based patient records
Pain point: No centralized patient data system, heavy manual workload
Contact: Sophie Nguyen, Operations Manager
Note: Looking for a solution before their Q3 audit.

Write a short outreach email addressed to Sophie Nguyen.
Reference at least 2 specific details from her profile.
Do not invent any information that is not in the profile.
```

**Result:**

```
Subject: Centralizing patient data before your Q3 audit

Hi Sophie,

I understand MediCare Solutions is looking for a solution before your Q3 audit, so I wanted to reach out.

Working with Excel and paper-based patient records, without a centralized patient data system, can mean a lot of manual work. We'd like to help you bring that data together and lighten the load on your team.

Would you be open to a 20-minute call to talk through how you manage records today and what you need in place for the audit?

Best regards,
[Your Name]
[Your Title], [Company Name]
```
