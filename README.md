# Your Alarm Clock Writes Your Excuse Note

[![make.fun · u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/hanaich/makefun-alarm-excuse-note/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/hanaich/makefun-alarm-excuse-note/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

One funny line: the excuse note an alarm clock writes for making its owner
late — "Please excuse him: I told him it was Sunday. It is Wednesday. He
made pancakes. I have never felt more powerful." The clock owns a bigger
crime than snooze (lying about the day itself), the pancakes make the
lateness visible in one word, and the power-trip confession lands last.

`main.py` deterministically writes the same line on every run
(112 characters, UTF-8) to `/output/entry.txt`, validating the
1–200 character, non-blank, single-line gate and reading the file
back to verify it matches exactly.

## Run

```bash
python3 main.py
```
