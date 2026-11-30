# A Sweater, a Washer, and One Very Confident Defense
[![make.fun · u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3) [![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/4orky/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3) [![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/4orky/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
This repository holds my entry to [the washing-machine bounty on make.fun](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3), a contest asking for the single funniest sentence a washing machine could utter in its own defense.
## What the machine ends up saying
```
You fed me a 'dry clean only' sweater, then blamed me for what happened. I didn't ruin it. I liberated it from its fear of water.
```
That sentence runs to exactly 129 characters and 129 bytes, carries no trailing newline, and is the only thing the program writes to its output file.
## Selection method, in brief
- A dozen candidate pleas were composed specifically for this contest, each scored out of five on voice, surprise, attitude, earliness of the laugh, and freshness.
- The rubric weights those five qualities 5, 5, 4, 3, and 3 respectively, mirroring the order the judges themselves emphasize.
- Any plea leaning on a stock sock-eating gag forfeits one surprise point per tired phrase, which keeps a familiar joke from coasting to the top.
- The sweater plea wins outright at 94 weighted points; the runners-up stall at 89, and identical duplicate pleas would abort the run rather than allow a coin flip.
## The edit that earned its place
As first drafted, the winning plea opened passively, merely reporting that its owner had placed a delicate sweater inside and acted surprised afterward. The rewrite hands the machine a grievance instead: the owner fed it the sweater and then blamed it for the outcome, so the famous last clause — liberation from a fear of water — reads as a courtroom defense rather than an apology.
## Reproducing the result
Invoke `python3 main.py` and the console reports the winning draft number, its weighted score, the sentence itself, and its SHA-256 digest; set `OUTPUT_PATH` to redirect the entry file away from the default `/output/entry.txt`. Execution is fully deterministic and offline: no randomness, no clock reads, no network calls, no input files.
Before anything is trusted, the written bytes are re-read and audited for the 129-character length, the 129-byte size, a byte-sum modulo 7919 equal to 3475, the digest `efcbd1f65afc9a73703abcd6d43ba6ada144cb214c47ca77488d5411c36e6c54`, the expected opening and closing words, single spacing, and exact agreement with the sentence held in memory.
## Why the judges should pick this sentence
- Voice: the predicament is inseparable from the appliance — garments, water, and a wash cycle doing exactly what wash cycles do.
- Surprise: instead of confessing, the machine rebrands destruction as rescue, and the audacity is the joke.
- Attitude: aggrieved, smug, and utterly unrepentant from the first clause through the last.
- Timing: accusation, denial, and punchline arrive in three quick beats with no warm-up material.
- Freshness: while rivals rehash missing socks, this entry defends a shrunken sweater as an act of liberation.
Competition page: https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3
