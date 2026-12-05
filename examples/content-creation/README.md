# Content creation example

A timing pass for a voiceover script, so the visuals can be cut to the beats instead of the other way round.

```bash
python3 script_timing.py sample-script.txt --wpm 150 --target 30
```

Output is one row per spoken beat: word count, length in seconds, and where the beat starts on the clock, plus a flag on any beat too long for one visual change.

## Why this exists

Three failures account for most weak short videos, and all three are visible in the numbers before you record:

- **The script does not fit the slot.** A 45-second script in a 30-second format means either rushed delivery or a cut that loses the payoff. The `--target` line tells you how many words to cut.
- **One beat carries two visual ideas.** Anything over about 12 seconds cannot hold one image, so either the script or the edit gives. The long-beat flag finds those lines.
- **Reading speed is guessed.** `--wpm 150` is a normal narration pace; 140 is deliberate, 170 is fast. Time the same script at two speeds and pick the one that sounds like a person.

## The rules that are not in the code

- **One line is one beat.** If a line needs two shots, split the line.
- **The first line has to work alone.** It is the only line most viewers hear.
- **Numbers and names are the slow parts.** A line with three names reads slower than its word count suggests, so add a second when it matters.
- **Colloquial for video, formal for the page.** The sample script is Egyptian Arabic because spoken narration sounds like speech. A website page is a different register; keep them separate.

## What this is not

Not a hook generator and not a fact checker. Sourcing and voice are in the content-creation skill; this only measures length. And a timing table cannot tell you whether the script is honest or interesting, which are the only two things that matter.
