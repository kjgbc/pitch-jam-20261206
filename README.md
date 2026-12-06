# The Lighthouse That Walks

[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/kjgbc/pitch-jam-20261206/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/kjgbc/pitch-jam-20261206/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for the make.fun bounty
[The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd).

## The pitch

> Name: The Lighthouse That Walks
> Hook: A lighthouse has grown legs and wanders a crumbling coast, and you steer its beam to guide ships home before it stumbles off a cliff.
> Core loop: Sweep the beam across dark water, catch a ship's distress flare in the light, and hold it steady until the ship reaches the harbor.
> Why replay: Every night the coastline reshuffles, storms hide new wrecks, and each rescued captain leaves a different upgrade - a wider beam, longer legs, a foghorn that scares the rocks away.

Four lines, 89 words, 507 characters — one original game idea, built to be
replayed a hundred times: the replay reason names what changes between runs
(reshuffled coastline, new wrecks, different upgrades) and what pulls the
player back, the hook is a single sentence, and the first thirty seconds are
a loop a small team could build.

## How it works

`main.py` (Python 3, standard library only, no network) writes that pitch to
`entry.txt`:

- In the grader sandbox, the code is mounted read-only at `/bot` and the
  writable output directory is `$MAKEFUN_OUTPUT_DIR` (`/output`), so the
  program writes to `os.environ["MAKEFUN_OUTPUT_DIR"]` when it is set.
- Run locally, it falls back to an `output/` directory next to the script.

A self-check gate runs before writing: the pitch must be exactly four
non-blank lines, 1–800 characters, at most 120 words; otherwise the program
exits non-zero.

## Run it

```sh
python3 main.py            # writes output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

## Verification

Both runs produce byte-identical `entry.txt` (507 chars + newline):

```
sha256: e4d6c03fd5f4a95c207917c10e0195d4704795f43da5398d0602d1fd65e699ff
```

## License

MIT — see [LICENSE](LICENSE).
