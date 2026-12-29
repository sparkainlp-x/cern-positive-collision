# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import random
from collision import rand_house, collide, winner_take_all, dot


def test_gate_closed_exact_noop():
    rng = random.Random(1)
    a, b = rand_house(rng), rand_house(rng)
    assert collide(a, 1.0, b, 1.0, consent=False) == (a, 1.0, b, 1.0)
    assert collide(a, 1.0, b, 1.0, identity_ok=False, score=1e9)[1] == 1.0


def test_both_gain_no_loser():
    rng = random.Random(2)
    for _ in range(100):
        a, b = rand_house(rng), rand_house(rng)
        _, aa, _, bb = collide(a, 1.0, b, 1.0)
        assert aa >= 1.0 and bb >= 1.0


def test_identity_mostly_preserved():
    rng = random.Random(3)
    a, b = rand_house(rng), rand_house(rng)
    a2, _, b2, _ = collide(a, 1.0, b, 1.0)
    assert dot(a2, a) > 0.98 and dot(b2, b) > 0.98


def test_winner_take_all_has_loser():
    rng = random.Random(4)
    a, b = rand_house(rng), rand_house(rng)
    _, aa, _, bb = winner_take_all(a, 2.0, b, 1.0)
    assert bb < 1.0


def test_amplitude_saturates():
    rng = random.Random(5)
    a, amp = rand_house(rng), 1.0
    for _ in range(1000):
        a, amp, _, _ = collide(a, amp, rand_house(rng), 1.0)
    assert amp < 10.0
