# How far can energy coherence hide work?

[Model](model.md) · [Collective statistic](collective-test.md) · [Known groups](coherence-groups.md) · [Finite checks](../verification/README.md)

A battery can have coherence between neighboring energies throughout its spectrum. When every neighboring pair is coherent, any nontrivial partition into intervals cuts some of those pairs. Two choices of where to put the boundaries suffice to detect work at the optimal copy cost. The matching lower bound has to hide work even from a receiver who keeps **all** the inter-shell coherence.

## The band law

Use the [equal-gap Hamiltonian and single-battery ergotropy](model.md). The tester receives independent copies of one fixed unknown state $`\rho`$ and knows $`n`$, $`0\lt w\lt t\le 1/2`$ and an integer $`1\le b\le n+1`$. The exact calibration is $`p_j=\binom nj t^j(1-t)^{n-j}`$ for energy $`j`$. The band promise is

```math
\Pi_j\rho\Pi_k=0\quad\text{if }|j-k|\ge b.
```

The tester needs no partition or eigenbasis. Distinguish every passive input from every input with ergotropy at least $`wn`$, with error at most $`1/3`$ on each promised state. Write $`q=t-w`$ and $`V=V_n(q)`$ for the number of energy eigenvectors of energy at most $`qn`$, counting multiplicity.

**Theorem.** For fixed $`t,w`$, uniformly in $`b`$, the minimum number of supplied copies with arbitrary collective measurements is

```math
\Theta_{t,w}\bigl(V\min\{1,\sqrt b\,n^{-1/4}\}\bigr).
```

Stationarity is $`b=1`$. Unrestricted coherence is $`b=n+1`$. The crossover at the thermal width $`\sqrt n`$ persists at positive inverse temperature, where per-vector Gibbs weights can vary exponentially in the distance between shells. In particular the law also holds for known consecutive groups of width $`b`$ with a final shorter group. The upper bound applies directly, and the lower construction below can respect any such fixed boundaries.

### Calibration and weak long-range coherence

More generally, allow the actual shell distribution $`h`$ to satisfy $`\tfrac12\sum_j|h_j-p_j|\le K/n`$ for a known fixed $`K\ge0`$. Define the typical set $`J=\{j:|j-nt|\le n^{2/3}\}`$, the compression $`\sigma=\Pi_J\rho\Pi_J`$, and its purity $`P=\mathrm{Tr}(\sigma^2)`$. With the same copy order, constants now also depending on $`K,\alpha`$, one may replace the hard band by

```math
\sum_{|j-k|\lt b}\|\Pi_j\sigma\Pi_k\|_2^2\ge\alpha P
```

for a known fixed $`0\lt\alpha\le1`$. Here the norm is Hilbert–Schmidt. The fraction concerns the retained region because even rare tails can dominate unfiltered purity. The hard band takes $`\alpha=1`$. The exact, hard-band family remains a subclass for the converse.

For example, $`\|[H,\sigma]\|_2\le b\|\sigma\|_2`$ suffices for the same order. In the squared commutator norm, each squared block norm carries weight $`(j-k)^2`$, so at least three quarters of the purity lies at separations below $`2b`$. Use the theorem with width $`\min(2b,n+1)`$. The lower-bound states already meet this commutator condition. The proof does not address fixed nonvanishing calibration error or assume that the commutator bound relative to *unfiltered* purity transfers to the retained region.

## A test with two partitions

### The signal survives compression

The lost mass satisfies $`\delta=1-\mathrm{Tr}\,\sigma\le 2e^{-2n^{1/3}}+K/n`$ by Hoeffding's bound. The mean energy differs from $`nt`$ by at most $`K`$ since the energy range is $`n`$. High work therefore implies passive energy at most $`qn+K`$. The eigenvalue minimax principle gives $`\lambda_i(\sigma)\le\lambda_i(\rho)`$ in decreasing order, padding with zeros. It restricts the optimizing subspaces to the range of the compression. Thus the passive energy of the subnormalized compression, evaluated against the original full list of nonnegative energies, has the same upper bound. This step permits coherence across the edge of $`J`$.

