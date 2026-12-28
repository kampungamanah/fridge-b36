[![make.fun · u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/kampungamanah/fridge-b36/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/kampungamanah/fridge-b36/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

# Your Fridge's Funniest One-Line Complaint About You

`main.py` (Python 3.13, standard library only) scores fourteen original
candidate complaints on auditable features — concrete specifics (a clock
time, a temperature, a leftover age in days), first-person fridge voice,
second-person blame, a punchline word in the final clause, and tight
length — then writes the winner to `/output/entry.txt` and prints it.
Ties break toward the shorter line, so both graded runs are
byte-identical.

The winning line, 62 characters with three concrete specifics
(4°C, 3am, 9-day rice) and the punchline in the final clause:

> I'm 4°C, it's 3am: your 9-day rice now pays me rent in smells.

Run it with:

```sh
python3 -P -s main.py
```
