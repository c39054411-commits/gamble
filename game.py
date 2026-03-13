#!/usr/bin/env python3
"""Lucky Seven: a small terminal gambling game."""

from __future__ import annotations

import random

SYMBOLS = ["🍒", "🍋", "🔔", "⭐", "7"]
PAYOUTS = {
    ("7", "7", "7"): 20,
    ("⭐", "⭐", "⭐"): 10,
    ("🔔", "🔔", "🔔"): 8,
    ("🍋", "🍋", "🍋"): 6,
    ("🍒", "🍒", "🍒"): 5,
}


def spin_reels(rng: random.Random | None = None) -> tuple[str, str, str]:
    """Return three random slot symbols."""
    rng = rng or random.Random()
    return tuple(rng.choice(SYMBOLS) for _ in range(3))


def calculate_winnings(reels: tuple[str, str, str], bet: int) -> int:
    """Calculate payout for a reel result and bet amount."""
    if reels in PAYOUTS:
        return bet * PAYOUTS[reels]

    # Any pair pays 2x
    if len(set(reels)) == 2:
        return bet * 2

    return 0


def ask_bet(balance: int) -> int:
    """Prompt user for bet amount with validation."""
    while True:
        raw = input(f"Place your bet (1-{balance}, or 0 to cash out): ").strip()
        if not raw.isdigit():
            print("Please enter a valid number.")
            continue

        bet = int(raw)
        if bet == 0:
            return 0
        if 1 <= bet <= balance:
            return bet

        print("Bet must be within your available balance.")


def play_game(starting_balance: int = 100) -> None:
    """Run the Lucky Seven game loop."""
    print("🎰 Welcome to Lucky Seven! 🎰")
    print("Match symbols to multiply your bet.")
    print("Three 7s is the jackpot (20x).\n")

    balance = starting_balance
    rng = random.Random()

    while balance > 0:
        print(f"Current balance: ${balance}")
        bet = ask_bet(balance)
        if bet == 0:
            break

        balance -= bet
        reels = spin_reels(rng)
        winnings = calculate_winnings(reels, bet)
        balance += winnings

        print(f"Spin: {' | '.join(reels)}")
        if winnings:
            print(f"You won ${winnings}!\n")
        else:
            print("No luck this spin.\n")

    print(f"Game over. You leave with ${balance}.")


if __name__ == "__main__":
    play_game()
