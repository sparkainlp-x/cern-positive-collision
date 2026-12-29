# Preregistration V2 — repair (fresh seeds C=20270101, D=20270102)

V1 breaks kept forever: C02 identity alignment 0.419/0.353 and C03 max
pairwise cosine ~1.000 after 500 collisions — unanchored positive collisions
homogenize every house into one identity. Amplitude positive, identity lost.
C17 set B fragment fidelity 0.083 — a contiguous coordinate block is not
holographic. Bars from V1 are not moved.

Repair mechanisms, specified before running V2:
1. Anchored collision: each house has a home identity; exchange fragment is
   balanced by a restoring pull toward home (beta=0.30), so collisions add
   amplitude without erasing who each house is.
2. Holographic fragment: fragment is spread across all coordinates
   (0.25 * identity + small noise), not a contiguous block.

Claims (both seed sets):
R01 Anchored: after 500 collisions, mean identity alignment > 0.85.
R02 Anchored: after 500 collisions, max pairwise cosine < 0.95.
R03 Anchored: min amplitude delta >= 0 across 500 collisions (still all-positive).
R04 Holographic fragment fidelity > 0.90; gated leak exactly 0.0.
