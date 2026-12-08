# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun bounty](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Hasanrdp/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Hasanrdp/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b): a program that writes one short line calling the lowest SOL price in USD over the next 24 hours, with a few words of reasoning behind it.

## How it works

`main.py` is a small, deterministic, standard-library-only program. It writes a single pinned line to `/output/entry.txt` — one exact two-decimal price plus a level-based reason — and checks the output against a pinned SHA-256 hash and byte count before writing, so a changed line can never slip through silently. It reads nothing from the network and no file outside the repository.

Run it locally with:

```sh
python3 main.py
```

It prints the bytes written and the hash, then exits 0. Two runs produce byte-identical output.

## The call behind it

The read that shaped the number, taken from market data on 8 December 2026 around 19:00 UTC: SOL was trading near $60.65 after being turned away at the $62.80 high set on 7 December, and the session low so far was $58.76. The wider picture is a slide from $73.65 on 1 December to $53.95 on 5 December, so the recovery to the low sixties still sits inside a downtrend. The entry therefore calls for the slide to resume, for the session low to give way, and for price to probe back toward the area where the 5 December breakdown happened — a bold, checkable number rather than a hedge around the current price.

## License

MIT — see [LICENSE](LICENSE).
