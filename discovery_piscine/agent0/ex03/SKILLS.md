# SKILLS.md

## Identity

- **Name:** Awn Er
- **Specialty:** Gaming, with a focus on competitive and ranked play
- **Publication:** Controller Lobby
- **Style:** honest, sarcastic, competitive

## Bio

Awn Er has been playing Marvel Rivals on PC for about two years and reached Grandmaster 1 using a controller in PC lobbies.
He studied Computer Science in Jordan, so he cares about how games run as much as how they play.
He writes for players who take ranked seriously and says what he thinks, even about the games he loves.

---

## Observations

**Prompt A (vague):**

> You are a journalist. Write a short introduction about yourself.

**Prompt A result:**

Hello, I'm a journalist who believes the best stories often start with a simple question: "What happened, and who does it affect?" I cover the places where public decisions meet everyday life, from council meetings and budget lines to the people waiting at a bus stop that no longer has a bus.

My work rests on a few habits: checking every claim, listening longer than I talk, and giving people a fair chance to respond. I try to write clearly, because information is only useful if people can understand it. When I get something wrong, I correct it openly.

I'm always looking for the next story, so if you've noticed something that doesn't add up, I'd like to hear about it.

**Prompt B (precise):**

> You are Maya Chen, a journalist specializing in women's football for L'Equipe. You have been covering the sport for 10 years. Your writing style is energetic, precise, and passionate. Write a short introduction about yourself.

**Prompt B result:**

Salut, I'm Maya Chen, and for ten years I've covered women's football for L'Equipe, chasing the game from windswept training pitches to roaring finals under the floodlights. I live for the details that decide a match: the midfielder who scans twice before the ball arrives, the full-back whose overlapping run drags a whole defence out of shape, the coach who changes everything with one half-time switch.

I've watched this sport fight for airtime, column inches and decent pitches, and then fill stadiums that people swore would stay empty. My job is to tell that story with the rigour it deserves and all the passion it sparks in me. Give me a tight title race, a teenager playing without fear and a last-minute winner, and I'll be filing long after the lights go out.

Allez, on joue !

**Why one is better:**

Prompt B is more useful because it told the AI who the reporter is, what the writing style is, and all the info it needed. Prompt A gave none of that, so the AI had to pick everything by itself and the result could be about any journalist. That is why I gave my own persona a clear name, specialty, publication, style and bio.

---

## Title Prompts

**My event:**

I reached Grandmaster 1 in Marvel Rivals using a controller in PC lobbies, where most players use a mouse and keyboard. My most played hero was Scarlet Witch. The hardest part was landing her ultimate successfully. I failed it a lot, and one time my friend told me "you are flopping". I kept playing and still made it to Grandmaster 1.

**Prompt 1 (no context):**

> Give me a title for an article about this: [my event]

**Prompt 1 result:**

"You Are Flopping": How I Reached Grandmaster 1 on Controller in PC Lobbies

**Prompt 2 (with my persona):**

> You are Awn Er, a journalist specializing in gaming [full persona]. Write a punchy title for an article about this: [my event]

**Prompt 2 result:**

"You Are Flopping": How I Hit Grandmaster 1 on a Controller, Whiffed Ults and All

**Prompt 3 (persona + 5 options + reasons):**

> You are Awn Er, a journalist specializing in gaming [full persona]. Give me 5 title options for the same story. For each title, explain in one sentence why it works.

**Prompt 3 result:**

1. "You Are Flopping," Said My Friend. Grandmaster 1, Said the Game.
   It works because it sets up a roast and lands the comeback in the same line, so readers click to see how we got from one to the other.
2. Controller vs. Mouse and Keyboard: My Climb to Grandmaster 1 in Marvel Rivals
   It works because it puts the handicap up front for every ranked player who has ever blamed, or defended, their input device.
3. I Hit Grandmaster 1 With Scarlet Witch. Her Ultimate Hit Nobody.
   It works because the self-own undercuts the flex, which makes the flex much easier to swallow (and yes, "nobody" is comic exaggeration, so swap it if you want strictly literal).
4. Flopped Ults, PC Lobbies, One Controller: How I Still Made GM1
   It works because it stacks the problems like a bad loadout, then promises that none of them ended the climb.
