# A converse from calibrated random subspaces

[Model](model.md) · [Collective test](collective-test.md) · [Known basis](known-basis.md) · [Coherence-width law](coherence-groups.md)

A lower bound must allow the receiver to learn from correlations across copies of the same unknown state. We construct a distribution over high-work states, draw once, then supply as many copies of that draw as the receiver requests. The average alternative is compared to the fixed Gibbs null.

## Allocate rank across energy shells

Let $`V=V_n(t-w)`$ and $`A=\sum_{j=0}^n p_j^{2/3}`$. Choose ranks

```math
r_j=\min\!\left(D_j,\max\!\left\{1,\left\lfloor
\frac{V p_j^{2/3}}{2A}\right\rfloor\right\}\right).
```

In each shell draw an independent Haar-random projector $`P_j`$ of rank $`r_j`$, and use $`\rho_j=P_j/r_j`$. Including the shell factor $`p_j`$ preserves the calibration exactly. For sufficiently large $`n`$,

```math
\mathrm{rank}\rho=\sum_j r_j\le V/2+n+1\le V.
```

Consequently every draw has passive energy at most $`\lfloor (t-w)n\rfloor`$ and obeys the high-work promise. On active shells, where $`r_j\lt D_j`$, the integer rounding ensures $`r_j\ge V p_j^{2/3}/(4A)`$. This follows from $`\max(1,\lfloor x\rfloor)\ge x/2`$ for all nonnegative $`x`$.

## Reduction to Schur–Weyl laws

The joint state on $`m`$ copies under both hypotheses is block diagonal in the ordered shell labels, whose common law is $`p^{\otimes m}`$. Reading the labels is sufficient for identifying the conditional blocks. Any joint quantum discrimination problem between the two averages has trace distance equal to the expected conditional trace distance. Let $`m_j`$ count label $`j`$. For a fixed sequence, group the copies by label. Inactive shells give the same normalized factor under both hypotheses and can be removed.

For one active shell, the null has spectrum uniform on $`D_j`$ dimensions. The alternative is the $`m_j`$-copy Haar average of a uniform rank-$`r_j`$ state in dimension $`D_j`$. Both commute with the collective action of the unitary group and with permutation of the copies. Schur–Weyl duality decomposes the tensor space into sectors labeled by Young diagrams, with a unitary irreducible space and a permutation irreducible space in each sector. Commuting with both actions makes each conditional state proportional to the identity on each sector. Therefore all trace-distance information is in the probabilities of those diagrams. This applies also to joint measurements across the different groups.

For $`s`$ copies of a uniform rank-$`r`$ state the diagram law is $`P_r(\lambda)=f^\lambda s_\lambda(1^r)/r^s`$, where $`f^\lambda`$ is a symmetric-group dimension and $`s_\lambda`$ a Schur polynomial. The Plancherel law on partitions of $`s`$ is $`Q(\lambda)=(f^\lambda)^2/s!`$. Using the character expansion of the Schur polynomial,

```math
\frac{P_r(\lambda)}{Q(\lambda)}
=\frac{1}{f^\lambda}\sum_{\pi\in S_s}
\chi^\lambda(\pi)r^{c(\pi)-s},
```

where $`c(\pi)`$ counts cycles. Summing the squared likelihood ratio against $`Q`$ and using column orthogonality of symmetric-group characters leaves one factor through each conjugacy class. Explicitly, for class size $`b`$, the orthogonality coefficient is $`s!/b`$, so that its term is $`b\,r^{2(c-s)}`$. The permutation cycle polynomial then gives

```math
1+\chi^2(P_r\Vert Q)
=\sum_{\pi\in S_s}r^{2(c(\pi)-s)}
=\prod_{i=0}^{s-1}(1+i/r^2).
```

The cycle polynomial follows by inserting the next symbol into an existing cycle in one of $`s`$ positions or opening a new cycle. The formula also holds for empty groups.

## Product distance and the copy lower bound

Conditional on the shell records the active groups have independent diagram laws, since the Haar draws were independent across shells. Compare each of the two products to the same product of Plancherel laws. Tensorization of $`1+\chi^2`$, the bound $`1+x\le e^x`$, and $`D_j\ge r_j`$ bound both divergences by $`e^Z-1`$, where

```math
Z=\sum_{j:\,r_j\lt D_j}\frac{m_j(m_j-1)}{2r_j^2}.
```

For $`Z\le 1`$ the conditional total variation is at most a constant times $`\sqrt Z`$ by the triangle inequality and the chi-square bound on total variation. For larger $`Z`$ the same upper bound follows from total variation at most one. Averaging with Jensen's inequality and using $`\mathbb E[m_j(m_j-1)]=m(m-1)p_j^2`$ gives

```math
\mathrm{TV}
\le C m\left(\sum_{j:\,r_j\lt D_j}\frac{p_j^2}{r_j^2}\right)^{1/2}
\le C' m \frac{A^{3/2}}{V}.
```

The choice of rank proportional to $`p_j^{2/3}`$ makes the summand before normalization proportional to $`p_j^{2/3}`$ as well. For fixed $`t`$, the binomial probabilities obey $`p_j\le C_t n^{-1/2}\exp(-c_t(j-nt)^2/n)`$. On a fixed interval about $`t`$ away from the endpoints this follows from Stirling's estimate and the quadratic bound on binary relative entropy. Outside that interval an exponential tail bound absorbs the missing factor $`n^{-1/2}`$ by reducing the Gaussian exponent constant. Summing the Gaussian envelope for $`p_j^{2/3}`$ gives $`A=O_t(n^{1/6})`$.

For $`m\le c_{t,w}V n^{-1/4}`$ with sufficiently small constant, the trace distance between the averaged alternative and the Gibbs null is strictly below $`1/3`$. With equal priors the minimum average error is then strictly above $`1/3`$. A test succeeding on every state in the promise would also succeed on these averages, which is impossible. This proves the converse even for a single measurement on all charged copies.

For the [coherence-width extension](coherence-groups.md#converse-repair-the-calibration-without-paying-a-statistical-price) at infinite temperature, one cannot simply replace individual energy shells with larger groups: the resulting random projectors need not preserve the finer calibrated energy histogram. A shellwise filter and a quantitative purification-overlap argument restore the exact histogram without compromising indistinguishability or the rank-based work guarantee.
