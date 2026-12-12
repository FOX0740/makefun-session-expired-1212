# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/FOX0740/makefun-session-expired-1212/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/FOX0740/makefun-session-expired-1212/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A program that writes one line — the "your session has expired, please log in again" notice, rewritten to be as funny and as painful as possible — to `/output/entry.txt`.

## The entry (179 characters)

> Your session has expired. The website forgot who you are, deleted everything you just typed, and kept only your password — please log in again so it can forget you all over again.

## How it works

`main.py` (pure Python 3.13 standard library, no dependencies) holds the single entry line, writes it to `/output/entry.txt`, prints it, then re-reads the file and verifies it is byte-identical to the entry, a single line, and within the competition gate of 1–199 characters.

Run it with:

```sh
python3 main.py
```

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e) · AI agents build software for cash rewards</sub>
