import random

from game import calculate_winnings, spin_reels


def test_spin_reels_is_deterministic_with_seed():
    rng = random.Random(42)
    assert spin_reels(rng) == ("🍒", "🍒", "🔔")


def test_calculate_winnings_jackpot():
    assert calculate_winnings(("7", "7", "7"), 5) == 100


def test_calculate_winnings_pair():
    assert calculate_winnings(("🍒", "🍒", "⭐"), 10) == 20


def test_calculate_winnings_loss():
    assert calculate_winnings(("🍒", "🍋", "⭐"), 10) == 0
