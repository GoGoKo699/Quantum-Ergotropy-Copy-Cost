# Quantum Ergotropy Copy Cost

**How many copies reveal extractable work hidden behind a thermal energy histogram?** Allowing coherence across a thermal width of energy shells already makes the worst case as hard as allowing unrestricted coherence. A receiver using two different sets of energy windows attains the optimal copy cost even when no partition preserves every coherent pair.

Take $`n`$ equal-gap spins with a binomial Gibbs excitation distribution of known parameter $`t`$. Given independent copies of the same unknown state, distinguish passivity from ergotropy at least $`wn`$ with worst-case error at most $`1/3`$. Fix $`0\lt w\lt t\le1/2`$. Write $`V`$ for the number of basis states with at most $`\lfloor n(t-w)\rfloor`$ excitations.

If coherent pairs of shells are separated by fewer than $`b`$ energy steps, the [optimal collective copy cost](science/banded-coherence.md) is

```math
\Theta_{t,w}\bigl(V\min\{1,\sqrt b\,n^{-1/4}\}\bigr).
```

| What the tester knows or measures | Optimal order in battery copies |
|---|---:|
| Only the exactly calibrated energy outcomes | Indistinguishable |
| Stationary battery, supplied diagonal basis within each shell | $`\sqrt V`$ |
| Stationary battery, unknown basis | $`Vn^{-1/4}`$ |
| Coherence width $`b\le\sqrt n`$, unknown basis | $`V\sqrt b\,n^{-1/4}`$ |
| Width $`b\ge\sqrt n`$, including unrestricted coherence | $`V`$ |

**How the test works.** High work forces a large purity after retaining the typical energy region. Split the copies into two batches. Measure coarse energy windows on each, shifting the boundaries by half a window for the second batch. Every allowed pair in the retained region survives in at least one batch. Within each window measure a sum of swaps by Schur sampling and report high work if either batch crosses the threshold.

**Why the cost is necessary.** A family of low-rank batteries uses a common hidden reference for the energy shells within each group. Each draw has exactly the required energy histogram. A calculation on all copies bounds how well any collective measurement can distinguish this family from the Gibbs state, even at positive inverse temperature.

The [robustness result](science/banded-coherence.md#calibration-and-weak-long-range-coherence) allows histogram error up to $`K/n`$ in total variation for fixed $`K`$ and a fixed positive fraction of the retained purity inside the band. Exact stationarity saves a factor of order $`n^{1/4}`$ relative to unrestricted coherence.

## Read the science

| Question | Scientific account |
|---|---|
| What can a thermal histogram conceal? | [Model and precise results](science/model.md) |
| How do equal-energy pairs reveal work? | [Collective test and resource accounting](science/collective-test.md) |
| Why can no joint measurement use fewer copies in order? | [Calibrated Haar lower bound](science/lower-bound.md) |
| How does known eigenbasis access change the problem? | [The classical collision test](science/known-basis.md) |
| How do finite temperature and the passive null affect the proof? | [Positive temperature](science/temperature.md) |
| What if coherent groups are given at infinite temperature? | [One-partition test and histogram restoration](science/coherence-groups.md) |
| What if coherence crosses group boundaries? | [Band law, robust receiver and matching converse](science/banded-coherence.md) |
| Which ingredients come from prior work? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

## Learn the project

The [educational bridge](learning/anchor-bridge.md) connects John Watrous’s measurement and state discrimination tools to passivity, permutation statistics, and the calibrated test. The [30 milestones](learning/milestones.md) follow the argument from the physical model through its sharp resource comparison. The [reading guide](llms.txt) gives shorter technical routes.

## Reproduce the finite checks

Run these standard-library checks from the repository root with Python 3.10 or newer.

```bash
python3 verification/verify_ergotropy.py
python3 verification/verify_coherence_groups.py
python3 verification/verify_banded_coherence.py
```

See the [verification notes](verification/README.md) for the scope of the exact calculations.

## Scope

The promise uses single-battery ergotropy under arbitrary cyclic unitary control and fixed $`t,w`$ as $`n`$ grows. States with strictly intermediate work are outside the test promise. Supplied battery copies are charged, and coherent measurement size and gate cost are separate resources. The bandwidth and calibration parameters are supplied. The result concerns detection and leaves the control cost of extracting the work open.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
