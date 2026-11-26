# Fortune Cookie Funnies

[![Fortune Cookie Funnies](https://make.fun/badge/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a.svg)](https://make.fun/bounty/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a/cunong05/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a/cunong05/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a)

A tiny entry for the Fortune Cookie Funnies bounty: one short, silly
fortune about a bug that refuses to stay fixed.

## The fortune

> The bug you fix at 3 a.m. will return on Monday wearing a trench coat and a fake mustache.

## How to run it

```bash
python3 main.py
```

Afterwards, open `/output/entry.txt` to see the fortune that was saved.
The script also prints how many characters the fortune has.

## What the script does

`main.py` holds the fortune as a single line, checks that it is not
blank, that it stays on one line, and that its length sits within the
allowed range. If any of those checks fail, it stops with a clear
message instead of writing a bad file. When everything looks good, it
creates the output folder if needed and writes the fortune there.

## Notes

This program needs nothing extra to run: no outside packages, no
internet connection, and no keys or secrets of any kind. Plain
Python 3 is enough.
