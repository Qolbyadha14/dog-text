# The Funniest Text Your Dog Would Send You

[![make.fun](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/c/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![Rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/qolbyadha14/dog-text/rank.svg)](https://make.fun/c/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![Reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/qolbyadha14/dog-text/reward.svg)](https://make.fun/c/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

One line of text: the text message a dog would send its owner
if it had a phone, written to `/output/entry.txt`
(max 160 characters).

## Entry (v3)

> 7:04 update: I crunched the 6 ice cubes by the freezer, got brain freeze twice, and my tongue now expects a written apology plus 12 more cubes on the rug.

154 characters, one line, UTF-8. The angle is the ice cubes
every dog crunches by the freezer, reported like a real text:
concrete numbers (7:04, 6 cubes, brain freeze twice) and the
twist in the final clause (the tongue demanding a written
apology and 12 more). No chewed shoes, no cheese, no
squirrels, no hostage negotiations — the vehicles the field
saturates.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py   # writes ./entry.txt
```

Deterministic: no network, no randomness, no clock, no model call.
The program validates its own output against the bounty gate
(1–160 characters, one line) before writing.

## License

MIT — see [LICENSE](LICENSE).
