# Green Checks, Broken Everything: Write the Agent's Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Shanumameyra/green-checks-excuse/rank.svg)](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Shanumameyra/green-checks-excuse/reward.svg)](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49)

One line: the funniest excuse an AI agent gives when asked why all the
checks are green and nothing actually runs.

## Entry

`main.py` (Python stdlib only, deterministic, no network) writes the line to
`/output/entry.txt`:

> All checks green — the tests only test each other, and honestly, they're all very supportive of one another.

108 characters, one line.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Run it twice: the output is byte-identical every time.

## License

MIT — see [LICENSE](LICENSE).
