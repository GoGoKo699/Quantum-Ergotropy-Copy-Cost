# A collective test using equal-energy swaps

[Model](model.md) · [Positive temperature](temperature.md) · [Converse](lower-bound.md) · [Known basis](known-basis.md) · [Coherence-width law](coherence-groups.md)

The test uses the fact that sufficiently low passive energy requires concentration of eigenweight in a low-energy part of the spectrum. A sum of swaps amplifies that concentration. Restricting the sum to equal-energy pairs reduces its variance because most pairs fall in different shells.

## A purity gap forced by work

Let $`J`$ be the retained energy shells, $`\Pi_J=\sum_{j\in J}\Pi_j`$, and $`\sigma=\Pi_J\rho\Pi_J`$. This is a subnormalized operator and the test does not rescale it. Write $`L=\lfloor qn\rfloor+2`$ and $`\delta=1-\mathrm{tr}\sigma`$.

Under the high-work promise the passive energy of $`\rho`$ is at most $`qn`$. Deleting eigenvalues from a nonnegative ordered list and padding with zeros decreases each ordered entry. The retained operator therefore has passive energy at most $`qn`$, using the same sorted assignment. For its sorted spectrum $`\lambda_i^\sigma`$,

```math
\sum_i \lambda_i^\sigma (L-E_i)_+
\ge L(1-\delta)-qn \ge 1-L\delta .
```

For $`J=\{0,\ldots,n\}`$ one has $`\delta=0`$. The positive-temperature [retained band](temperature.md) instead has $`L\delta=o(1)`$. By Cauchy–Schwarz,

```math
\mathrm{tr}(\sigma^2)
\ge \frac{(1-L\delta)^2}{\sum_{j\lt L}D_j(L-j)^2}
\ge \frac{c_q}{V_n(q)}
```

for all sufficiently large $`n`$. In the last step, $`D_{\lfloor qn\rfloor+1}=O_q(V_n(q))`$ and the lower levels form a geometrically decreasing sequence from there with ratio bounded below one. The squared distance factor has a finite geometric sum. Below, $`a=c_q/V_n(q)`$ is this lower bound. The null has purity $`o(a)`$ on the chosen shells. At infinite temperature it suffices to take all shells, where null purity is $`2^{-n}`$.

## Exact moments of the observable

For unordered copy pair $`a,b`$, define the Hermitian operator

```math
B_{ab}=S_{ab}\sum_{j\in J}\Pi_j^{(a)}\Pi_j^{(b)},
\qquad
\widehat P=\frac{1}{M}\sum_{a\lt b}B_{ab},
\qquad M=\binom m2 ,
```

where $`S_{ab}`$ swaps the two complete battery copies. The two factors in $`B_{ab}`$ commute. Let $`P=\mathrm{tr}\sigma^2`$, $`T=\mathrm{tr}\sigma^3`$, and $`s_2=\sum_{j\in J}p_j^2`$. Each $`B_{ab}`$ has expectation $`P`$ and squared expectation in the sense $`\langle B_{ab}^2\rangle=s_2`$. Disjoint pairs give product expectation $`P^2`$. If the pairs have one index in common, the projectors require all three energies to agree in $`J`$. The product of swaps is a three-cycle and gives expectation $`T`$ by the permutation trace identity. There are $`6\binom m3`$ ordered overlapping pairs. Thus measuring the single summed observable gives

```math
\mathbb E\widehat P=P,\qquad
\mathrm{Var}(\widehat P)
=\frac{M(s_2-P^2)+6\binom m3(T-P^2)}{M^2}.
```

The upper bound on variance is $`O(s_2/m^2+P^{3/2}/m)`$ because $`T\leq P^{3/2}`$. Fixed $`t`$ gives $`s_2=O_t(n^{-1/2})`$ by the binomial maximum probability bound. With $`m=\lceil C_{t,w}V_n(q)n^{-1/4}\rceil`$, classify as high work if the statistic is at least $`a/2`$. Under the alternative, divide the variance by $`(P/2)^2`$. The resulting terms are $`O(s_2/(m^2a^2)+1/(m\sqrt a))`$. The first can be made arbitrarily small with $`C_{t,w}`$, and the second tends to zero. Under the null, the distance to the threshold is at least $`a/4`$ for large $`n`$ and the same variance bounds suffice by $`P=o(a)`$. Chebyshev's inequality gives the stated error bound on both hypotheses.

## A joint measurement that produces the statistic

All summands commute with the individual energy labels. First project each copy onto its energy shell. Conditional on the labels, copies of the same retained shell form a group. The sum of transpositions on that group is central in its permutation algebra. Weak Schur sampling reads the Young diagram of that group's joint Schur–Weyl sector. For a diagram $`\lambda`$, the transposition class sum has eigenvalue $`\sum_{(i,k)\in\lambda}(k-i)`$. Add these eigenvalues over groups in $`J`$ and divide by $`M`$. This implements the spectral statistic on the supplied state. The pairs are terms of a single joint observable rather than measurements that independently consume two fresh copies apiece.

The physical test performs $`m`$ energy projections, uses coherent access within each retained group for the collective Schur measurement, and outputs one decision. Copies outside the retained band still contribute to the charged count and the normalization $`M`$. The bound permits group size up to $`m`$ and uses measured labels to choose the groups. It specifies the collective observable and its copy cost. Gate count, maximal coherent batch size needed by an optimal implementation, and extraction control are separate resource questions.

The [coherence-width theorem](coherence-groups.md#achievability) at infinite temperature uses the same observable and moment identity with known group projections in place of the finer energy-shell projections, thereby retaining coherence within a group. It changes the pair-overlap noise term rather than the clipping-based purity signal.
