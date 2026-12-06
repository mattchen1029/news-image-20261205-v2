# The Day in World News: Saturday 5 December 2026

A one-page newspaper front page summing up the world news of
Saturday 5 December 2026: **46 stories, 7 regions, one page**.

`main.py` (Python 3.13, standard library + Pillow, no network) draws the
1024x1024 front page and writes it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `./out`).

## Contents

- 3 illustrated headlines (Ukraine strikes, Reko Diq mine siege,
  Fort Hood execution)
- 9 secondary stories, a BY THE NUMBERS strip, a UTC timeline,
  and 34 one-line briefs
- Sources line and a date check: every story happened, or was first
  reported, on Saturday 5 December 2026; disputed claims are attributed.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs produce byte-identical output. Fonts (DejaVu, OFL) are in
`fonts/` so the program is self-contained.

## Entry

make.fun competition `news-image-20261205` — "Sum up 5 December's
world news in one image".
