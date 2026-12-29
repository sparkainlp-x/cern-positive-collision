# Preregistration — CERN Positive Collision (classical toy, CERN is a metaphor only)

Frozen before audit code was run. Fresh seeds A=20261229, B=20261230.
Bars below are not moved after seeing results. FAILs are kept forever.

Model: houses are unit identity vectors in R^16 with a scalar amplitude.
A gated collision exchanges a small orthogonal fragment component between
two houses and raises both amplitudes. No claim about CERN, particle
physics, real collisions, energy, or nature. Synthetic data only.

Claims (each must hold on both seed sets):
C01 All-positive: in 500 random gated collisions, min amplitude delta >= 0 both sides, and mean delta > 0.
C02 Identity preserved: after 50 collisions per house (10 houses), mean identity alignment > 0.85.
C03 Diversity preserved: after those collisions, max pairwise cosine < 0.95.
C04 Gate closed = nothing: identity or consent missing => delta exactly 0.0 (vector and amplitude).
C05 Metric never gates: high score with consent missing still delta exactly 0.0.
C06 Consent expiry: expired lease => delta exactly 0.0; renewed lease => delta > 0.
C07 Zero-sum baseline has a loser: winner-take-all min amplitude delta < 0; positive collision min delta >= 0, equal collision count.
C08 Positive-sum total: total amplitude gain of positive collisions > total gain of winner-take-all, equal count.
C09 Inverter: sign-flipped fragment moves alignment the opposite way vs normal fragment; flipping twice restores direction.
C10 Delay predictor: half-period delayed signal correlation < -0.99; predictor-corrected > 0.99.
C11 Jitter: white jitter fidelity < 0.40; correlated tracked jitter fidelity > 0.90.
C12 Byzantine: 25% forged fragments, median alignment > 0.99; mean magnitude < 0.75 (damage measure).
C13 Dropout: losing 1 of 10 houses keeps reconstruction fidelity > 0.85; monolith outage fidelity = 0.
C14 Order is not meaning: perfect order R = 1.000 with reference offset pi gives alignment < -0.99.
C15 Calibration: RMSE 3-way < 2-way < 1-way.
C16 Utility interior: utility vs collision rate argmax is interior (not 0, not max rate).
C17 Fragment privacy: gated fragment leak = 0.0; ungated 25% fragment reconstruction fidelity > 0.40.
C18 Blind observer: |corr| blind < 0.30; aware observer corr > 0.99.
C19 Euclid routing: nearest-house routing accuracy = 1.000 on held-out noisy queries.
C20 Saturation bounded: amplitude after 1000 collisions stays < 10x initial (gain decays with amplitude).
