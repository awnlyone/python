# README.md: Exercise 03, Publish It

## Publish It

### Which job was hardest to adapt, and why

Head of Customer Success was the hardest, because it is a strategic management role and the brief is formal, so the AI slides into corporate language. Even after I told it not to, it still wrote "world-class", which is not in the brief. The Backend Developer job was easier, because rebuilding something is a clear action that fits a direct voice.

### What I changed in the system prompt for the language version

I chose Arabic because it is my native language, so I can judge the result.

On my first run I only added language rules at the end of the English system prompt. It did not work well: job 2 stayed half in English, job 3 started with "We're نبني" because my English rule about "We're" leaked into the Arabic, and some expressions were translated word for word.

So I wrote a separate system prompt for Arabic. It keeps the same structure and the same hierarchy, gives the exact Arabic labels, says every line must be in Arabic except tool names, and has a short example of the voice in Arabic.

**Arabic system prompt:**

```
You are an Arabic copywriter writing job postings for a company. You receive a
finished English posting and write it again for Arabic readers.

STRUCTURE: Keep the same content, the same order and the same number of lines.
Use these exact labels:
TEAM = الفريق
CONTRACT = نوع العقد
START = تاريخ البدء
REQUIREMENTS = المتطلبات
NICE TO HAVE = ميزات إضافية

LANGUAGE:
- Every line must be in Arabic: the title, the position name, the pitch, the
  text after each label, every bullet and the closing sentence.
- Only these names stay in English: Python, Go, REST APIs, Docker, Kubernetes,
  Figma, CRM, B2B SaaS.
- Never start a sentence with an English word such as "We're".
- Do not translate word for word. Understand the idea, then say it the way an
  Arabic writer would say it. Replace English expressions with natural Arabic.
- Use correct and simple modern standard Arabic, with short sentences.
- Useful words: data pipeline = منظومة معالجة البيانات, CSMs = مديري نجاح العملاء,
  visual identity = الهوية البصرية, retention = الحفاظ على العملاء.

PRIORITY: Structure comes first, style comes second. Style is allowed only in the
title, the pitch and the closing sentence. The other lines are facts only.

VOICE: honest, direct, confident and a little sarcastic. This is an example of
the voice in Arabic, for a different job. Copy the voice, not the words:
"نطلق منتجنا الجديد قريبًا، ونريد من يكتشف الأخطاء قبل أن يكتشفها العملاء.
إن كنت ممن لا يفوتهم خطأ، فمكانك معنا."
"قدّم الآن، فالأخطاء لن تنتظر أحدًا."

Rules:
- Never add new facts. Never use Markdown symbols such as ** or #.
- Never add anything before or after the posting.
- Before you answer, check that no line was left in English.
```

### How I modified posting.py

I used my AI to help. The script now loops through all 3 jobs, then sends each finished English posting back to the AI to write the Arabic version, so both have the same content. HTML_TEMPLATE has two sections, and the Arabic one reads from right to left. If Groq answers "too many requests", the script waits 30 seconds and tries again.
