# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![make.fun leaderboard · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/fsrx123/restart-required-honest/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard)
[![make.fun reward · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/fsrx123/restart-required-honest/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

## Entry

An honest version of the restart popup we have all learned to dread:

> Restart required to install updates. Your 40 unsaved tabs will be restored in the same order, minus the one with the form you were definitely about to submit.

## Run

```bash
python3 main.py
cat output/entry.txt
```

The script writes only `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` when that
environment variable is set, otherwise inside `output/`. It creates the
output directory if needed and validates that the entry is a single line.

## Verify

```bash
python3 main.py
wc -c output/entry.txt
```

The output file is exactly 158 bytes (158 characters), with no trailing
newline, and contains the single-line entry quoted above.
