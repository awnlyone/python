# README.md: Exercise 03, Three Profiles, One Format

## Format Robustness

### Which candidate broke my format

Candidate 3, because every field in the profile is "unknown". I tested that profile in Claude with my exercise 02 system prompt before running the script. The AI did not invent anything, but it wrote one skill bullet instead of 3 and made up its own sentence for the verdict. My prompt never said what to do with missing data, so the AI had to decide by itself.

### How I handled the incomplete profile

I added a "Missing information" part to the system prompt. Missing fields must say exactly "Not provided", missing skills get one single bullet, and the verdict must ask for more information. I also told the AI to never guess. Now candidate 3 keeps the same fields as the others and the result is not random.

### How I adapted for the prose version

My manager said Legal does not allow labeled field names in official HR documents, so I wrote a second system prompt with the same information in plain prose. I could not just remove the labels, because the labels were what kept the order and structure. I replaced them with a sentence order: sentence 1 is the name and role, sentence 2 is the skills, sentence 3 is the opinion. I also banned labels, colons and bullet points, and wrote a full paragraph for the AI to use when the profile is incomplete, because "Not provided" alone does not work as a sentence.
