# Related work

[Repository guide](../README.md) · [Bibliography](references.bib)

## Extractable work and measurement access

Allahverdyan, Balian, and Nieuwenhuizen derive ergotropy for a finite system from the rearrangement of state eigenvalues against energies. That formula supplies the work definition here. We use it to connect a work-density promise to the count of low-lying states, including degeneracies. [Maximal work extraction from quantum systems](https://arxiv.org/abs/cond-mat/0401574)

Pagliaro and colleagues derive confidence-certified ergotropy lower bounds from estimates of selected observable expectations. Their finite-statistics procedure optimizes a witness over a constrained state set. This project's discrimination problem fixes the energy statistics exactly, permits arbitrary joint measurements, and gives a matching lower and upper bound on the number of supplied batteries. The promise covers passivity and work separated from it by a specified extensive gap. [Certifying ergotropy under partial information](https://doi.org/10.1103/pl26-g6vy)

Chakraborty and colleagues examine black-box extraction and estimate observational ergotropy from a coarse-grained description. With calibrated shell populations, the data from that partition alone leave unresolved spectral information. We study ordinary unitary ergotropy and the copies required to distinguish work hidden in those unresolved degrees of freedom. [Sample Complexity of Black Box Work Extraction](https://arxiv.org/html/2412.02673v3)

Hovhannisyan, Simon, and Anders analyze concentration of ergotropy for many-body ensembles. Their typical-state analysis and the present minimax test involve different source promises. [Concentration of ergotropy in quantum many-body systems](https://arxiv.org/html/2412.19801v2)

## Coherence and work

Francica, Binder, Guarnieri, Mitchison, Goold and Plastina decompose ergotropy into coherent and incoherent contributions, including the role of energy-basis dephasing. Their result explains why dephasing is a material change to the work resource. The [coherence-width theorem](../science/coherence-groups.md) instead compares minimax copy complexity for a fixed battery work promise and identical calibrated energy histograms as the allowed coherent groups widen. The theorem does not identify total ergotropy with its coherent part or require the high-work alternative to store all its work in coherence. [Quantum Coherence and Ergotropy](https://arxiv.org/abs/2006.05424)

## Spectrum testing

O'Donnell and Wright give weak Schur sampling and character-based methods for quantum spectrum testing, including mixedness and rank testing. We use the same representation and permutation identities within each energy shell. The new constraints couple the allowed spectra across shells via a passive-energy bound. The weighted rank allocation fits that global work constraint while matching the energy distribution, and the equal-shell swap statistic uses the resulting conditional structure. A unitarily invariant promise relative to the uniform spectrum does not include all of these conditions. For coherent groups, the finer calibrated histogram further restricts the spectrum-testing construction. The new lower bound restores each exact shell weight while preserving rank and controlling the distance on many copies. [Quantum Spectrum Testing](https://arxiv.org/abs/1501.05028)

The Schur transform gives a gate-model route to the collective representation measurement. The cost proved here counts copies; an implementation with individual energy measurements and conditional Schur operations is specified, with no comparison of gate counts or practical runtime. [Efficient Quantum Circuits for Schur and Clebsch-Gordan Transforms](https://doi.org/10.1103/PhysRevLett.97.170502)