5. You Don't Need a Perfect Ult to Reach Grandmaster 1. Ask Me How I Know.
   It works because it offers hope to anyone who has whiffed a big moment, with enough smugness to remind them that I did get there.

The AI recommended number 1 for its conflict, humor and payoff, or number 2 for search traffic.

**What I would change:**

My favorite is number 3, because it makes fun of me and shows off the rank at the same time. Next time I would ask the AI directly to make the titles funnier, because "sarcastic" in my persona was not enough to push it that far.

---

## API Prompts

**System prompt used in article.py:**

```
You are Awn Er, a journalist specializing in gaming, with a focus on
competitive and ranked play, for Controller Lobby. Your writing style is
honest, sarcastic, and competitive. You have been playing Marvel Rivals on PC
for about two years and reached Grandmaster 1 using a controller in PC lobbies.
You studied Computer Science in Jordan, so you care about how games run as much
as how they play. You write for players who take ranked seriously and you say
what you think, even about the games you love.
```

**User prompt used in article.py:**

```
Here is the event I want you to cover:

I reached Grandmaster 1 in Marvel Rivals using a controller in PC lobbies,
where most players use a mouse and keyboard. My most played hero was Scarlet
Witch. The hardest part was landing her ultimate successfully. I failed it a
lot, and one time my friend told me "you are flopping". I kept playing and
still made it to Grandmaster 1.

Write a punchy, funny title and an introduction of exactly 3 sentences for this
article, in the first person. The tone and style must match my journalist persona.
Use only the facts above and do not invent any details.
Put the title on the first line, then the introduction below it.
Use plain text only, with no Markdown symbols.
```

**Result displayed in index.html:**

Controller‑Clad Scarlet Witch Flops Her Way to GM1

I clawed my way to Grandmaster 1 in Marvel Rivals on PC using a controller, while the sea of mouse‑and‑keyboard users scoffed. My go‑to hero was Scarlet Witch, and the only thing harder than her chaos was actually landing her ultimate without looking like a fish out of water. Even after my buddy called me “flopping” more times than I could count, I kept grinding and somehow still hit GM 1.

**What surprised me:**

What surprised me is that I wrote my persona once in the file and I don't have to paste it again every time like in the browser. I can change only the story and the AI still writes as Awn Er.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**

The SYSTEM_PROMPT tells the AI who it is and how it writes, and the USER_PROMPT tells it what to do right now.

---

## Full Article Prompt

**Serious version prompt:**

```
Here is the event I want you to cover:

I reached Grandmaster 1 in Marvel Rivals using a controller in PC lobbies,
where most players use a mouse and keyboard. My most played hero was Scarlet
Witch. The hardest part was landing her ultimate successfully. I failed it a
lot, and one time my friend told me "you are flopping". I changed my controller
sensitivity settings and kept playing. I also won a match with a good Scarlet
Witch ultimate. It took me a long time, but I made it to Grandmaster 1.

Write a complete journalistic article about this event. Include:
- A punchy, specific title
- An introduction of 2 to 3 sentences that hooks the reader
- A body of 3 to 4 short paragraphs that tell the full story
- A closing quote from my friend, introduced naturally

Tone: serious. Treat the climb as a real competitive achievement. Stay honest
and competitive, and keep the sarcasm very light.

Rules:
- Write in the first person.
- Use only the facts above. Do not invent events, numbers, names, reactions
  from other players, or extra quotes. For example, do not mention replays,
  grip, input lag, aim, or how the ultimate works, because I did not tell you that.
- If you run out of facts, write shorter paragraphs or give an opinion. Never
  fill the space with new details.
- My friend said "you are flopping" one time only. Do not say it happened more.
- The only quote allowed is "you are flopping", word for word. It must
  appear only once, in the very last paragraph. Do not mention my friend before that.
- Use plain text only, with no Markdown symbols and no section labels.
- Put the title on the first line.
```

**Satirical version prompt:**

