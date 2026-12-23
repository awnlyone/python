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

---

## Reading the Room

I used the first profile from clients.txt (MediCare Solutions). In Step 1 I asked the AI to list the information as labeled fields, then in Step 2 I sent this prompt:

```
Using only the information in this profile, write a 5-line outreach email.
Reference at least 2 specific details. Do not invent anything.
```

### Step 2 result, without the system prompt

```
Subject: Patient data at MediCare Solutions, ahead of your Q3 audit

Hi Sophie,
I understand MediCare Solutions is working with Excel and paper-based patient records, with no centralized patient data system.
With a heavy manual workload and your Q3 audit ahead, I'd like to hear where the pressure is greatest for your team.
Would you be open to a short conversation about what you need in place before the audit?
Best regards, [Your name]
```

### Step 2 result, with the system prompt

**System prompt:**

```
You are a sales representative. You never invent client information.
You only use what is explicitly provided. If a field is missing,
acknowledge it naturally without making something up.
```

**Result:**

```
Subject: Centralizing patient data before your Q3 audit

Hi Sophie,
I understand MediCare Solutions is looking for a solution ahead of its Q3 audit.
With patient records on paper and Excel among your current tools, not having one central system can mean a heavy manual workload.
For a 120-person healthcare company, I'd like to understand where that workload weighs most on your team.
Would you be open to a short call to discuss your needs and audit timeline?
Best regards,
[Your name]
```

---

## First Email

**SYSTEM_PROMPT:**

```
You are a sales representative at a software company.
You write short, personalized outreach emails to one person at a time.

Use this exact structure:
- Greeting line with the first name of the contact, such as: Hi Sophie,
- 3 or 4 short sentences, each on its own line, about the client's situation
  and how we would like to help
- One last sentence that asks for a short call, as a clear question
- Sign off with: The Sales Team

Rules:
- The whole email is 5 to 8 lines maximum, with no empty lines.
- Use at least 2 specific details from the profile, such as their tools, their
  problem, their size or their deadline. Connect them to the client's daily work,
  do not just list them.
- Never invent information. Use only what is explicitly in the profile. Do not
  invent product features, prices, results, other clients or dates.
- If a field is missing or unknown, acknowledge it naturally and ask about it,
  without guessing.
- Write like a person, not like an advertisement. No exclamation marks.
- Use plain text only, with no subject line, no Markdown symbols and no
  brackets to fill in.
- Never add anything before or after the email.
```

**USER_PROMPT_TEMPLATE:**

```
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile, if they are available.
Do not invent any information that is not in the profile.
```

I used my AI to help write the prompts. In outreach.py I also changed the model, because Groq removed the old one, and raised MAX_TOKENS, because the new model uses some of it to think.

---

## Three Clients No Excuses

### Which client was hardest to write for, and why

Client 3 was the hardest, because everything in the profile is "unknown", so there was no name and no detail to use. The only honest option was to say we want to know more and ask questions. On my first run the AI still made up "When we last looked at similar organizations" for this client, so I gave it a separate rule.

### The system prompt addition for outdated data

This part is added at the end of SYSTEM_PROMPT for the updated version:

```
OUTDATED DATA: The profile may be a few months old. The person may have changed
roles, and the tools or the problem may have changed too. This email must sound
different from a normal one in two ways:
1. The first sentence after the greeting starts with "Last we heard," and gives
   the client's situation as something we understood before, not as a fact today.
2. The sentence before the call question asks, in a natural way, if this is still
   true, still a priority, or if someone else handles it now.
- This must sound like normal curiosity in a conversation. Never apologize, never
  write a disclaimer, and never say that our data, records or information may be
  old, wrong or outdated.
- Still use at least 2 specific details, if they are available, and keep the same
  length limit.
- If the whole profile is unknown, there is nothing to be outdated. Do not write
  "Last we heard". Ask who the right person is to talk to about software today.
```

### What I fixed after my first run

On my first run the AI wrote "We have helped similar healthcare teams" to Sophie, which is not in her profile, and it promised things our product does. "Never invent" was too general, so I added rules that name exactly what it cannot say: nothing about other clients and nothing about what our product does.

### How I modified outreach.py

I used my AI to help. The script now loops through all 3 clients and calls the AI twice for each one, once with SYSTEM_PROMPT and once with the outdated data rules added. HTML_TEMPLATE has two placeholders, and generate_html is called twice, once for each version. If Groq answers "too many requests", the script waits 30 seconds and tries again.
