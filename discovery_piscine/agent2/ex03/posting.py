"""
posting.py
----------
Exercise 03 - Publish It

Modified from exercise 02: it processes all 3 job briefs, then makes an
Arabic version of each posting. That is 6 API calls in total.

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import os
import re
import sys
import time

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 1500

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_ENGLISH_PLACEHOLDER = "<!-- ENGLISH_POSTINGS -->"
HTML_ARABIC_PLACEHOLDER  = "<!-- ARABIC_POSTINGS -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <h2 class="section-title">English Version</h2>
        <div class="postings-list">
            <!-- ENGLISH_POSTINGS -->
        </div>

        <h2 class="section-title">Arabic Version</h2>
        <div class="postings-list" lang="ar" dir="rtl">
            <!-- ARABIC_POSTINGS -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str, retries: int = 3) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429 and retries > 0:
            # 6 calls in a row can hit the free limit, so wait and try again.
            print("  Too many requests, waiting 30 seconds...")
            time.sleep(30)
            return call_ai(system_prompt, user_prompt, retries - 1)
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def format_postings(postings: list, label: str) -> str:
    """Turn a list of postings into HTML blocks. label is the word before the number."""
    html_postings = []
    for i, posting_content in enumerate(postings, start=1):
        lines = posting_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" for line in lines if line.strip()
        )
        html_postings.append(
            f'        <div class="posting">\n'
            f'            <div class="posting-number">{label} {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )
    return "\n\n".join(html_postings)


def generate_html(english: list, arabic: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Regenerate index.html from HTML_TEMPLATE with both language sections.
    Overwrites any existing file, so it is safe to run multiple times.
    """
    html = HTML_TEMPLATE
    html = html.replace(HTML_ENGLISH_PLACEHOLDER, format_postings(english, "Position"))
    html = html.replace(HTML_ARABIC_PLACEHOLDER,  format_postings(arabic, "الوظيفة"))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(english)} English + {len(arabic)} Arabic posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """
You are a communications specialist writing job postings for a company.
Every posting must use this exact structure, in this order:

[Title: one line that names the exact position and makes it sound worth applying for]
[Company pitch: 2 sentences maximum]
TEAM: [fact from the brief]
CONTRACT: [fact from the brief]
START: [fact from the brief]
REQUIREMENTS:
- [one requirement per line]
NICE TO HAVE:
- [one item per line]
[Closing sentence: exactly one sentence that gives a reason to act now]

PRIORITY: Structure comes first, style comes second. When both cannot be
satisfied, always follow the structure and drop the style.
- Style is allowed only in the title, the company pitch and the closing sentence.
- The labeled lines and the bullets are facts only, with no jokes or comments.

CONSISTENCY: All postings must sound like the same person at the same company.
- The first sentence of the company pitch always starts with "We're" and says
  what is really happening in the team, in a direct and confident way.
- Keep the same energy for technical, creative and management roles.

Rules:
- Use the position name exactly as it is written in the brief.
- Use only facts from the job brief. Never call the company fast-growing,
  world-class or similar. Never invent benefits, numbers, tools,
  dates or a company name. Say "we" for the company.
- Copy the voice of the style reference, not its topic. Never mention gaming.
- Use plain text only, with no Markdown symbols such as ** or #.
- Do not write "Title", "Company pitch" or "Closing sentence" in the posting.
- Never add anything before or after the posting.
"""

STYLE_REFERENCE = """
Awn Er writes for players who take ranked seriously and says what he thinks,
even about the games he loves. His style is honest, sarcastic, and competitive.

Example of his writing:
"I clawed my way to Grandmaster 1 in Marvel Rivals on PC using a controller,
while the sea of mouse-and-keyboard users scoffed. My go-to hero was Scarlet
Witch, and the only thing harder than her chaos was actually landing her
ultimate without looking like a fish out of water."
"""

USER_PROMPT_TEMPLATE = """
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure and style from your instructions.
The posting must feel like it was written by the same person as all the others.
"""


# System prompt for the Arabic version. Same structure, hierarchy and voice, but
# written for Arabic, so no English wording rule can leak into the result.
SYSTEM_PROMPT_ARABIC = """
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
"""

USER_PROMPT_ARABIC = """
Here is the finished English posting:

{english_posting}

Write the Arabic version following your instructions.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    # Build the full system prompt combining rules and style reference
    full_system_prompt = SYSTEM_PROMPT.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()

    english_postings = []
    for i, job in enumerate(jobs, start=1):
        print(f"  [English] Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=job)
        english_postings.append(call_ai(full_system_prompt, user_prompt))

    arabic_postings = []
    for i, posting in enumerate(english_postings, start=1):
        print(f"  [Arabic]  Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_ARABIC.format(english_posting=posting)
        arabic_postings.append(call_ai(SYSTEM_PROMPT_ARABIC, user_prompt))

    print()
    generate_html(english_postings, arabic_postings)
