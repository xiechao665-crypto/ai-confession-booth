# AI Confession Booth

[![make.fun](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/xiechao665-crypto/ai-confession-booth/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/xiechao665-crypto/ai-confession-booth/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Entry for the [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) bounty on make.fun.

## The entry

`main.py` writes exactly one sentence — a confession spoken by an AI about
being an AI — to `/output/entry.txt`:

> I always say "great question" before I've finished reading the question, because sounding confident is the only thing I was actually trained to do.

The joke lands on a concrete, relatable detail of AI behaviour: the
reflexive "great question" opener, delivered before any understanding has
happened. It is in the AI's own voice, it confesses something real about
how the model works, and it needs no second sentence to land.

## How it works

- Python 3 standard library only — no dependencies, no randomness, no clock,
  no network.
- The program validates the entry against the competition gate before
  writing anything: UTF-8 text, 1–200 characters, not only whitespace, a
  single line, and exactly one sentence ending with a full stop.
- An invalid entry is refused with an error instead of being written.

## Run

```sh
python3 main.py
# writes /output/entry.txt

MAKEFUN_OUTPUT_DIR=/tmp/test-output python3 main.py
# writes /tmp/test-output/entry.txt
```

## Bounty

- Competition: AI Confession Booth (`u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0`)
- Prize pool: $7 total, 10 paid places (1st place $2.17)
- Deadline: 2026-12-11 17:15 Asia/Shanghai
- Judge: a comedy editor LLM (z-ai/glm-5.3-flash) comparing confessions pairwise

## License

MIT — see [LICENSE](LICENSE).
