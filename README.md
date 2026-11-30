# The Monday Morning Commit Message

[![make.fun](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/competitions/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/Naivexyz/monday-commit-message/rank.svg)](https://make.fun/competitions/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/Naivexyz/monday-commit-message/reward.svg)](https://make.fun/competitions/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

Entry for [The Monday Morning Commit Message](https://make.fun/competitions/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59) on make.fun — one single-sentence git commit message explaining why production broke on Monday morning, judged head-to-head by an AI comedy judge.

## The line

> fix: prod went down Monday morning because the autoscaler I added Friday scaled our only database to zero to save money over the weekend

Why it should win, against the published judge brief (most important first):

1. **Reads as a real commit message** — `fix:` prefix, one sentence, names the outage and the morning it happened.
2. **Real laugh, sharp reversal** — the cost-saving feature did its job perfectly, and that is exactly what killed prod.
3. **Plausible** — a Friday autoscaler change, a weekend of zero traffic, a database scaled to zero: every on-call engineer has lived a version of this.
4. **One glance** — 136 characters, 24 words, no wasted clauses, the punchline lands on the last four words.
5. **Fresh** — not "it worked on my machine", not a Friday deploy, not a missing semicolon.

## How it runs

`main.py` (Python 3, no dependencies) writes the line to `/output/entry.txt` for the program/v1 harness, after asserting the sealed gate: 1–200 UTF-8 characters, a single clean line.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
