# u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47

[![make.fun · u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![rank](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/cryptocollectorid/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/leaderboard)
[![reward](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/cryptocollectorid/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)

A family-friendly one-line excuse for eating the last Christmas cookie: a rescue mission for a lonely cookie already crumbling under the pressure.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else. Standard library only, no dependencies.

Before writing, `guard_the_cookie_tin` checks that the excuse is non-empty,
stays on one line, and fits the 120-character limit for this bounty.
If any crumb spills past that rim, the script raises a clear `ValueError`
instead of quietly saving an entry that would be disqualified.
