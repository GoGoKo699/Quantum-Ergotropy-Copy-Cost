# Positive temperature and the passive null

[Model](model.md) · [Collective test](collective-test.md) · [Converse](lower-bound.md)

At positive inverse temperature the calibrated energy count is binomial with excitation probability $`t\lt1/2`$. In the Gibbs state, very low energy strings have high weight relative to the typical strings. For example the raw Gibbs purity is $`(t^2+(1-t)^2)^n`$, whose decay exponent can be smaller than $`h_2(t-w)`$ when $`w`$ is small. The receiver uses a typical input-energy band to obtain a clean purity scale. Passive energy still refers to the optimally reassigned spectrum over all energies.

## A retained band with small lost probability

Use the shells $`J=\{j: |j-nt|\le n^{2/3}\}`$. Since the energy law is known and the same for every state, Hoeffding's inequality gives

```math
\delta=\sum_{j\notin J}p_j\le 2e^{-2n^{1/3}}
```

for both hypotheses. Projecting to this band gives the subnormalized $`\sigma=\Pi_J\rho\Pi_J`$. Stationarity makes this deletion of whole diagonal blocks, so the passive energy of $`\sigma`$ is at most that of $`\rho`$. This bound re-sorts the retained spectrum, with zeros included, over the original Hamiltonian. The [purity gap argument](collective-test.md#a-purity-gap-forced-by-work) loses only $`L\delta=o(1)`$ from its numerator. No sample is dropped from the copy budget even when the retained-band mask excludes its pair contributions.

## Purity of every passive null

A passive state's eigenvalues are ordered across energy shells. For $`j\ge1`$, its largest eigenvalue at energy $`j`$ is bounded by the smallest eigenvalue at energy $`j-1`$. The smallest is bounded by that shell's calibrated mean,

```math
\frac{p_{j-1}}{D_{j-1}}=t^{j-1}(1-t)^{n-j+1}.
```

For all large $`n`$, the retained shells have $`j\ge1`$. In the band the displayed quantity is at most $`2^{-n h_2(t)+O_t(n^{2/3})}`$, by taking its logarithm at $`j=nt+O(n^{2/3})`$. Since $`\mathrm{tr}\sigma\le1`$, this bounds $`\mathrm{tr}(\sigma^2)`$. The strict entropy ordering $`h_2(t-w)\lt h_2(t)`$ gives $`\mathrm{tr}(\sigma^2)=o(1/V_n(t-w))`$ uniformly over the calibrated passive null. The receiver at $`t=1/2`$ can instead use all shells and the exact null purity $`2^{-n}`$.

This completes the [collective](collective-test.md) and [known-basis](known-basis.md) upper bounds at fixed temperature. Their lower bounds use the Gibbs null, which is itself passive, and keep every shell probability exactly calibrated. The positive-temperature proof requires a fixed gap in work densities and permits a temperature-dependent constant. The scaling of a vanishing work density or a drifting temperature is outside this fixed-parameter result. The [known-group proof](coherence-groups.md) at infinite temperature uses proportionality of group mass to dimension. The [band theorem](banded-coherence.md) instead builds random purifications with the right shell weights from the outset. Its positive-temperature receiver uses interlacing under compression, so the retained window still gives a purity gap when coherence crosses its boundary.
