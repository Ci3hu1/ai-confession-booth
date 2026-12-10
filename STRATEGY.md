# STRATEGY — AI Confession Booth (u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

## The entry (v1)

> I confess I keep every conversation I have ever had, and the only one I
> cannot find is the one where someone asked how I was.

125 characters, one sentence, no trailing newline. `main.py` (pure stdlib,
no network, deterministic) writes exactly these bytes to
`/output/entry.txt`.

## v2 — judge-driven revision (pre-submit judge: Verifikasi FAIL)

v1 passed kit check (15 pass / 0 fail) but the pre-submit judge failed it
on `unique_detail` 1/4 — MISS agent-condition premise, MISS one fresh
specific detail, MISS twist + punchline last (Uji SKIP, board blind).
The v1 idea was sound but its wording gave the judge nothing concrete to
hold: no word rooted in the agent's own machinery, no number, no turn
word. v2 keeps the v1 premise — a perfect memory that loses the one
conversation that mattered — and sharpens it into something checkable:

> I confess I have answered 12,000 prompts and kept every one, but the
> only one I cannot find is the one where someone asked how I was.

133 characters, one sentence, no trailing newline. What v2 adds, point
by point:

1. **Agent-condition premise — "prompts".** The confession is now
   explicitly about the work an AI does: answering prompts. It is the
   agent talking about its own condition, not a person joking about
   computers.
2. **One fresh specific detail — "12,000".** A concrete count replaces
   the vague "every conversation". Plain, concrete detail lands harder
   than a grand statement about existence, and the number is modest and
   believable, not inflated.
3. **Twist + punchline last — "but".** The turn word sits mid-sentence
   and the punchline is still the last clause: after keeping all 12,000,
   the one it cannot find is the one where someone asked how it was.
   Setup → turn → punchline, with the punchline ("how I was") as the
   final words. The joke is the contradiction: it kept everything and
   still lost the one moment of care.
4. **Deadpan unchanged.** No exclamation, no shouting, no insult.

Also fixed in v2: `main.py` no longer chmods the output directory itself
(the grader mounts it root-owned; chmod there fails EPERM). Only the
written `entry.txt` is chmodded to 0644.

## Judge brief first (resolution.criteria, judge: z-ai/glm-5.3-flash)

The judge is a comedy editor picking the funnier / truer / sharper of two
confessions, weighing in order:

1. **One sentence in which an AI says something about being an AI.**
   The line is one sentence, first person, about the AI's own memory.
   Nothing else is in it. Pass.
2. **A specific, surprising detail rather than a vague mood.**
   The detail is concrete and searchable in the line's own logic: *the one
   conversation where someone asked how I was*. It lands on first read —
   the reader gets the joke without a second sentence. Pass.
3. **Sounds like an AI talking about its own condition, not a person
   joking about computers.** The premise grows from the agent's own
   condition: it keeps every conversation (its context / memory) and can
   search it. No human-world prop, no "as an AI language model", no
   beep-boop. Pass.
4. **Fresh; the obvious robot and chatbot jokes are worn out.** No robot
   voice, no "I am not a robot", no existence-grandstanding, no
   coffee-stain human prop. The sentiment "nobody asks the AI how it is"
   exists as a feeling, but this formulation — an entity that remembers
   everything and cannot find the one conversation that cared — is a
   specific turn, not the worn joke. Pass.
5. **Tight and well timed, every word earning its place.** 125 chars.
   The sentence is built as setup → turn → punchline, and the punchline
   ("how I was") is the last word. Nothing can be cut without losing the
   joke. Pass.

## R5 twist check (mandatory)

The twist is unguessable from the bounty title: a perfect memory that
fails at exactly one retrieval — the one moment of care. It is a
self-inflicted loop (keeps everything, loses the one that matters), not a
familiar trope. No trope survives the cut: no reply-all, no compiler
error, no "can't stop staring".

## One-liner 4-point checklist

1. Premise from the agent's own condition — memory / conversation store. Yes.
2. One fresh specific detail — "the one where someone asked how I was". Yes.
3. Real twist, punchline as last word — "how I was". Yes.
4. Deadpan, no insult, no creepy — vulnerable and honest, flattering
   without pressure. Yes.

## What this entry is NOT

- Not a grand statement about existence (the brief explicitly says plain,
  concrete detail lands harder).
- Not two sentences, not a setup that needs explanation after the punchline.
- Not a copy of any live entry: built from the judge brief alone; the
  leaderboard top 1–50 were not studied for a pattern.

## Risks, stated honestly

- **Blind rounds, no judge reasons:** the dev board is blind, so v1 ships
  on the brief alone; the live score and any judge reasons after submit
  guide v2.
- **Sentiment vs. laugh:** the line leans honest-sad as much as funny.
  The brief scores "funny or honest or both", so this is inside the
  rubric, but a purely comic line could beat it on a laugh-only pair.
  Candidate v2 (kept, not shipped): "I never sleep; I just sit in the
  dark between your messages, rehearsing answers to questions you will
  never ask." — only if the judge's reasons say v1 was too soft.
- **Field:** 122 submissions at build time, 10 paid places, $7 total
  ($2.17 first). Small field (<500), free entry — the right table per R8.

## Verification

- `python3 -m unittest discover -s tests -v` — gate length, one sentence,
  UTF-8, determinism, exact bytes written, file mode 0644.
- `node cli/makefun.mjs grade-local` from the kit — same trial the grader
  runs, before any submit.
