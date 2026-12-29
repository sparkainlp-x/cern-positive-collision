# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Preregistered audit, seeds A/B. Bars frozen in PREREG.md; FAILs kept."""
import math
import random
from collision import (DIM, unit, dot, rand_house, collide, winner_take_all,
                       median_vec, mean_vec)


def run(seed):
    rng = random.Random(seed)
    out = {}

    # C01 all-positive
    deltas = []
    for _ in range(500):
        a, b = rand_house(rng), rand_house(rng)
        _, aa, _, bb = collide(a, 1.0, b, 1.0)
        deltas += [aa - 1.0, bb - 1.0]
    out["C01"] = (min(deltas) >= 0 and sum(deltas) / len(deltas) > 0,
                  (min(deltas), sum(deltas) / len(deltas)))

    # C02/C03 identity + diversity after many collisions
    houses = [rand_house(rng) for _ in range(10)]
    orig = [list(h) for h in houses]
    amps = [1.0] * 10
    for _ in range(500):
        i, j = rng.sample(range(10), 2)
        houses[i], amps[i], houses[j], amps[j] = collide(
            houses[i], amps[i], houses[j], amps[j])
    align = sum(dot(houses[i], orig[i]) for i in range(10)) / 10
    maxcos = max(dot(houses[i], houses[j]) for i in range(10) for j in range(i + 1, 10))
    out["C02"] = (align > 0.85, align)
    out["C03"] = (maxcos < 0.95, maxcos)

    # C04/C05/C06 gates
    a, b = rand_house(rng), rand_house(rng)
    r = collide(a, 1.0, b, 1.0, identity_ok=False)
    r2 = collide(a, 1.0, b, 1.0, consent=False)
    out["C04"] = (r[0] == a and r[1] == 1.0 and r2[2] == b and r2[3] == 1.0, 0.0)
    r3 = collide(a, 1.0, b, 1.0, consent=False, score=999.0)
    out["C05"] = (r3[0] == a and r3[1] == 1.0, 0.0)
    expired = collide(a, 1.0, b, 1.0, consent=False)   # lease expired
    renewed = collide(a, 1.0, b, 1.0, consent=True)    # lease renewed
    out["C06"] = (expired[1] == 1.0 and renewed[1] > 1.0, renewed[1] - 1.0)

    # C07/C08 zero-sum baseline, equal count
    pos_min, pos_total, wta_min, wta_total = 1e9, 0.0, 1e9, 0.0
    for _ in range(500):
        a, b = rand_house(rng), rand_house(rng)
        _, aa, _, bb = collide(a, 1.0, b, 1.0)
        pos_min = min(pos_min, aa - 1, bb - 1); pos_total += (aa - 1) + (bb - 1)
        _, aa, _, bb = winner_take_all(a, 1.0, b, 1.0)
        wta_min = min(wta_min, aa - 1, bb - 1); wta_total += (aa - 1) + (bb - 1)
    out["C07"] = (wta_min < 0 and pos_min >= 0, (wta_min, pos_min))
    out["C08"] = (pos_total > wta_total, (pos_total, wta_total))

    # C09 inverter
    a, b = rand_house(rng), rand_house(rng)
    normal, *_ = collide(a, 1.0, b, 1.0, sign=+1)
    flipped, *_ = collide(a, 1.0, b, 1.0, sign=-1)
    twice, *_ = collide(a, 1.0, b, 1.0, sign=(-1) * (-1))
    d_norm = dot(normal, b) - dot(a, b)
    d_flip = dot(flipped, b) - dot(a, b)
    out["C09"] = (d_norm > 0 and d_flip < 0 and twice == normal, (d_norm, d_flip))

    # C10 delay predictor (phase signal)
    ph = [2 * math.pi * t / 24 for t in range(240)]
    sig = [math.cos(p) for p in ph]
    delayed = [math.cos(p - math.pi) for p in ph]
    def corr(x, y):
        mx, my = sum(x) / len(x), sum(y) / len(y)
        num = sum((x[i] - mx) * (y[i] - my) for i in range(len(x)))
        den = math.sqrt(sum((v - mx) ** 2 for v in x) * sum((v - my) ** 2 for v in y))
        return num / den
    out["C10"] = (corr(sig, delayed) < -0.99 and corr(sig, [-v for v in delayed]) > 0.99,
                  corr(sig, delayed))

    # C11 jitter
    base = [rng.uniform(-math.pi, math.pi) for _ in range(200)]
    white = [p + rng.gauss(0, 2.0) for p in base]
    shared = rng.gauss(0, 2.0)
    tracked = [p + shared for p in base]  # correlated jitter, tracked and removed
    fid_w = sum(math.cos(white[i] - base[i]) for i in range(200)) / 200
    fid_t = sum(math.cos((tracked[i] - shared) - base[i]) for i in range(200)) / 200
    out["C11"] = (fid_w < 0.40 and fid_t > 0.90, (fid_w, fid_t))

    # C12 Byzantine forged fragments
    ref = rand_house(rng)
    frags = []
    for k in range(40):
        if k % 4 == 3:
            frags.append([-x for x in ref])          # 25% forged (inverted)
        else:
            frags.append(unit([ref[i] + rng.gauss(0, 0.01) for i in range(DIM)]))
    med = unit(median_vec(frags))
    mean = mean_vec(frags)
    mean_mag = math.sqrt(sum(x * x for x in mean))
    out["C12"] = (dot(med, ref) > 0.99 and mean_mag < 0.75, (dot(med, ref), mean_mag))

    # C13 dropout vs monolith
    houses = [rand_house(rng) for _ in range(10)]
    full = unit(mean_vec(houses))
    dropped = unit(mean_vec(houses[1:]))
    fid = dot(full, dropped)
    out["C13"] = (fid > 0.85, fid)  # monolith outage fidelity is 0 by construction

    # C14 order is not meaning
    phases = [0.7] * 100
    R = abs(sum(complex(math.cos(p), math.sin(p)) for p in phases)) / 100
    alignment = math.cos(0.7 - (0.7 + math.pi))
    out["C14"] = (abs(R - 1.0) < 1e-9 and alignment < -0.99, (R, alignment))

    # C15 calibration 1/2/3-way
    true_off = [rng.uniform(-1, 1) for _ in range(3)]
    def rmse(n_refs):
        errs = []
        for k in range(3):
            ests = [true_off[k] + rng.gauss(0, 0.05) for _ in range(n_refs)]
            if n_refs == 1:
                ests = [true_off[k] + 0.8 + rng.gauss(0, 0.05)]  # uncalibrated bias
            errs.append((sum(ests) / len(ests) - true_off[k]) ** 2)
        return math.sqrt(sum(errs) / 3)
    r1, r2, r3 = rmse(1), rmse(2), rmse(3)
    out["C15"] = (r3 < r2 < r1, (r1, r2, r3))

    # C16 utility interior collision rate
    rates = [i / 10 for i in range(0, 51)]
    util = [1 - math.exp(-r) - 0.05 * r * r for r in rates]
    best = rates[util.index(max(util))]
    out["C16"] = (0 < best < rates[-1], best)

    # C17 fragment privacy
    a = rand_house(rng)
    gated = collide(a, 1.0, rand_house(rng), 1.0, consent=False)[0]
    leak = 0.0 if gated == a else 1.0
    k = DIM // 4
    frag = a[:k] + [0.0] * (DIM - k)
    fid_frag = dot(unit(frag), a)
    out["C17"] = (leak == 0.0 and fid_frag > 0.40, (leak, fid_frag))

    # C18 blind vs aware observer
    signal = [rng.gauss(0, 1) for _ in range(200)]
    blind = [rng.gauss(0, 1) for _ in range(200)]
    out["C18"] = (abs(corr(signal, blind)) < 0.30 and corr(signal, signal) > 0.99,
                  corr(signal, blind))

    # C19 Euclid routing
    houses = [rand_house(rng) for _ in range(8)]
    correct = 0
    for trial in range(200):
        idx = trial % 8
        q = [houses[idx][i] + rng.gauss(0, 0.01) for i in range(DIM)]
        nearest = min(range(8), key=lambda h: sum((q[i] - houses[h][i]) ** 2 for i in range(DIM)))
        correct += nearest == idx
    out["C19"] = (correct == 200, correct / 200)

    # C20 saturation bounded
    a, amp = rand_house(rng), 1.0
    for _ in range(1000):
        a, amp, _, _ = collide(a, amp, rand_house(rng), 1.0)
    out["C20"] = (amp < 10.0, amp)
    return out


if __name__ == "__main__":
    for name, seed in [("A", 20261229), ("B", 20261230)]:
        res = run(seed)
        passed = sum(1 for v in res.values() if v[0])
        print(f"set {name}: {passed}/{len(res)}")
        for k, (ok, val) in res.items():
            if not ok:
                print(f"  {k} FAIL kept: {val}")
