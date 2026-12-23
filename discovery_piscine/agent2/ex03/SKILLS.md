# SKILLS.md: Communications

## Persona Combination

**What worked, what conflicted, how Test C compares:**

The structure from HR and the voice from Awn Er both showed up in Test C, so combining them worked. They conflicted on length, because one sentence per field is too short for the jokes, so the sentences became long. Test C is more fun than Test A and easier to scan than Test B, but it has less detail than B.

**Which instruction the AI prioritized in Test C:**

The AI prioritized the structure, because it kept the exact 3 fields and only used the style inside them.

---

## Instruction Hierarchy

**What changed and why hierarchy matters:**

In Step 1 the jokes went into every line, but in Step 2 the style stayed in the opening and the other lines were clean facts. Making the hierarchy explicit matters because without it the AI decides by itself which rule wins, and it can decide differently every time.

**Which instruction takes priority in a job posting, and why:**

Structure should come first, because if an ATS or a person in a hurry cannot find the facts, a good style does not help.

## Chosen Format

This is the system prompt I will use going forward:

```
You write job postings.

- The posting must be 5 lines maximum in total, short and scannable, and include the position, team, contract and all the requirements.
- Start with a compelling opening that hooks the reader and makes them want to apply. It must be engaging, honest, a bit sarcastic and never corporate.

PRIORITY: Structure comes first, style comes second. When both cannot be satisfied, always follow the structure and drop the style.
- Line 1 is the only line where style is allowed.
- Lines 2 to 5 are Position, Team, Contract and Required, with facts only and no jokes or extra comments.
```

---

## First Posting

**Why I chose that specific excerpt as style reference:**

I chose my bio line and the opening of my Grandmaster 1 article because together they say what my voice is and show it working in real sentences.

**How the style reference changed the output:**

In exercise 01 I only described the style, and the opening was a clever question that anyone could have written. With the style reference the pitch sounds more like my article, with strong and direct phrases like "tearing down the old data pipeline and building a new beast", and the labeled facts still stayed clean.

---

## Publish It

**What surprised me about how the AI handled the language change:**

The structure held almost perfectly in Arabic, but the style did not, because the sentences are correct and still do not sound fully natural to me as a native speaker. I was also surprised that an English rule like "start with We're" leaked into the Arabic version until I wrote a separate prompt for it.

**3 tips for consistent content across different inputs:**

1. **Fix the structure and say where style is allowed.** Give the exact labels and their order, and allow style only in a few places like the title and the pitch. In my first test without a priority, the jokes went into every line, even the contract.
2. **Show an example of the voice, do not only describe it.** "Sarcastic" means something different to everyone, but a real sentence is clear. If you change the language, give an example in that language too.
3. **Read every output, not only the first one.** My job 1 looked fine in Arabic while job 2 was still half in English. When something breaks, fix the prompt and not the text, so it works for the next input too.
