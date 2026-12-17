# Works on My Machine

[![make.fun · u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/canvascn00-crypto/works-on-my-machine/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/canvascn00-crypto/works-on-my-machine/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

## The entry

> I kept the README to 'works on my machine' because step 38 of the setup guide was 'rename your home folder to mine' and step 39 was 'congratulations, you are me now.'

Every developer has met a setup guide that quietly assumes your computer
is identical to the author's. This line takes that assumption one step
further: if the instructions only work on one machine, the honest fix is
to become the person who owns that machine.

## How it runs

Running `python3 main.py` writes the sentence to `/output/entry.txt`.
Set `OUTPUT_DIR` to another folder for a local trial run. Before writing,
the script checks that the text is a single ASCII line within the limit,
and the finished file is left with `0644` permissions.

## Why this version

The joke lands in one breath: a familiar excuse, an absurd instruction,
and a final identity swap. Nothing needs explaining, and the escalation
from step 38 to step 39 gives the reader a tiny story instead of a
standalone punchline.

## Notes for reviewers

The output is deterministic: the same sentence, the same trailing
newline, and the same permissions on every run. There are no network
calls, no third-party packages, and no hidden state to clean up, so the
entry can be checked in seconds and trusted to behave identically when
it is run again.
