"""
outreach.py
--------
Exercise 03 - Three Clients, No Excuses

Modified from exercise 02: it loops through all 3 clients and writes 2 versions
of each email, the original one and one that handles outdated data.
That is 6 API calls in total.

This script:
  1. Loads your API key from the .env file
  2. Reads client profiles from clients.txt
  3. Sends each profile to the AI with your prompts
  4. Generates index.html with the generated emails

Unlike the previous scripts, this one passes real external data
to the AI automatically. You do not type context by hand.

Your only task: fill in the two sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 outreach.py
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
TEMPERATURE    = 0.4   # Low enough for consistent tone, enough for natural writing
MAX_TOKENS     = 1200   # Emails must be short: 5 to 8 lines

SCRIPT_DIR              = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE        = os.path.join(SCRIPT_DIR, "index.html")
HTML_ORIGINAL_PLACEHOLDER = "<!-- ORIGINAL_EMAILS -->"
HTML_UPDATED_PLACEHOLDER  = "<!-- UPDATED_EMAILS -->"
CLIENTS_FILE            = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">
        <h2 class="section-title">Original Version</h2>
        <div class="emails-list">
            <!-- ORIGINAL_EMAILS -->
        </div>

        <h2 class="section-title">Updated Version (data may be outdated)</h2>
        <div class="emails-list">
            <!-- UPDATED_EMAILS -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const list = document.querySelector(".emails-list");
        if (list && list.children.length === 0) {
            list.innerHTML = '<p class="empty-state">Run outreach.py to see outreach emails here.</p>';
        }
    </script>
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
    Returns the response as a plain string.

    Temperature is intentionally low here (0.4).
    Sales emails need a consistent, professional tone.
    Creativity is less important than reliability.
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
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """
    Read client profiles from a text file.
    Profiles are separated by '---' on its own line.
    Returns a list of profile strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as outreach.py.")
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def generate_html(emails: list, placeholder: str, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Put a list of emails into index.html, in the place of the given placeholder.
    Called twice: once for the original emails and once for the updated ones.
    """
    html_emails = []
    for i, email_content in enumerate(emails, start=1):
        lines = email_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_emails.append(
            f'        <div class="email-card">\n'
            f'            <div class="email-number">Client {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )

    all_emails = "\n\n".join(html_emails)
    with open(html_file, "r", encoding="utf-8") as f:
        html = f.read()
    html = html.replace(placeholder, all_emails)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(emails)} email(s) written to '{html_file}'.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# SYSTEM_PROMPT         Your sales persona and the rules the AI must follow.
#                       Include the "never invent data" constraint here.
#
# USER_PROMPT_TEMPLATE  The request template for each client.
#                       {client_profile} is replaced automatically
#                       with the actual profile text from clients.txt.
#
# Reminder: temperature is 0.4 — consistent and professional.
#           You have 50 free API calls per day.
#           3 clients = 3 API calls. Write your prompts carefully.
# ============================================================

SYSTEM_PROMPT = """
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
- Never invent information. Use only what is explicitly in the profile.
- You know nothing about our product except that it is software. Never say what
  it does, what it can improve or what results it gives. Say only that we would
  like to talk about the client's problem and see if we can help.
- Never mention other clients, similar companies or past work. Never write
  sentences like "we have helped similar teams".
- Choose the one problem that matters most to this person and build the email
  around it. Two clients must never get the same email with other names.
- Do not start with "I see" or "I noticed".
- Internal notes are for you. Never repeat them in a way that sounds like spying,
  for example "you did not buy last year".
- If a field is missing or unknown, acknowledge it naturally and ask about it,
  without guessing.
- If the contact is unknown, start with: Hello,
- If the whole profile is unknown, say honestly that we would like to know more
  about their company, and ask what they do and what they need. Never write the
  word "unknown" and never mention a profile, a file or a CRM.
- Write like a person, not like an advertisement. No exclamation marks.
- Use plain text only, with no subject line, no Markdown symbols and no
  brackets to fill in.
- Never add anything before or after the email.
"""

USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile, if they are available.
Do not invent any information that is not in the profile.
"""


# Added to SYSTEM_PROMPT for the updated version.
OUTDATED_DATA_RULES = """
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
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")

    # The updated version uses the same prompt plus the outdated data rules.
    updated_system_prompt = SYSTEM_PROMPT.strip() + "\n\n" + OUTDATED_DATA_RULES.strip()

    original_emails = []
    updated_emails = []
    for i, client in enumerate(clients, start=1):
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=client)
        print(f"  [Original] Processing client {i}/{len(clients)}...")
        original_emails.append(call_ai(SYSTEM_PROMPT, user_prompt))
        print(f"  [Updated]  Processing client {i}/{len(clients)}...")
        updated_emails.append(call_ai(updated_system_prompt, user_prompt))

    # Start from a fresh page, then fill in the two sections.
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(HTML_TEMPLATE)
    generate_html(original_emails, HTML_ORIGINAL_PLACEHOLDER)
    generate_html(updated_emails, HTML_UPDATED_PLACEHOLDER)
    print(f"  Open '{HTML_OUTPUT_FILE}' in your browser to see both versions.")
    print()
