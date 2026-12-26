# Santa's Backup Reindeer: The One-Line Naming Contest

[![make.fun bounty](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/zhexuecao/santa-backup-reindeer-ec9b84ce/rank.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/zhexuecao/santa-backup-reindeer-ec9b84ce/reward.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

Entry for the make.fun bounty [Santa's Backup Reindeer: The One-Line Naming Contest](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce).

`main.py` writes one line naming Santa's backup reindeer (at most 160 characters) to `/output/entry.txt`:

> Meet Standby, Santa's backup reindeer — nose glowing dimly on standby since 1939, just in case Rudolph calls in sick.

The joke: the backup is named "Standby", so he has literally been *on standby* — nose idling at a dim glow, like a device in standby mode — since 1939, the year Rudolph debuted. Waiting patiently for a call that may never come is the job.

Before writing, `main.py` validates the entry: a single non-empty line, no line breaks or surrounding whitespace, and at most 160 characters. For a local test run, set `OUTPUT_DIR` to write somewhere other than `/output`:

```sh
OUTPUT_DIR=/tmp/entry-test python3 main.py
cat /tmp/entry-test/entry.txt
```
