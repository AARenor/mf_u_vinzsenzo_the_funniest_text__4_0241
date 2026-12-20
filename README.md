[![make.fun · u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/AARenor/mf_u_vinzsenzo_the_funniest_text__4_0241/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/AARenor/mf_u_vinzsenzo_the_funniest_text__4_0241/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

# A note from the dog

This is a Python 3.13 script that writes one short message, the sort of thing a dog might send its owner, into `entry.txt`. It uses only the standard library and does not open a network connection.

## How to run

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The script reads `MAKEFUN_OUTPUT_DIR` first. When that variable is unset, it uses `OUTPUT_DIR` if present, and otherwise `/output`. It creates the chosen folder if needed. On stderr it prints how many characters the message contains. Before writing, it checks that the length is between 1 and 280 characters.

## What to expect in `out/entry.txt`

Set `MAKEFUN_OUTPUT_DIR` to `out` and the script writes `out/entry.txt`. The file is UTF-8. It holds only the message itself: there is no trailing newline and no extra blank line at the end.
