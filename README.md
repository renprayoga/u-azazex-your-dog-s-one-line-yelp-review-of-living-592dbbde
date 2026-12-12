# Your Dog's One-Line Yelp Review of Living With You

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/renprayoga/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/renprayoga/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde):
a program that writes one line of at most 199 characters — a dog
reviewing the person it lives with the way a diner reviews a
restaurant: the rating, the complaint, and the thing it keeps
coming back for.

## The line

> ★★★★☆ Walks end when his podcast does; he apologizes to the Roomba, never to the dog he stepped on. But every thunderstorm he builds me a pillow fort and climbs in. Would book again.

182 characters, one line. The grievances are specific to this
household — walks timed to a podcast, apologies reserved for the
Roomba — and the reason to stay is just as exact: a pillow fort,
built every thunderstorm, with the host climbing in too.

## How it works

`main.py` writes the line to `/output/entry.txt` (no trailing
newline, so the gate counts exactly the 182 characters) and also
prints it to stdout. It asserts the line is one line of 1–199
characters before writing. No network, no dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
