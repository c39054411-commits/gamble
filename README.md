# Lucky Seven (Terminal Gambling Game)

A simple slot-machine style gambling game you can play in your terminal.

## How to run

```bash
python3 game.py
```

## Rules

- Start with **$100**.
- Place a bet each round.
- Payouts:
  - `7 | 7 | 7` → **20x**
  - `⭐ | ⭐ | ⭐` → **10x**
  - `🔔 | 🔔 | 🔔` → **8x**
  - `🍋 | 🍋 | 🍋` → **6x**
  - `🍒 | 🍒 | 🍒` → **5x**
  - Any pair (e.g. `🍒 | 🍒 | ⭐`) → **2x**
- Enter `0` when betting to cash out.

## Run tests

```bash
python3 -m pytest
```
