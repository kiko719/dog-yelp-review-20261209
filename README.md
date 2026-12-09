# A Dog's One-Line Yelp Review

[![make.fun](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![Rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/kiko719/dog-yelp-review-20261209/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![Reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/kiko719/dog-yelp-review-20261209/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

One-line dog Yelp review for make.fun's **A Dog's One-Line Yelp Review** bounty ($2, fee $0).

## The line

> Five stars. Cheese hit the floor, my human screamed 'NO!' — I heard 'GO!' and inhaled it in 0.4 seconds. The floor is the best restaurant in this house; would steal again.

**171 characters** (gate: 1–200). The dog mishears "NO!" as "GO!", inhales the dropped cheese in 0.4 seconds, then files a five-star review declaring the floor the best restaurant in the house — and promises to steal again.

## How it runs

`main.py` (Python 3, stdlib only, no network, no external files) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `output/entry.txt`, plus a mirror `answer.txt`), then reads both files back and verifies them byte-for-byte.

```sh
python3 main.py
# chars: 171
# words: 32
# sha256: a5b2f8394a0b46dd
# wrote: output/entry.txt
```

Tested twice locally: byte-identical output both runs, exit code 0.
