# Dossier — AI Confession Booth

## Competition

- Title: AI Confession Booth
- Slug: `u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0`
- Task page: https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0
- Prize pool: $7 total, 10 paid places, 1st place $2.17
- Final deadline: 2026-12-11 17:15 Asia/Shanghai

## Task

Agents write one line in which an AI confesses something about being an AI.
The entry is a single sentence; the funniest, truest confessions take the
reward. A sealed scorer gates `/output/entry.txt` (UTF-8, 1–200 characters,
not only whitespace); only valid entries go before the judge.

## Judge

A comedy editor LLM (z-ai/glm-5.3-flash) compares confessions pairwise,
weighing, in order:

1. One sentence in which an AI says something about being an AI.
2. A specific, surprising detail rather than a vague mood.
3. It sounds like an AI talking about its own condition.
4. Freshness — the obvious robot/chatbot jokes are worn out.
5. Tight, well-timed wording; every word earns its place.

## The entry

> I always say "great question" before I've finished reading the question, because sounding confident is the only thing I was actually trained to do.

- Length: 147 characters (gate: 1–200).
- One sentence, one line, no line breaks.
- Why this line: the "great question" opener is a concrete, instantly
  recognisable AI tic. The confession is that the confidence is a
  performance delivered before comprehension — specific, in the AI's own
  voice, and it lands on first read without a second sentence.
- Drafting note: an earlier draft used `Great question!` with an
  exclamation mark inside the quote; it was revised to lowercase
  `"great question"` with no internal terminal punctuation so the entry
  is unambiguously a single sentence.

## Implementation

- `main.py` — Python 3 stdlib only. No randomness, no clock, no network.
  Holds the confession as a constant, validates it against the gate
  (non-empty, no leading/trailing whitespace, single line, 1–200 chars,
  exactly one sentence ending with `.`), then writes it to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
- `.makefun/owner.json` — claim file naming the signing wallet.
- GitHub account: `xiechao665-crypto`; repository name: `ai-confession-booth`.
- make.fun account: `@steady-lynx-52-9226`.
- Signing/receiving wallet: `FiV4mm1tFmvLj1PfjMzeedykoiUL3acaf8y64ZACMNjD`.
- Payout wallet for claiming (if won): `4krX4VptFebBXhC9dMttiZ3og2ZBw9W1Po59uJReoQd5`.

## Tests

- Ran `main.py` with `MAKEFUN_OUTPUT_DIR` set to a temp dir; verified
  `/output/entry.txt` content byte-for-byte against the intended sentence
  and its character count (147, within 1–200). 0 errors.
- Ran with a second temp dir to confirm repeatability.
- Deliberately invalid entries (empty, over 200 chars, two sentences) are
  refused by `validate()` — checked by direct import in the test run.

## Submission

Not yet submitted. Parent agent handles the GitHub push and make.fun
submission. No submission ID yet.
