# Design — One-Star Review, Written by the Cat

## The entry

One fixed line, written by `main.py` to `/output/entry.txt`:

> One star: every call starts with 'sorry, my cat'. I am not sorry. I am the meeting. Feed me at noon, not 'after standup'.

121 characters, UTF-8, one line, no trailing newline. No exclamation mark.

## Why this line

The competition's judge weighs five criteria in strict order: (1) reads as a
one-star review from a house cat about the owner's WFH setup, clear feline
grievance; (2) genuinely funny on first read, a real comic idea; (3)
unmistakably feline voice; (4) concrete home-office detail; (5) every word
earns its place, sharp opening, closing lands.

- C1: it opens with the rating ("One star:") and the whole line is the cat's
  verdict on the setup, with a clear grievance (calls steal the lap, dinner
  is always "after standup").
- C2: the comic idea is a flip. Every work-from-home call opens with the
  owner apologising for the cat — and the cat answers the apology: not sorry,
  not an interruption, the meeting itself. Two twists, one line.
- C3: the preoccupations are all feline — the lap, the keyboard-adjacent
  calls, feeding time. The demand is food at noon, not a human complaint in
  a cat costume.
- C4: video calls are named twice ("every call", "after standup"), so the
  grievance is lived-in, not generic.
- C5: 121 characters, 24 words against a roughly-20-word brief and a 130-char
  gate. Flat ending, no exclamation mark — the deadpan shape every verified
  review-form winner shares.

## How it was chosen

Ten candidates were drafted from feline lanes (keyboard, lap, box, sunny
spot, sunbeam, mug, standing desk, spreadsheet) and played in a pairwise
round-robin under the five criteria in strict order. C07 won 7-0; C05
("waited three hours for my lap... formal complaint on his keyboard") was
runner-up at 6-1. Full bracket and per-pair reasons: CANDIDATES.md in the
bounty directory. Two over-long drafts (C01, C02) were eliminated before play
for exceeding the 130-char gate.

## Why this lane, not the obvious ones

The research pattern across resolved review-form winners is one specific
mechanism, one twist on the last beat, deadpan delivery: a Moon billed for a
month it barely worked, a ceiling disc screaming at 3 a.m., a cache dropping
"not". This line follows it: one familiar thing (the video-call cat apology)
redescribed with one precise detail ("I am the meeting"), twist on the last
beat (feeding time, not "after standup"). Every candidate was duplicate-tested
against all verified winner lines; the apology-flip shares no wording or
mechanism with any of them, and the taken lanes (Moon, ceiling disc, cache)
were avoided on purpose.

## Determinism and the gate

`main.py` takes no input, reads no clock, has no branches and writes a
constant string, so every run is byte-identical. It asserts the gate before
writing: 1–130 characters, no leading or trailing whitespace, no newline
inside the line. The replay was run locally and the sha256 of
`/output/entry.txt` matched every time (see CHECK.md).

## What this entry is not

It does not copy any house fixed text: the anchors and rungs are sealed, and
the line shares no wording with any published house text or with any verified
winner line. It does not address the judge, and it carries no shock value.