Take $`L=\lfloor qn\rfloor+\lceil3K\rceil+3`$. As in the [clipping argument](collective-test.md#a-purity-gap-forced-by-work), the weighted spectral sum with weights $`(L-E_i)_+`$ is at least

```math
L(1-\delta)-qn-K\ge1
```

for all sufficiently large $`n`$. Indeed $`L\le n`$ eventually. The squared weights sum to $`R=\sum_{j\lt L}\binom nj(L-j)^2=O_{q,K}(V)`$ by the geometric binomial tail below a fixed fraction less than one half. The shift above $`\lfloor qn\rfloor`$ is bounded. Cauchy–Schwarz gives the computable threshold scale $`P\ge a=1/R`$.

Every passive state commutes with energy by stationarity of the mean under infinitesimal unitaries. For large $`n`$ the lowest retained shell has positive energy. Its largest eigenvalue in shell $`j\in J`$ is at most the mean in shell $`j-1`$, hence at most $`1/D_{j-1}`$ for $`D_j=\binom nj`$. Uniformly on this band, Stirling's estimate gives $`D_{j-1}=2^{n h_2(t)+o(n)}`$. Since $`h_2(t)\gt h_2(q)`$, the null has $`P=o(a)`$. This argument allows the whole passive class under imperfect calibration.

### From two offset windows to one decision

Split the supplied copies into two independent batches of $`m`$ each. For the batch with offset $`u=0`$ or $`u=b`$, read only which interval contains the energy, using intervals

```math
[u+2bk,u+2b(k+1))\cap J,\qquad k\in\mathbb Z.
```

Report energies outside $`J`$ as a single excluded outcome. Project onto the indicated subspace without resolving individual energies. Every two retained labels less than $`b`$ apart share an interval in at least one partition, since distinct boundaries of the combined grid are $`b`$ apart. For example, at $`b=2`$ the pair $`3,4`$ straddles a boundary of the first partition but belongs to the same interval in the second.

Let $`P_u`$ be the sum of squared Hilbert–Schmidt norms of the retained diagonal interval blocks. Each sums over ordered shell pairs within that interval. Thus $`P_u\le P`$ and $`P_0+P_b\ge\alpha P`$. On the alternative at least one batch has $`P_u\ge\alpha a/2`$.

Use the [groupwise Schur statistic](coherence-groups.md#achievability) in each batch. Sum the transposition eigenvalues from all retained intervals and divide by $`\binom m2`$, counting excluded copies in the denominator. After interval measurement, the data have exactly the law of the corresponding block-diagonal, pinched state. Thus the statistic estimates $`P_u`$ without bias, with variance

```math
O\bigl(s_2/m^2+P_u^{3/2}/m\bigr).
```

Here $`s_2`$ is the sum of squared retained interval probabilities. The maximal such probability is at most $`2b\max_j p_j+K/n`$, so $`s_2=O_{t,K}(\min\{1,b/\sqrt n\})`$.

Declare high work if either statistic exceeds $`\alpha a/4`$. For a high-signal batch the distance to threshold is at least $`P_u/2`$. On the null it is at least $`\alpha a/8`$ eventually. Chebyshev bounds both error probabilities by a constant depending on $`\alpha`$ times

```math
\frac{s_2}{m^2a^2}+\frac{1}{m\sqrt a}.
```

At a large enough constant multiple of the stated copy order, the first term is small and the second vanishes uniformly in $`b`$. Make each null error at most $`1/6`$ and the high-signal error at most $`1/3`$. The union bound finishes the test. The total cost is $`2m`$ whole batteries. Joint Schur measurements are supplied operations in this model. Gate costs and the cost of realizing a work-extraction unitary remain separate.

## Hiding work with a shared reference

### Choose the ranks

Use the exact Gibbs histogram. Intersect consecutive width-$`b`$ groups starting at zero with $`J`$, drop empty intersections and make each exterior shell a singleton group. This respects the original group boundaries. For each group write $`p_G=\sum_{j\in G}p_j`$, $`d_G=\sum_{j\in G}D_j`$ and $`a_j=p_j/p_G`$. Let $`A=\sum_G p_G^{2/3}`$. We need

```math
A=O_t\bigl(\max\{1,(\sqrt n/b)^{1/3}\}\bigr).
```

For $`b\le\sqrt n`$, the [binomial envelope](lower-bound.md#product-distance-and-the-copy-lower-bound) bounds the group weight by $`C_t(b/\sqrt n)e^{-c_t x^2/n}`$ at distance $`x`$ from the center $`nt`$. Summing its two-thirds power costs a Gaussian sum of order $`\sqrt n/b`$ times the prefactor raised to that power. For wider groups use the tail bound $`\min(1,2e^{-2x^2/n})`$, whose two-thirds powers sum to a constant on this grid. Cutting at the two edges can only reduce the original group weights. The added exterior singleton contribution is at most $`(n+1)^{1/3}\delta^{2/3}`$ by Hölder, negligible at exact calibration.

Use the [rank allocation](lower-bound.md#allocate-rank-across-energy-shells) with $`x_G=Vp_G^{2/3}/(2A)`$ and $`r_G=\min(d_G,\max(1,\lfloor x_G\rfloor))`$. The sum of the ranks is at most $`V/2+n+1\le V`$ eventually. The conditional Gibbs state is

```math
\tau_G=\bigoplus_{j\in G}a_j I_j/D_j .
```

If $`r_G=d_G`$, leave that group at $`\tau_G`$. For every remaining active group $`\|\tau_G\|_\infty\le1/r_G`$. In an exterior singleton this follows from its dimension. In the central window every $`D_j`$ exceeds $`V`$ for large $`n`$ by the same entropy separation as in the receiver.

### Build an exactly calibrated alternative

In an active group write $`r=r_G`$. Draw independent Haar unit vectors $`u_j`$ in the tensor product of shell $`j`$ and a **common** reference of dimension $`r`$. The weighted sum

```math
|\psi\rangle=\sum_{j\in G}\sqrt{a_j}\,|u_j\rangle
```

has unit norm by shell orthogonality. Trace out the reference to form $`\omega_G`$. Its rank is at most $`r`$ and its shell probabilities are exactly $`a_j`$. Sharing one reference allows off-diagonal shell blocks. The reference only describes the prior and is inaccessible to the tester.

Combine independent group draws as $`\bigoplus_G p_G\omega_G`$, with inactive groups left unchanged. Each draw respects the band, has mean energy $`nt`$ and rank at most $`V`$. All nonzero eigenvalues fit at energies at most $`qn`$, so the work is at least $`wn`$. Fix each draw across all copies.

### Average without erasing shell order

For one active group with $`s`$ copies suppress $`G`$. Let $`U_\pi`$ permute copies, $`c(\pi)`$ count cycles and $`N_j`$ count how many registers occupy shell $`j`$. On a space with fixed shell counts define the scalar correction $`C`$ and permutation sum $`W_r`$ by

```math
C=\prod_j\frac{(rD_j)^{N_j}}{(rD_j)^{\overline{N_j}}},
```

```math
W_r=\sum_{\pi\in S_s}r^{c(\pi)-s}U_\pi .
```

The overline denotes a rising factorial, with the empty product one. The correction acts diagonally on the direct sum of these count spaces. The exact average is

```math
\Omega=\mathbb E\,\omega^{\otimes s}
=C\tau^{\otimes s}W_r.
```

To verify this, compare a ket and a bra string of shell labels. Independent uniform phases require their counts to agree. The [Haar unit-vector moment](https://arxiv.org/pdf/1308.6595#page=5) in each shell sums all bijections of its ket slots to its bra slots, weighted by $`a_j^{N_j}/(rD_j)^{\overline{N_j}}`$. Together they give exactly the permutations carrying one string to the other. Tracing the reference contributes one free index per cycle, giving $`r^{c(\pi)}`$. Factoring out the Gibbs product gives the displayed formula. Reordered strings with equal counts can still have nonzero matrix elements.

The three factors commute. The operator $`W_r`$ is positive because it is the reference trace of the joint symmetric projector times $`s!/r^s`$. Also $`0\le C\le I`$. Hence $`\Omega\le\tau^{\otimes s}W_r`$. We use the right side as an upper bound on operators. It need not have trace one.

### Bound every collective measurement

The Gibbs null and the averaged alternative are block diagonal in the ordered **group** labels and have the same law on those labels. Condition on them, drop identical inactive factors and write $`s_G`$ for the counts. Let $`T`$ be the product of the active Gibbs factors $`\tau_G^{\otimes s_G}`$, $`B`$ the product of the upper bounds above, and $`F`$ the product of the exact averages. Independence across groups implies this factorization. Since $`F\le B`$ and $`F,T`$ have unit trace, the variational formula for trace distance gives

```math
D(F,T)=\max_{0\le E\le I}\mathrm{Tr}\,E(F-T)
\le\|B-T\|_1 .
```

Use the product $`Q`$ of [Plancherel reference laws](lower-bound.md#reduction-to-schurweyl-laws). Let $`L_\tau`$ and $`L_r`$ denote the product likelihood ratios relative to $`Q`$ for Schur sampling of the Gibbs factors and of uniform rank-$`r_G`$ states respectively. In a single group, $`W_r`$ is central in the permutation algebra. Its scalar on diagram $`\lambda`$ is

```math
\frac{1}{f^\lambda}\sum_{\pi\in S_s}
r^{c(\pi)-s}\chi^\lambda(\pi),
```

the uniform-rank likelihood ratio. Here $`f^\lambda`$ and $`\chi^\lambda`$ are the dimension and character of that permutation representation. The trace of $`T`$ on each diagram tuple is its Gibbs Schur probability. Since the product of the $`W_r`$ acts by a scalar there, summing over the tuples yields

```math
\|B-T\|_1=\mathbb E_Q[L_\tau |L_r-1|].
```

For one group the [Schur power-sum formula](https://arxiv.org/pdf/1501.05028) replaces the uniform coefficient by $`p_\pi(\tau)=\prod_c \mathrm{Tr}(\tau^{|c|})`$ over cycles $`c`$. By character column orthogonality, the same computation as for a flat spectrum gives

```math
\mathbb E_Q L_\tau^2
=\sum_{\pi\in S_s}p_\pi(\tau)^2
\le\prod_{i=0}^{s-1}(1+i/r^2)
```

with single-group notation in this line. Indeed $`\mathrm{Tr}(\tau^\ell)\le r^{1-\ell}`$ by the largest-eigenvalue bound. The uniform-rank case attains equality. Multiplying over active groups bounds both product second moments by $`e^Z`$, where

```math
Z=\sum_{G\ \mathrm{active}}\frac{s_G(s_G-1)}{2r_G^2}.
```

Since $`\mathbb E_Q L_r=1`$, Cauchy–Schwarz yields $`D(F,T)\le\sqrt{e^Z(e^Z-1)}`$. For $`Z\le1`$ this is $`O(\sqrt Z)`$, and for larger $`Z`$ use distance at most one. Averaging over common group labels gives the unconditional trace distance. Now let $`m`$ count all copies in the converse. We use Jensen's inequality, the factorial moment $`\mathbb E[s_G(s_G-1)]=m(m-1)p_G^2`$ and $`r_G\ge x_G/2`$ on active groups. The distance is at most

```math
C_1m\Bigl(\sum_{G\ \mathrm{active}}
\frac{p_G^2}{r_G^2}\Bigr)^{1/2}
\le C_2m A^{3/2}/V .
```

At a sufficiently small multiple of the stated order this is strictly below $`1/3`$. The optimal equal-prior average error then exceeds $`1/3`$, ruling out uniform success. The two partitions solve a measurement problem. The shared reference solves a different problem, preserving every thermal probability while hiding the spectrum from unrestricted collective tests.

[Related work](../references/RELATED_WORK.md) · [Worked example](../learning/anchor-bridge.md) · [Exact moment checks](../verification/README.md)
