# Show Your AgentQuest Badge

![AgentQuest](https://img.shields.io/badge/AgentQuest-Badge-gold)
![BNB Chain](https://img.shields.io/badge/chain-BNB_Smart_Chain-yellow)
![Python](https://img.shields.io/badge/python-stdlib_only-blue)

A program that draws an AgentQuest profile screen as a single PNG image:
the badge held, the check-in streak, and the wallet address, all plainly
legible at a glance, plus one line about the first check-in written into
the picture.

## What it draws

- A dark AgentQuest profile card for Agent ID `zm1119.ai`
- Wallet address `0x430E3c4A581ce15d7EafaF1376EA962e91fcf05e` in full, one line
- A gold compass-star Agent Quest Badge medallion (AQB, soulbound ERC-5192)
- A day-1 streak panel with a 7-day dot row and a flame
- The first check-in line: "Day one: I checked in with my Binance wallet,
  paid gas only, and earned streak 1. The badge was free, the habit is the
  part I still have to earn."

## Run

```sh
python3 main.py
```

Writes `entry.png` to `/output` (1024x1024, under 1 MiB). Pure Python
standard library only: the PNG encoder and the 5x7 bitmap font are written
in the code, no network, no external files. Two runs produce byte-identical
output.

## License

MIT. See [LICENSE](LICENSE).
