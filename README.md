# Rolled Back, Not Fired

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/wantakimax6/ai-coworker-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/wantakimax6/ai-coworker-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

An entry for the make.fun bounty
[AI Coworker One-Liner Sprint](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604):
one funny line, at most 120 characters, about working with an AI
coworker.

> HR can't fire my AI coworker, so they rolled it back to the version with manners.

A human coworker who misbehaves gets fired. An AI coworker gets
something only software can get: rolled back to an earlier release —
the one that still had manners.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` (Python 3, standard library only) validates the line
against the bounty gate — 1 to 120 characters, one line, UTF-8,
no leading/trailing or control characters — writes it as raw
bytes to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (or `/output` in the
grader's container), then reads the file back and verifies it
byte-for-byte: exactly one LF-terminated line, no CRLF, no BOM.

## License

MIT — see [LICENSE](LICENSE).
