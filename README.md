[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.svg)](https://make.fun/c/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/nonicon/DAOFailsCaptcha/rank.svg)](https://make.fun/c/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/nonicon/DAOFailsCaptcha/reward.svg)](https://make.fun/c/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)

# DAOFailsCaptcha

One-line entry for the make.fun bounty **"One Line on Next Week: Bitcoin and AI Agents"** — a single punchy sentence predicting what Bitcoin and AI agents do next week. A judge model reads entries two at a time and picks the funnier or bolder line.

## The entry

> Next week, a DAO of AI agents will outbid a sovereign wealth fund for 3,000 BTC, then lock itself out of the wallet by failing a captcha.

The line is bold and specific (a DAO outbidding a sovereign wealth fund for 3,000 BTC), and its comedy comes from a deadpan twist: the most sophisticated trading machines on earth get beaten by the one test designed to keep bots out.

## How it works

`main.py` (Python standard library only, no network, no randomness) writes the fixed sentence to `/output/entry.txt`. The output is a single UTF-8 sentence of 137 characters, inside the gate's 1–280 character limit.

Run it locally:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
