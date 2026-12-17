# From Watrous to testing extractable work

A source supplies repeated preparations of an unknown spin battery. Its energy histogram matches that of a Gibbs state at a known temperature. The question is whether the state is passive or stores an extensive amount of work accessible to a global unitary. The copy cost concerns deciding which promise holds. It measures the samples consumed by the test.

The single educational anchor is **John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018**. Section numbering follows the author's freely accessible 2018 prepublication manuscript. The [author's chapter index](https://cs.uwaterloo.ca/~watrous/TQI/) and [manuscript contents](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf) give the readings. Start with the [milestone map](milestones.md) for the project sequence or the [science model](../science/model.md) for the exact statement.

## Targeted reading

| Project use | Anchor section | What carries over |
|---|---|---|
| States, spectra and exact energy records | [1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) and [2.1.2, 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | An unknown preparation is a density operator. Spectral projections represent energy outcomes, and the Born rule gives the same outcome weights for every calibrated state. |
| Passive placement of eigenvalues | [4.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) | Doubly stochastic mixing and extreme permutations explain why the largest state eigenvalues can be assigned to the lowest energies. |
| Decision and lower bound | [3.1.1–3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Binary state discrimination and the operational meaning of trace distance connect an ensemble average on many copies to a lower bound on any test. |
| Approximate purification overlap | [3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | The overlap of two purifications bounds their reduced-state distinguishability, even after taking tensor products. This controls the correction that restores each energy-shell probability. |
| Counting energy states | [5.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) | Binary entropy describes the exponent of the binomial state count. This count concerns the Hamiltonian's spectrum. |
| Collective symmetry and hidden bases | [7.1.1–7.1.2, 7.2.1–7.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) | Copy permutations and Haar averaging give the right operators and ensemble symmetries. |

Watrous supplies these tools. The [collective test](../science/collective-test.md) develops a swap statistic restricted to equal-energy pairs. The [lower bound](../science/lower-bound.md) develops the rank allocation across energy sectors, using Schur–Weyl and character identities from the spectrum-testing literature. The [known-basis comparison](../science/known-basis.md) and [positive-temperature treatment](../science/temperature.md) explain how the statistical mechanism depends on the measurement interface and on the calibrated distribution. The [coherence-width extension](../science/coherence-groups.md) combines those permutation and Haar tools with purification overlap to recover exact calibration despite allowing within-group coherence.

## Translate the setting

The battery consists of $`n`$ spins with one common unit energy gap. Its register has dimension $`2^n`$. With $`m`$ independent preparations, the joint state is $`\rho^{\otimes m}`$. In the permutation examples in Watrous's chapter 7, each permuted register here is a whole battery.

Let $`P_j`$ project onto all configurations of energy $`j`$. Stationarity makes the state block diagonal in these sectors. The Born rule gives $`p_j=\mathrm{Tr}(P_j\rho)`$, while the normalized conditional state is $`\rho_j=P_j\rho P_j/p_j`$. Calibration gives the numbers $`p_j`$. A degenerate sector can support many distinct conditional states at the same $`p_j`$.

Ergotropy is the mean energy decrease obtainable by a global unitary. To find it, compare the original energy with the passive energy. A unitary preserves the eigenvalues of the whole battery. Its optimal reassignment puts them in decreasing order against increasing energies, including their multiplicities. The resulting energy depends on the whole spectral list, even when the original distribution of energy outcomes is fixed.

## Two spins with an identical energy record

In the basis ordered by energies $`(0,1,1,2)`$, take the two states with diagonals

```math
\tau=(1/4,1/4,1/4,1/4),\qquad \rho=(1/4,1/2,0,1/4).
```

Both yield energy probabilities $`(1/4,1/2,1/4)`$ and mean energy $`1`$. The pure conditional state of $`\rho`$ in the energy-one sector accounts for its eigenvalue $`1/2`$. Place this eigenvalue at energy zero and the two eigenvalues $`1/4`$ at energy one. The passive energy becomes $`1/2`$, so the work is $`1/2`$. For $`\tau`$, the eigenvalues are already flat and the work is zero.

An energy-only measurement gives the same data on both states. A swap of two independent batteries has expectation $`\mathrm{Tr}(\rho^2)`$. In the two-spin example this quantity is $`3/8`$ on $`\rho`$ and $`1/4`$ on $`\tau`$. Because the state is stationary, pairs in different sectors give zero contribution to the expectation. The collective test uses that fact to reduce variance.

## Follow the resource through the proof

- **Work to spectrum.** An extensive work threshold bounds the passive energy. Clipping the ordered energy list near that bound and applying Cauchy–Schwarz forces a purity gap whose scale is set by the low-energy state count.
- **Spectrum to data.** Measure each battery's sector, then measure the sum of swaps among the copies having the same sector label. This joint observable has the same purity signal, with a noise term set by the probability that two energy labels coincide.
- **Data to optimality.** Random low-rank states inside the sectors preserve the calibrated energy law. Their unknown subspaces are sampled once and shared by the copies. After averaging the random bases, weights of the Schur labels determine distinguishability. The proof chooses ranks and combines sector bounds at the observed copy counts.
- **Keep coherent groups intact.** If stationarity is relaxed but blocks of consecutive shells are known, measuring the finer energy labels would discard some coherence. The groupwise swap statistic retains it. To build hard coherent alternatives, apply shell filters to their Haar projectors; control the actual many-copy statistical disturbance using purification overlap and second moments. This gives the exact width-dependent law at infinite temperature.
- **Change the readout interface.** If a common diagonal basis within the sectors is supplied, a resolving measurement gives classical microstate labels. Classical collision counting and a random-support lower bound establish the different copy law for this model.

The thermometer output, the spectral information in a collective test, and the work obtained by an extraction unitary are three distinct physical quantities. The [science model](../science/model.md) specifies what the decision guarantees. The [30 milestones](milestones.md) connect that decision to the measurement and converse.
