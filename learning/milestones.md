# Understanding map for the work-testing problem

The first **13 milestones** build the physical promise, the statistical decision and the symmetry tools. The next **17 milestones** convert work into a measurement signal, derive a matching converse and reach the band law through the roles of basis information and energy coherence. This order follows the problem's dependencies from an individual spin to the full copy-complexity law.

The single anchor is John Watrous's *The Theory of Quantum Information* (2018). The [anchor bridge](anchor-bridge.md) identifies the relevant sections and supplies a worked two-spin example. The science pages carry the exact assumptions, results and proofs.

| Phase | Milestones | Connection |
|---|---|---|
| Background and preliminaries | [M01–M06](#m01-the-repeated-battery) | States, thermal energy records and extractable work |
| Background and preliminaries | [M07–M13](#m07-the-promise-test) | Copy costs, purity, symmetry and the operational problem |
| Narrative and innovation | [M14–M18](#m14-work-implies-low-passive-energy) | The lower-energy spectrum and a collective test |
| Narrative and innovation | [M19–M24](#m19-low-rank-states-with-thermal-energy-weights) | The calibrated hard family and the matching lower bound |
| Narrative and innovation | [M25–M30](#m25-resolved-microstate-collisions) | Known bases, offset windows, shared references and the band law |

## Phase I · Background and preliminaries

### M01 The repeated battery

**Central question.** What does the tester receive on each use of the source?

**Understanding target.** Read $`\rho^{\otimes m}`$ as $`m`$ independent preparations of the same unknown $`n`$-spin state. Identify the spin index and the copy index.

**Prerequisites.** None within this map.

**Conceptual connection.** A copy costs an entire battery preparation. Permutations acting on the copies will exchange whole battery registers.

**Canonical sources.** [Science model](../science/model.md) and [Watrous 2.1.1–2.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M02 Energy levels and shells

**Central question.** How does an equal spin gap produce a degenerate Hamiltonian?

**Understanding target.** For $`H=\sum_i |1\rangle\langle1|_i`$, connect energy $`j`$ to Hamming weight $`j`$ and count $`\binom{n}{j}`$ independent states in that sector.

**Prerequisites.** M01.

**Conceptual connection.** An energy outcome can identify a subspace while leaving its internal state unspecified.

**Canonical sources.** [Science model](../science/model.md) and [Watrous 1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M03 Stationarity and sector states

**Central question.** Which freedom remains when the battery is stationary?

**Understanding target.** Use $`[\rho,H]=0`$ to write the state as blocks on the distinct energy eigenspaces. Relate each block trace to its energy outcome probability and normalize its conditional state.

**Prerequisites.** M01–M02.

**Conceptual connection.** Stationarity permits coherences in a fixed basis within degenerate sectors. The project uses the resulting within-sector freedom.

**Canonical sources.** [Science model](../science/model.md) and [Watrous 2.1.2, 2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M04 The calibrated energy record

**Central question.** What does the exact Gibbs energy histogram determine?

**Understanding target.** Calculate $`p_j=\binom{n}{j}t^j(1-t)^{n-j}`$ at known excitation probability $`t`$. Derive the mean energy $`nt`$ and identify the fair-binomial case at $`t=1/2`$.

**Prerequisites.** M02–M03.

**Conceptual connection.** All calibrated states give the same sequence law for independent measurements of the energy label. The conditional state in each sector carries the unresolved spectral information.

**Canonical sources.** [Science model](../science/model.md) and [Positive temperature](../science/temperature.md).

### M05 Work as a mean energy decrease

**Central question.** Which physical operation defines the work resource?

**Understanding target.** Compute the energy difference before and after a global unitary on a single battery. Recognize ergotropy as the maximal difference and the copy test as inference about this property.

**Prerequisites.** M01–M04.

**Conceptual connection.** The Gibbs mean energy is the same for every candidate state. The lowest reachable mean energy controls how much work the unknown state can provide.

**Canonical sources.** [Science model](../science/model.md) and [Anchor bridge](anchor-bridge.md).

### M06 Passive spectral placement

**Central question.** How is the lowest reachable energy computed?

**Understanding target.** Rearrange the decreasing state eigenvalues against the increasing energy list, counting multiplicities. Relate this minimum to doubly stochastic mixing of diagonal populations under a unitary.

**Prerequisites.** M02 and M05.

**Conceptual connection.** The passive energy depends on the whole state spectrum. A two-spin state with Gibbs energy weights can therefore have lower passive energy than the Gibbs state.

**Canonical sources.** [Science model](../science/model.md), [Two-spin example](anchor-bridge.md#two-spins-with-an-identical-energy-record) and [Watrous 4.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M07 The promise test

**Central question.** Which alternatives must a valid decision rule distinguish?

**Understanding target.** Formulate the two promises of zero ergotropy and ergotropy at least $`wn`$, for a fixed $`0\lt w\lt t`$. State the worst-case bounded-error requirement and identify the states outside the promise.

**Prerequisites.** M04–M06.

**Conceptual connection.** A test can succeed uniformly on the two promises without estimating the work of every input state.

**Canonical sources.** [Science model](../science/model.md) and [Watrous 3.1.1–3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf).

### M08 Low-energy state count

**Central question.** Why will a binomial tail set a resource scale?

**Understanding target.** Let $`q=t-w`$ and count the basis states of energy at most $`qn`$. For fixed $`0\lt q\lt 1/2`$, use ratios of adjacent binomial coefficients and Stirling's estimate to connect this count to $`2^{n h_2(q)}/\sqrt n`$.

**Prerequisites.** M02 and M07.

**Conceptual connection.** The cutoff is set by the allowed passive energy. This state count belongs to the ordered spectrum of the Hamiltonian.

**Canonical sources.** [Science model](../science/model.md), [Collective test](../science/collective-test.md) and [Watrous 5.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf).

### M09 Purity from a copy permutation

**Central question.** How can an observable reveal a spectral moment without knowing the eigenbasis?

**Understanding target.** Derive $`\mathrm{Tr}(F\rho^{\otimes2})=\mathrm{Tr}(\rho^2)`$ for the swap $`F`$. Recognize a three-cycle expectation as $`\mathrm{Tr}(\rho^3)`$.

**Prerequisites.** M01 and M03.

**Conceptual connection.** The swap provides the signal. The three-cycle will account for correlations between two swaps sharing a copy.

**Canonical sources.** [Collective test](../science/collective-test.md) and [Watrous 7.1.1–7.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf).

### M10 A joint observable and its moments

**Central question.** What does it mean to measure a sum of overlapping swap operators?

**Understanding target.** Describe the spectral measurement of one Hermitian sum and the variance from squaring that sum. Distinguish its spectrum from outcomes generated by independent two-copy experiments.

**Prerequisites.** M07 and M09.

**Conceptual connection.** The variance gains that matter for the copy cost use all pairs within a joint measurement, with overlapping pairs tracked in the second moment.

**Canonical sources.** [Collective test](../science/collective-test.md) and [Watrous 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M11 Random subspaces and a fixed unknown state

**Central question.** Why randomize the hidden eigenbasis once for the whole experiment?

**Understanding target.** Use a Haar-distributed unitary to rotate a fixed rank projector within a sector. Relate the average of a tensor power to the experimental state obtained when the same projector is reused for every sample.

**Prerequisites.** M01 and M03.

**Conceptual connection.** Single-copy averaging can erase the signal. Higher moments preserve the correlations that make eventual discrimination possible.

**Canonical sources.** [Collective lower bound](../science/lower-bound.md) and [Watrous 7.2.1–7.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf).

### M12 Symmetry labels and distinguishability

**Central question.** What information survives simultaneous unitary and permutation symmetry?

**Understanding target.** Understand how Schur–Weyl sectors organize a tensor power. Explain why an ensemble-averaged state that is scalar on every joint symmetry sector is determined by the weights of those sectors, and why their total variation controls the achievable binary decision.

**Prerequisites.** M07 and M09–M11.

**Conceptual connection.** For stationary batteries this reduces the converse for arbitrary collective POVMs to a comparison of classical Schur-label distributions.

**Canonical sources.** [Collective lower bound](../science/lower-bound.md) and [Watrous 3.1.1, 7.1.2](https://cs.uwaterloo.ca/~watrous/TQI/).

### M13 Connect the input, promise and data

**Central question.** Where can the distinguishing information reside?

**Understanding target.** Combine stationarity, identical energy weights, passive placement and full collective access into one statement of the test. Identify the information within shells that the histogram leaves unresolved and the additional coherences possible when stationarity is relaxed.

**Prerequisites.** M01–M12.

**Conceptual connection.** The upper bound must turn sector spectra into a measurable aggregate. The lower bound must make those same spectra hard to resolve while guaranteeing large work.

**Canonical sources.** [Science model](../science/model.md) and [Anchor bridge](anchor-bridge.md).

## Phase II · Narrative and innovation

### M14 Work implies low passive energy

**Central question.** What numerical constraint on the ordered spectrum follows from the work threshold?

**Understanding target.** Convert ergotropy at least $`wn`$ and initial energy $`nt`$ to passive energy at most $`qn`$. Choose a clipping level slightly above this energy and relate the expected positive part of the clipped list to the energy deficit.

**Prerequisites.** M04–M08.

**Conceptual connection.** The work promise forces spectral weight toward the low-energy portion of the list after passive placement.

**Canonical sources.** [Collective test](../science/collective-test.md) and [Positive temperature](../science/temperature.md).

### M15 From clipped energy to a purity gap

**Central question.** Why does the constraint yield a purity signal of the inverse low-energy count?

**Understanding target.** Apply Cauchy–Schwarz to the clipped energy deficit. Use the ratios of consecutive binomial multiplicities to bound the squared clipping weights by a constant times the low-energy count.

**Prerequisites.** M08 and M14.

**Conceptual connection.** Work, which depends on an ordered eigenvalue list, forces a signal that is directly accessible through a swap observable.

**Canonical sources.** [Collective test](../science/collective-test.md).

### M16 Keep the swap within an energy shell

**Central question.** Which pairs contribute to the purity signal?

**Understanding target.** Explain why a swap restricted to equal energy labels retains the expected purity for a stationary state. Compute its squared value as the projector onto energy-label agreement.

**Prerequisites.** M03–M04 and M09–M10.

**Conceptual connection.** Removing pairs with distinct labels eliminates noise while preserving the signal.

**Canonical sources.** [Collective test](../science/collective-test.md).

### M17 Three terms in the variance

**Central question.** How do repeated, overlapping and disjoint pairs affect the sample mean?

**Understanding target.** Associate repeated pairs with the energy-label collision probability, overlapping pairs with the third spectral moment, and disjoint pairs with the product of means. Bound the third moment by the purity to the power $`3/2`$.

**Prerequisites.** M09–M10 and M16.

**Conceptual connection.** The variance calculation accounts for reusing copies across pairs, the feature responsible for the stronger collective copy law.

**Canonical sources.** [Collective test](../science/collective-test.md).

### M18 A decision rule with an attained cost

**Central question.** How does the tester reach the collective upper bound?

**Understanding target.** Compare the purity threshold and the masked-swap variance. Follow the measurement from individual energy labels to a per-sector transposition sum and a binary decision.

**Prerequisites.** M15–M17.

**Conceptual connection.** The root of the energy-label collision probability reduces the required copy count by a factor of order $`n^{1/4}`$. This is an attained copy law in the collective measurement model.

**Canonical sources.** [Collective test](../science/collective-test.md) and [Positive temperature](../science/temperature.md).

### M19 Low-rank states with thermal energy weights

**Central question.** How can the alternative family preserve calibration and guarantee extensive work?

**Understanding target.** Place a normalized low-rank state inside each sector and multiply it by the prescribed sector probability. Use a total-rank budget within the low-energy state count to bound the passive energy of every draw.

**Prerequisites.** M03–M06, M08 and M11.

**Conceptual connection.** Randomizing sector eigenbases conceals the locations of the nonzero eigenvalues independently of the work guarantee.

**Canonical sources.** [Collective lower bound](../science/lower-bound.md).

### M20 Condition on energy counts

**Central question.** Which random variables control the data available for each hidden subspace?

**Understanding target.** Condition on the common energy-label sequence and group the copies by sector. Explain why a full-rank sector identical to the Gibbs case offers no distinction, and why the active sectors become independent after averaging their independently chosen bases.

**Prerequisites.** M04, M11–M12 and M19.

**Conceptual connection.** The converse can use the number of copies in each sector, even when the tester acts jointly across all sectors.

**Canonical sources.** [Collective lower bound](../science/lower-bound.md).

### M21 A common comparison for Schur laws

**Central question.** How do rank and copy number determine the distinguishability of two sector spectra?

**Understanding target.** Read the likelihood ratio of a flat rank spectrum's Schur law relative to Plancherel measure. Connect its second moment to a product indexed by copy number and use this common reference to compare two ranks.

**Prerequisites.** M11–M12 and M20.

**Conceptual connection.** The Plancherel comparison bounds sector distinguishability through the square of the ratio of the copy count to the rank.

**Canonical sources.** [Collective lower bound](../science/lower-bound.md) and [Watrous 7.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf).

### M22 Allocate the hidden ranks

**Central question.** Why assign ranks using the sector probabilities to the power $`2/3`$?

**Understanding target.** Relate the sum of squared sector distinguishability scales to the ranks constrained by the low-energy count. Explain the role of the $`2/3`$ allocation, the rank caps and the rounding reserve.

**Prerequisites.** M08 and M19–M21.

**Conceptual connection.** Heavily sampled sectors receive more hidden degrees of freedom. The allocation keeps the total rank small enough to force high work.

**Canonical sources.** [Collective lower bound](../science/lower-bound.md).

### M23 Average the sector distinguishability

**Central question.** How do random sector counts enter the final distance bound?

**Understanding target.** Use the factorial moment $`\mathbb E[m_j(m_j-1)]=m(m-1)p_j^2`$. Combine sector bounds through a product reference and average the resulting total variation bound over the common energy sequence.

**Prerequisites.** M20–M22.

**Conceptual connection.** This step retains rare-sector effects under the actual multinomial sampling law and gives a converse against an arbitrary collective decision rule.

**Canonical sources.** [Collective lower bound](../science/lower-bound.md).

### M24 Match the collective costs and group-width crossover

**Central question.** What determines the exponential and polynomial factors of the optimal copy count?

**Understanding target.** Combine the masked-swap upper bound with the calibrated random-subspace converse. Identify the exponential factor from the low-energy count and the polynomial improvement from the spread of the occupied energy sectors. In the infinite-temperature coherence-group model, replace the fine labels by known contiguous groups and understand how the group collision probability changes the variance.

**Prerequisites.** M08, M18 and M23.

**Conceptual connection.** A constructive test and a worst-case impossibility establish the same scale under the fixed work and temperature promise. In the group model, widening the coherent blocks removes the stationary polynomial advantage once groups span the typical energy spread.

**Canonical sources.** [Science model](../science/model.md), [Collective test](../science/collective-test.md), [Collective lower bound](../science/lower-bound.md) and [Coherence-width law](../science/coherence-groups.md).

### M25 Resolved microstate collisions

**Central question.** What additional data become available when a common within-sector diagonal basis is given?

**Understanding target.** Measure each copy in the supplied resolving basis and use collisions of complete basis labels to estimate purity. Compare the repeat-pair variance of the classical collision count with the purity signal.

**Prerequisites.** M03, M09, M15 and M18.

**Conceptual connection.** Resolving a microstate closes the gap between seeing two copies in one shell and seeing the same within-shell label.

**Canonical sources.** [Known-basis comparison](../science/known-basis.md).

### M26 The known-basis birthday bound

**Central question.** Why are the resolved labels still hard to distinguish with too few copies?

**Understanding target.** Choose random supports of suitable sizes in the known basis. Argue that within each sector the ordered strings with distinct labels have the same conditional distribution in the two hypotheses. Bound the chance of repeated labels.

**Prerequisites.** M19–M20 and M25.

**Conceptual connection.** The first collision gives a statistical route to the hidden support size. This mechanism gives the matching square-root cost for the known-basis model.

**Canonical sources.** [Known-basis comparison](../science/known-basis.md).

### M27 Temperature and calibration error

**Central question.** How can a test work when typical energy eigenvectors have very different Gibbs weights?

**Understanding target.** Retain the typical energy window and bound the lost probability. Use the ordering of passive eigenvalues across adjacent shells to control the entire null. Apply compression interlacing to the alternative, including coherent states. Explain why histogram error at most $`K/n`$ requires only a bounded shift in the clipping level.

**Prerequisites.** M04–M08, M14–M15 and M24.

**Conceptual connection.** The retained region has a small null purity even when rare tails dominate the unfiltered purity.

**Canonical sources.** [Positive temperature](../science/temperature.md) and [Compression](../science/banded-coherence.md#the-signal-survives-compression).

### M28 Crossing a window boundary

**Central question.** How can a test find coherence without a known partition?

**Understanding target.** Cover all pairs less than $`b`$ apart with two partitions of width $`2b`$ offset by $`b`$. Sum the squared norms of the retained blocks and bound the interval collision probability. Trace the test from two batches to one decision.

**Prerequisites.** M16–M18, M24 and M27.

**Conceptual connection.** One batch can lose the signal of a coherent pair that crosses its boundary. The other batch retains it. The same reasoning works when only a fixed fraction of the retained purity is in the band.

**Canonical sources.** [Boundary example](anchor-bridge.md#a-pair-that-crosses-a-boundary) and [Two partitions](../science/banded-coherence.md#a-test-with-two-partitions).

### M29 One rank budget across many shells

**Central question.** How can a low-rank prior hide work while fixing every shell probability?

**Understanding target.** Superpose Haar vectors with the calibrated amplitudes and a common reference. Trace that reference and derive the rising factorial associated with each shell count. Explain why reordered shell strings can remain coherent. Use the positive upper bound and the nonuniform Schur likelihood to control the trace distance on all copies.

**Prerequisites.** M09, M11–M12, M19–M23 and M27.

**Conceptual connection.** Sharing the reference limits the rank of a whole group. Averaging at fixed shell counts preserves information available to an arbitrary collective receiver.

**Canonical sources.** [Reference example](anchor-bridge.md#one-reference-for-several-shells), [Calibrated ensemble and converse](../science/banded-coherence.md#hiding-work-with-a-shared-reference) and [Watrous 7.1–7.2](https://cs.uwaterloo.ca/`watrous/TQI/TQI.7.pdf).

### M30 The complete work-testing result

**Central question.** What determines the number of battery copies needed to detect extensive work?

**Understanding target.** Combine the two-partition receiver and the shared-reference converse. Recover stationarity at width one and loss of the polynomial saving at the thermal width. Compare with the stationary known-basis law, specifying which hidden orientations the resolving basis removes. Distinguish exact calibration from the quantified tolerance and state which costs the test charges.

**Prerequisites.** M13 and M24–M29.

**Conceptual connection.** Low-energy state counting sets the exponential scale. The energy spread, coherence width and available basis information determine how much spectral evidence the tester can recover from the supplied copies.

**Canonical sources.** [Model](../science/model.md), [Band theorem](../science/banded-coherence.md), [Known groups](../science/coherence-groups.md), [Known basis](../science/known-basis.md) and [Finite checks](../verification/README.md).
