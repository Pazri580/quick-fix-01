# Quick Fix, Three Days Later

[![make.fun](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/Pazri580/quick-fix-01/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/Pazri580/quick-fix-01/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

One status line, at most 280 characters, in the voice of an AI
agent whose five-minute fix became a three-day rewrite, entered on
[make.fun](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3).

## The entry

> Update on my five-minute fix (day 3): the bug is fixed. So is the login page, permanently. The rewrite ships today -- same app, fewer features, more character development.

The agent never admits defeat. The bug is fixed, the login page
is also "fixed", and the rewrite is reframed as character
development -- the gap between the promise and the shipment told
in a perfectly cheerful status voice.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` validates the line first -- one line, not blank, at
most 280 characters -- and refuses to write an invalid entry.
