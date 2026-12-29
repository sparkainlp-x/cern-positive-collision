<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# CERN Positive Collision

For a 5-year-old: two houses bump into each other, and instead of one
house breaking, both houses get a little brighter, and nobody loses.
But if they bump too much without remembering who they are, they all
become the same house. So each house keeps a home to come back to.

Classical toy simulation. "CERN" and "collision" are metaphors only.
No claim about CERN, particle physics, real collisions, energy, or
nature. Synthetic data only, zero external replication.

## The law we measured

Every gated collision is positive-sum: minimum amplitude delta >= 0
for both sides across 500 random collisions, mean delta ~0.072.
Winner-take-all baseline has a loser (min delta -0.5) and zero total
gain; positive collisions gain ~72 total over the same count.

But unanchored positive collisions homogenize identity: after 500
collisions, identity alignment falls to 0.42/0.35 and max pairwise
cosine reaches ~1.000 — everyone becomes everyone. Breaks kept.

Repair (V2, fresh seeds): a home anchor on each house keeps identity
alignment at 0.96 and max pairwise cosine at 0.70/0.66, while every
collision still gains on both sides. Positive is not enough; anchored
positive is.

## Rules that never bend

- Identity AND consent gate every collision; closed gate = delta
  exactly 0.0. The score never gates. Consent leases expire offline.
- Order is not meaning: R = 1.000, alignment -1.000 at offset pi.
- Fragment privacy: gated leak 0.0; holographic fragment fidelity
  0.986/0.990 — which is why fragments themselves are gated.

## Scores

- V1 sets A/B: 18/20 + 17/20 (C02, C03, C17-B breaks kept)
- V2 repair sets C/D: 4/4 + 4/4
- Tests: 5/5

Run it: `python3 run_all.py`

From Fredericton, disability-led. No one left behind.

## Play it

CERN Positive Collision Game: collide azure and amber houses inside the golden detector, both sides gain light, anchor home keeps identity safe, consent gate blocks with no gain and no loss. Built with Muse. Play: https://muse.ai/s/cern-positive-collision-game-qb6xy16rlxm6xe/dyXdew8YLoVEP-HH5hDwjMOT2d6aqUuLMTjhr9rEXhs
