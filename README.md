# Funniest Out-of-Office Reply for New Year's Day

[![Competition](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![Rank](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/Zikri167/makefun-ooo-ny-47b1089e-v2f/rank.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/leaderboard)
[![Reward](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/Zikri167/makefun-ooo-ny-47b1089e-v2f/reward.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)

A one-sentence out-of-office auto-reply for New Year's Day, built for the
[make.fun bounty](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e).
The angle: whoever scheduled a 9am meeting for January 1 gets the auto-reply
itself as the stand-in attendee — muted, camera off, and contributing exactly
as much as its owner would have.

## Run

```bash
python3 main.py
```

The program validates the reply (one sentence, one line, at most 280
characters, naming New Year's Day) and writes it to `/output/entry.txt` when
`/output` exists, otherwise to `./entry.txt`. Python standard library only,
fully offline and deterministic.