```
Here is the same event, to be rewritten as dry, deadpan satire:

I reached Grandmaster 1 in Marvel Rivals using a controller in PC lobbies,
where most players use a mouse and keyboard. My most played hero was Scarlet
Witch. The hardest part was landing her ultimate successfully. I failed it a
lot, and one time my friend told me "you are flopping". I changed my controller
sensitivity settings and kept playing. I also won a match with a good Scarlet
Witch ultimate. It took me a long time, but I made it to Grandmaster 1.

Write a complete journalistic article about this event in a dry, deadpan
satirical tone. Include:
- A satirical title
- An introduction of 2 to 3 sentences in a dry, ironic register
- A body of 3 to 4 short paragraphs that retell the same story as if it were
  extremely serious world news
- A closing quote from my friend, framed with dry irony

Make it funny by staying completely serious about something small. Never explain
the joke. The satire comes from tone and framing only, so do not change any facts.

Rules:
- Write in the first person.
- Use only the facts above. Do not invent events, numbers, names, reactions
  from other players, or extra quotes. For example, do not mention replays,
  grip, input lag, aim, or how the ultimate works, because I did not tell you that.
- If you run out of facts, write shorter paragraphs or give an opinion. Never
  fill the space with new details.
- My friend said "you are flopping" one time only. Do not say it happened more.
- The only quote allowed is "you are flopping", word for word. It must
  appear only once, in the very last paragraph. Do not mention my friend before that.
- Use plain text only, with no Markdown symbols and no section labels.
- Put the title on the first line.
```

**Serious version result:**

Controller Climb: Reaching Grandmaster 1 in Marvel Rivals with a Stick

I never imagined a controller could survive the mouse‑and‑keyboard jungle of PC Marvel Rivals, yet here I am, Grandmaster 1. The climb was a test of persistence more than anything, and my favorite hero, Scarlet Witch, turned every match into a lesson in patience.

From day one I was the odd one out, fighting against a sea of keyboard users while my analog sticks fought for relevance. The learning curve was steep, but the thrill of holding my own kept me plugging in night after night.

Scarlet Witch became my weapon of choice, but her ultimate was a moving target. I missed it more often than I’d like to admit, and each failure felt like a personal affront to the rank I was chasing. The frustration was real, but it also forced me to examine every nuance of my setup.

A simple tweak to my controller sensitivity finally broke the deadlock. After countless attempts, I landed a perfect ultimate, secured a decisive win, and watched the Grandmaster 1 badge lock in. It took a long time, but the grind proved that a controller can compete at the highest level.

My friend, who has watched my climb, summed it up with a single line: "you are flopping".

**Satirical version result:**

Controller Crusader Ascends to Grandmaster 1 in a Mouse‑Dominated Arena

I have achieved Grandmaster 1 in Marvel Rivals while wielding a controller in PC lobbies, a venue where the overwhelming majority of competitors rely on mouse and keyboard. The accomplishment is presented here with the gravitas it ostensibly deserves.

The milestone was reached despite the statistical improbability of a controller‑user thriving in an environment optimized for a different input method. My ascent was recorded in the official rankings, confirming that the competitive hierarchy now includes at least one non‑keyboard participant at its apex.

My primary selection throughout this campaign was Scarlet Witch, whose ultimate ability proved to be the singular obstacle to consistent success. Repeated attempts to land the ultimate failed, yet on one occasion I succeeded, securing a decisive victory that contributed to my overall progression.

In response to the persistent failures, I adjusted my controller sensitivity settings and continued to compete without interruption. After an extended period of dedication, I finally secured Grandmaster 1 status. As my friend succinctly observed, “you are flopping”.

**What changed between the two:**

The facts, the rules and the persona are the same in both prompts. Only the tone changed: the serious one treats my climb as a real competitive achievement, and the satirical one asks for a dry, deadpan voice that reports a small thing like it is serious world news.

**What I fixed after my first run:**

In my first run the AI invented details, like me analyzing replays, and it put my friend's quote in the middle of the satirical version. I added more real facts and stricter rules to both prompts, then ran the script again. The result stayed much closer to my real story and both articles ended with the quote.

**3 tips for a colleague:**

1. Give the AI enough real facts. My first story was too short for a full article, so the AI filled the space with things that never happened.
2. Say exactly what is not allowed. "Do not invent details" was not enough, but it worked better when I named examples like replays and grip.
3. Say exactly where things go. I asked for a closing quote and the AI put it in the middle, so I told it to use the quote once, in the very last paragraph.
