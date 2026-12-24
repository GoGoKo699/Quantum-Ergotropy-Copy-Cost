# From Watrous to testing extractable work

A source supplies repeated preparations of an unknown spin battery. Begin with an energy histogram matching that of a Gibbs state at a known temperature. The band theorem also allows a measured tolerance. The question is whether the state is passive or stores an extensive amount of work accessible to a global unitary. The copy cost concerns deciding which promise holds. It measures the samples consumed by the test.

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

Watrous supplies these tools. The [collective test](../science/collective-test.md) develops a swap statistic restricted to equal-energy pairs. The [lower bound](../science/lower-bound.md) develops the rank allocation across energy sectors, using Schur–Weyl and character identities from the spectrum-testing literature. The [known-basis comparison](../science/known-basis.md) and [positive-temperature treatment](../science/temperature.md) explain how the statistical mechanism depends on the measurement interface and on the calibrated distribution. The [known-group proof](../science/coherence-groups.md) uses purification overlap to restore exact calibration. The [band proof](../science/banded-coherence.md) combines partial trace, Haar averaging and binary discrimination to preserve exact calibration from the outset.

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

## A pair that crosses a boundary

Label energies by excitation number. If coherence is confined to neighboring shells, a window spanning energies 0 through 3 splits the pair 3 and 4. On a second batch shift the windows by two. The interval from 2 through 5 then contains both. For a superposition with equal amplitudes on one vector in shell 3 and one in shell 4, its purity after the first interval measurement, ignoring the record, is $`1/2`$. After the second choice of interval it remains $`1`$. This two-level illustration isolates what the projections do. A calibrated battery also has weight in other shells.

In Watrous's measurement notation the two choices each have projectors summing to the identity, including an outcome for the omitted tail. The test uses one choice per battery. Adding the retained block purities from the two choices counts every allowed ordered shell pair at least once. For arbitrary distance up to $`b-1`$, use windows of length $`2b`$ and shift by $`b`$.

## One reference for several shells

For a pure bipartite state, tracing out a reference of dimension $`r`$ leaves a reduced state of rank at most $`r`$. Imagine two orthogonal shell spaces. Choose an independent unit vector on each shell tensored with the same reference, then superpose them with amplitudes $`\sqrt{2/3}`$ and $`\sqrt{1/3}`$. The two shell probabilities are fixed before any averaging. The reference limits rank across both shells together.

On two copies, independent phases on the shell vectors cancel between a ket with labels 0, 1 and a bra with labels 1, 0. Those strings have the same counts. Reading each individual shell would destroy the corresponding matrix element. The [exact average](../science/banded-coherence.md#average-without-erasing-shell-order) keeps it, using the Haar moment of each shell vector and the permutation trace over the common reference. This is why the discrimination bound applies even to a receiver who never measures an energy label.

## Follow the resource through the proof

- **Work to spectrum.** An extensive work threshold bounds the passive energy. Clipping the ordered energy list near that bound and applying Cauchy–Schwarz forces a purity gap whose scale is set by the low-energy state count.
- **Spectrum to data.** Measure each battery's sector, then measure the sum of swaps among the copies having the same sector label. This joint observable has the same purity signal, with a noise term set by the probability that two energy labels coincide.
- **Data to optimality.** Random low-rank states inside the sectors preserve the calibrated energy law. Their unknown subspaces are sampled once and shared by the copies. After averaging the random bases, weights of the Schur labels determine distinguishability. The proof chooses ranks and combines sector bounds at the observed copy counts.
- **Keep coherent groups intact.** If stationarity is relaxed but blocks of consecutive shells are known, measuring the finer energy labels would discard some coherence. The groupwise swap statistic retains it. To build hard coherent alternatives, apply shell filters to their Haar projectors and control the actual many-copy statistical disturbance using purification overlap and second moments. This gives the exact width-dependent law at infinite temperature.
- **Let coherence cross the boundaries.** The two-window test survives because passive energy controls the purity of the retained compression. The common reference gives a hard family for the nonuniform thermal spectrum. Schur diagrams describe a positive operator dominating the exact average. Their likelihood ratios bound the full trace distance.
- **Change the readout interface.** If a common diagonal basis within the sectors is supplied, a resolving measurement gives classical microstate labels. Classical collision counting and a random-support lower bound establish the different copy law for this model.

The thermometer output, the spectral information in a collective test, and the work obtained by an extraction unitary are three distinct physical quantities. The [science model](../science/model.md) specifies what the decision guarantees. The [30 milestones](milestones.md) connect that decision to the measurement and converse.
