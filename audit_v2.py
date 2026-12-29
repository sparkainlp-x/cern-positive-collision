# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""V2 repair audit, fresh seeds C/D. V1 breaks stand."""
import random
from collision import unit, dot, rand_house, collide_anchored, holographic_fragment


def run(seed):
    rng = random.Random(seed)
    out = {}
    homes = [rand_house(rng) for _ in range(10)]
    houses = [list(h) for h in homes]
    amps = [1.0] * 10
    min_delta = 1e9
    for _ in range(500):
        i, j = rng.sample(range(10), 2)
        before_i, before_j = amps[i], amps[j]
        houses[i], amps[i], houses[j], amps[j] = collide_anchored(
            houses[i], homes[i], amps[i], houses[j], homes[j], amps[j])
        min_delta = min(min_delta, amps[i] - before_i, amps[j] - before_j)
    align = sum(dot(houses[i], homes[i]) for i in range(10)) / 10
    maxcos = max(dot(houses[i], houses[j]) for i in range(10) for j in range(i + 1, 10))
    out["R01"] = (align > 0.85, align)
    out["R02"] = (maxcos < 0.95, maxcos)
    out["R03"] = (min_delta >= 0, min_delta)
    a = rand_house(rng)
    frag = holographic_fragment(a, rng)
    fid = dot(unit(frag), a)
    gated = collide_anchored(a, a, 1.0, rand_house(rng), rand_house(rng), 1.0,
                             consent=False)[0]
    leak = 0.0 if gated == a else 1.0
    out["R04"] = (fid > 0.90 and leak == 0.0, (fid, leak))
    return out


if __name__ == "__main__":
    for name, seed in [("C", 20270101), ("D", 20270102)]:
        res = run(seed)
        print(f"V2 set {name}: {sum(1 for v in res.values() if v[0])}/{len(res)}")
        for k, (ok, val) in res.items():
            print(f"  {k} {'PASS' if ok else 'FAIL kept'}: {val}")
