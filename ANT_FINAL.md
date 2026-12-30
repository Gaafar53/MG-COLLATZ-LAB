# Ant mediator model - final summary

Hypothesis (Mohamed):
- The mediator is the middle itself (critical line)
- It weakens when the next zero appears
- It has a propagation speed

Model: ants on a ring, smell field diffuses and evaporates,
ants move away from smell sensed at distance 2 and 3, with jitter.

Best parameters:
- diffusion 0.15
- sensing: gradient at 2 + 0.6 * gradient at 3
- jitter 0.5
- evaporation 0.90, deposit 0.2

Results vs real zeros:
- Gap distribution error 4.9 (zeros 1-200, tuned)
- Gap distribution error 9.9 (zeros 201-400, unseen)
- Consecutive gap correlation: zeros -0.462, ants -0.396 (never tuned)

Key findings:
- Slow mediator = clustering, fast mediator = order
- Near sensing fails, sensing near the midpoint works
- Jitter is required, without it ants freeze in bad states
- Stronger smell makes it worse, earlier sensing makes it better

Known related work: Dyson log gas / Coulomb gas, Montgomery pair
correlation 1973, Hilbert-Polya conjecture.
Difference: mediator here propagates at finite speed and is
sensed near the midpoint, not instant action at a distance.
