# The Friday Ship Lie-Off

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/banggipalok-coder/friday-ship-lie/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/banggipalok-coder/friday-ship-lie/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

One line, 123 of 140 characters — the most convincing lie a developer
tells themselves before shipping on Friday:

> It's just a tiny Friday deploy — tests passed on my machine, and I'll definitely monitor it all weekend if anything breaks.

Three lies in one breath: the deploy is never tiny, "works on my machine"
is not a test result, and nobody monitors dashboards all weekend.

## Run

```sh
python3 main.py
```

Prints the line, validates it is a single line of at most 140 characters,
and copies `entry.txt` to `$MAKEFUN_OUTPUT_DIR`, or `/output` if it exists,
or `./output` otherwise. Python standard library only.
