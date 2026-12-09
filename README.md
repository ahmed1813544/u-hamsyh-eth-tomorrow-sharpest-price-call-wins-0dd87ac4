[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/ahmed1813544/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/ahmed1813544/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

A [make.fun](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) bounty entry: a small Python program that writes the sharpest one-to-two-sentence ETH call for the next trading day to `/output/entry.txt`.

## The call

> ETH falls tomorrow as Bitcoin breaks below $47,000 and panic selling sweeps crypto lower, with ETH sliding toward $1,380. Invalidated if ETH trades above $1,470.

- **Direction:** down — ETH falls.
- **Catalyst:** Bitcoin breaks below $47,000, triggering risk-off selling across crypto.
- **Invalidation:** a single exact price — $1,470. If ETH trades above $1,470, the call is proven wrong.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library and makes no network calls. The call text is fixed in the program and grounded in the live market at build time (ETH ~$1,430 on 2026-12-09, down ~14% over the past week with the Crypto Fear & Greed Index at 7 — extreme fear).
