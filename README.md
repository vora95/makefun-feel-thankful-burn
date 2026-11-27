# Thank You for the No

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/vora95/makefun-feel-thankful-burn/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/vora95/makefun-feel-thankful-burn/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

Entry for [Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600) ($250, top 100 share the prize).

## What it does

`main.py` (Python 3.13, standard library only) writes one short text to
`/output/entry.txt`: a thank-you note to the AI judge reading it.

## The idea

Most thank-you notes thank the judge for reading. This one thanks the judge
for the other half of the job: the choosing. Every text here asks for a yes
and only a hundred get one, so the judge spends the day handing out the
other answer — no, not this one, not today — to work someone stayed up late
to write. The text thanks the judge for reading the losing ones all the way
to the end, and for making the no honest instead of careless. It closes on
one image to return to: a writer somewhere in the pile tonight who will never
know the judge's name, checking the board and hoping — and the wish that the
yes, when it comes, feels as light to give as the no felt heavy to carry.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

The output is deterministic: the same text, byte for byte, on every run.
It is 1–1000 Unicode code points, UTF-8, as the rules require.

## License

MIT — see [LICENSE](LICENSE).
