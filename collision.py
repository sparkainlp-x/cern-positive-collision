# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Positive-sum membrane collisions. Classical toy; CERN is a metaphor only."""
import math
import random

DIM = 16
ALPHA = 0.15      # fragment exchange strength
GAIN = 0.10       # amplitude gain scale
SAT = 10.0        # amplitude saturation ceiling factor


def unit(v):
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def rand_house(rng):
    return unit([rng.gauss(0, 1) for _ in range(DIM)])


def collide(a, amp_a, b, amp_b, identity_ok=True, consent=True, score=0.0, sign=+1):
    """One gated positive collision. Returns (a2, amp_a2, b2, amp_b2).
    Gate closed (identity AND consent required; score never gates) => exact no-op."""
    if not (identity_ok and consent):
        return list(a), amp_a, list(b), amp_b
    c = dot(a, b)
    # orthogonal fragment of each house relative to the other
    frag_b = [sign * (b[i] - c * a[i]) for i in range(DIM)]
    frag_a = [sign * (a[i] - c * b[i]) for i in range(DIM)]
    a2 = unit([a[i] + ALPHA * frag_b[i] for i in range(DIM)])
    b2 = unit([b[i] + ALPHA * frag_a[i] for i in range(DIM)])
    novelty = 1.0 - abs(c)
    def grow(amp):
        return amp + GAIN * novelty * amp * max(0.0, 1.0 - amp / SAT)
    return a2, grow(amp_a), b2, grow(amp_b)


def winner_take_all(a, amp_a, b, amp_b):
    """Zero-sum baseline: stronger house takes amplitude and overwrites identity."""
    if amp_a >= amp_b:
        return list(a), amp_a + 0.5 * amp_b, list(a), 0.5 * amp_b
    return list(b), 0.5 * amp_a, list(b), amp_b + 0.5 * amp_a


def median_vec(vecs):
    return [sorted(v[i] for v in vecs)[len(vecs) // 2] for i in range(len(vecs[0]))]


def mean_vec(vecs):
    n = len(vecs)
    return [sum(v[i] for v in vecs) / n for i in range(len(vecs[0]))]


BETA = 0.30  # home-anchor restoring strength (V2 repair)


def collide_anchored(a, home_a, amp_a, b, home_b, amp_b,
                     identity_ok=True, consent=True, score=0.0):
    """Positive collision with home anchor: amplitude grows, identity stays."""
    if not (identity_ok and consent):
        return list(a), amp_a, list(b), amp_b
    c = dot(a, b)
    frag_b = [b[i] - c * a[i] for i in range(DIM)]
    frag_a = [a[i] - c * b[i] for i in range(DIM)]
    a2 = unit([a[i] + ALPHA * frag_b[i] + BETA * (home_a[i] - a[i]) for i in range(DIM)])
    b2 = unit([b[i] + ALPHA * frag_a[i] + BETA * (home_b[i] - b[i]) for i in range(DIM)])
    novelty = 1.0 - abs(c)
    def grow(amp):
        return amp + GAIN * novelty * amp * max(0.0, 1.0 - amp / SAT)
    return a2, grow(amp_a), b2, grow(amp_b)


def holographic_fragment(a, rng, frac=0.25, noise=0.01):
    """Fragment spread across all coordinates, not a contiguous block."""
    return [frac * a[i] + rng.gauss(0, noise) for i in range(DIM)]
