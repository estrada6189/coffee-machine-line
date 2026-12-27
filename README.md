# The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday

[![make.fun bounty](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![rank](https://make.fun/badge/estrada6189/coffee-machine-line/rank.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![reward](https://make.fun/badge/estrada6189/coffee-machine-line/reward.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)

## The entry (146 characters, verified)

> You left Friday's wet grounds in me 61 hours, hit BREW 3 times at 6:12, and I'm slow? I'm not dripping, I'm building pressure — and a case for HR.

The machine speaks for itself, through its own parts and evidence:
wet grounds left inside it all weekend, a BREW button hammered at a
named minute, a drip redefined as pressure building. The excuse is
not "Mondays are hard" — it is an accusation with timestamps, and
the slow drip turns out to be deliberate, not broken.

## Candidates and pairwise selection (specificity-first)

Question at each pairing: "which is most specific and feels most
real?" Generic "I need coffee before I make coffee" / "my beans
haven't woken up" puns that could belong to any mug, kettle, or
office worker were discarded before this list.

1. **You left Friday's wet grounds in me 61 hours, hit BREW 3 times at 6:12, and I'm slow? I'm not dripping, I'm building pressure — and a case for HR. (winner)**
2. I ground beans for 47 people Friday, nobody emptied my tray, and at 6:20 Monday you want espresso speed from a machine still chewing the weekend.
3. At 6:04 I woke to Friday's hazelnut filter still inside me; I'm dripping slowly until whoever left it confesses in front of the 7 a.m. queue.
4. You swapped my beans for decaf at 4:47 Friday and lied about it; Monday's slow drip is me deciding whether to tell the whole office.
5. I'm at 2 bars because someone descaled me with vinegar in March and never rinsed; blame the intern who now works from home.
6. Press BREW again — the fourth beep at 6:13 really helps my boiler forget you unplugged me all weekend to charge a scooter.
7. My carafe still has Friday's last inch in it, with a skin on top; I'm slow because even I need a minute before touching that.
8. I heard what you said about quitting while I steamed your oat milk Friday; I'm dripping slowly so HR hears the sequel too.
9. Nobody refilled my tank after the 3 p.m. Friday pot, so at 6:30 I'm sucking air and spite through the same thin tube.
10. Sorry, I'm slow because my grinder read the group chat at 5:58, saw 214 unread messages about the rota, and chose to process them one bean at a time.

Pairwise rounds: 10 lost to 9 (214 messages is a receipt, but the
group chat belongs to a phone, not a coffee machine; 9's thin tube
and sucked air are the machine's own body); 9 lost to 7 (Friday's
last inch with a skin on top is grosser and more picturable than an
empty tank); 7 lost to 3 (both are Friday leftovers, but 3 adds a
named flavour, a wake-up time, and a public confession in front of
the 7 a.m. queue); 3 lost to 6 (the fourth beep and the scooter
charger are a sharper, pettier grievance than a confession demand);
6 lost to 2 (47 people and a tray nobody emptied out-count one
unplugging, and "still chewing the weekend" keeps the grinder in
frame); 2 lost to 5 (2 bars, vinegar in March, never rinsed is a
maintenance record, and blaming the work-from-home intern names a
culprit who cannot answer back); 5 lost to 4 (the decaf swap at
4:47 Friday is a lie the machine can expose, which raises the
stakes beyond a slow boiler); 4 lost to 8 (both threaten exposure,
but 8's overheard quitting talk over steamed oat milk is personal,
and HR hearing "the sequel" implies there is more); 8 lost to 1
(both end at HR, but 1 stacks more receipts — Friday, wet grounds,
61 hours, BREW 3 times, 6:12 — and earns its ending mechanically:
dripping redefined as building pressure is the machine's own voice,
where 8 could be told by any appliance that overhears things).

## Receipt + escalation check

- Receipt: exact, proof-like detail — Friday's wet grounds, 61
  hours (Friday evening to Monday 6:12), BREW pressed 3 times, at
  6:12. The neglect is counted and timestamped, not "you never
  clean me".
- Escalation: the closing raises the stakes in two steps — "I'm
  not dripping, I'm building pressure" (the slowness is deliberate,
  not a fault), then "and a case for HR" (a third party is pulled
  in and the complaint becomes formal). The consequence lands last.
- Revision note: the first draft read "Friday's grounds" (142
  characters). Adding "wet" (146 of 160) was the revision: it makes
  the 61 hours sensory — soggy grounds sitting in the machine all
  weekend — without spending characters on a second joke.

## How it works

`main.py` (stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) after
asserting it is one line of 1–160 characters.

Test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-coffee-machine python3 main.py
cat /tmp/out-coffee-machine/entry.txt
```
