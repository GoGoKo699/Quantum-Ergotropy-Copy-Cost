# Quantum Ergotropy Copy Cost

**How many copies reveal extensive extractable work when the energy histogram is exactly thermal?** Consider a battery of $`n`$ equal-gap spins. Every supplied copy has an excitation count with the calibrated Gibbs distribution. Begin with stationary batteries, then allow coherence between energy shells. The state can still be far from passive because the energy measurement cannot resolve its spectrum within a degenerate sector.

Let $`t`$ be the Gibbs excitation probability, $`w`$ the promised work per spin, and $`q=t-w`$. For stationary batteries with fixed $`0\lt w\lt t\leq 1/2`$, write $`V_n(q)`$ for the number of computational basis states with at most $`\lfloor qn\rfloor`$ excitations. The task is to distinguish any passive calibrated state from a calibrated state with ergotropy at least $`wn`$, with bounded error.

| Data and measurement access | Optimal battery-copy count |
|---|---:|
| Energy histogram only | The outcome laws coincide |
| Arbitrary collective measurements | $`\Theta_{t,w}\!\left(V_n(q)n^{-1/4}\right)`$ |
| Known within-sector diagonal basis | $`\Theta_{t,w}\!\left(\sqrt{V_n(q)}\right)`$ |

The collective count is

```math
\Theta_{t,w}\!\left(\frac{2^{n h_2(q)}}{n^{3/4}}\right),
\qquad q=t-w,
```

where $`h_2`$ is binary entropy. The test measures energy sectors, then uses the sum of swaps between copies in the same sector to estimate a purity statistic. The converse puts random low-rank subspaces inside the energy sectors while retaining every calibrated energy probability. The known-basis comparison isolates the cost of unknown eigenvectors within those sectors.

## What if the battery is not stationary?

At infinite temperature, partition the ordered energy shells into known consecutive groups of $`b`$ shells, permitting arbitrary coherence within each group but no coherence across groups. Keep the exact original energy histogram and the same work promise. The optimal collective copy cost is

```math
\Theta_w\!\left(V_n(1/2-w)\min\{1,\sqrt b\,n^{-1/4}\}\right).
```

| Coherence promise | Optimal collective copy scale at infinite temperature |
|---|---:|
| Stationary: one shell per group | $`V_n(1/2-w)n^{-1/4}`$ |
| Width $`b`$ up to order $`\sqrt n`$ | $`V_n(1/2-w)\sqrt b\,n^{-1/4}`$ |
| Width of order $`\sqrt n`$ or larger, including unrestricted coherence | $`V_n(1/2-w)`$ |

Read the group without resolving its individual energy shells, then perform the within-group Schur statistic. The matching converse corrects the energy histograms of groupwise Haar-random low-rank batteries exactly. It retains their rank, and the correction is statistically negligible even on the required exponentially many copies. Exact stationarity therefore saves a factor of order $`n^{1/4}`$ compared with unrestricted coherence even though energy measurements alone cannot distinguish either pair of hypotheses.

## Read the science

| Question | Scientific account |
|---|---|
| What can a thermal histogram conceal? | [Model and precise results](science/model.md) |
| How do equal-energy pairs reveal work? | [Collective test and resource accounting](science/collective-test.md) |
| Why can no joint measurement use fewer copies in order? | [Calibrated Haar lower bound](science/lower-bound.md) |
| How does known eigenbasis access change the problem? | [The classical collision test](science/known-basis.md) |
| How do finite temperature and the passive null affect the proof? | [Positive temperature](science/temperature.md) |
| How wide may coherent energy groups be? | [Sharp coherence-width law](science/coherence-groups.md) |
| Which ingredients come from prior work? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

## Learn the project

The [educational bridge](learning/anchor-bridge.md) connects the anchor's measurement and state discrimination tools to passivity, permutation statistics, and the calibrated test. The [30 milestones](learning/milestones.md) follow the argument from the physical model through its sharp resource comparison. The [reading guide](llms.txt) gives shorter technical routes.

## Reproduce the finite checks

From the repository root, run:

```bash
python3 verification/verify_ergotropy.py
python3 verification/verify_coherence_groups.py
```

See the [verification notes](verification/README.md) for the scope of the exact calculations.

## Scope

The promise uses single-battery ergotropy under arbitrary cyclic unitary control and fixed $`t,w`$ as $`n`$ grows. States with strictly intermediate work are outside the test promise. Supplied battery copies are charged, and coherent measurement size and gate cost are separate resources. The stationary laws include fixed positive temperature and the known-basis model. The coherence-width law uses infinite temperature and exactly known nonoverlapping groups. All three use exact Gibbs shell probabilities and equal energy gaps; none prices the native implementation of a collective measurement.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
