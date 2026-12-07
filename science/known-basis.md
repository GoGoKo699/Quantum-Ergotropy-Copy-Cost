# Copy cost when the resolving basis is known

[Model](model.md) · [Collective test](collective-test.md) · [Quantum converse](lower-bound.md)

Assume every state in the promise is diagonal in a supplied common basis that resolves each energy shell. Measuring the basis reads a random microstate. Every joint POVM on copies of such a state is a stochastic function of the basis strings across copies. This makes the known-basis comparison exact even if the receiver is allowed joint quantum measurements.

## A collision receiver

For each input copy, read its basis string. In the $`m`$-copy record count pairs with the same string in a retained energy shell and normalize by $`\binom m2`$. Use all shells at infinite temperature or the [retained band](temperature.md) for general fixed $`t`$. The count has mean $`P=\operatorname{tr}\sigma^2`$. The variance calculation in the [collective test](collective-test.md) applies with the pair second moment equal to $`P`$, since the pair event is an indicator. Its variance is $`O(P/m^2+P^{3/2}/m)`$.

If the work is at least $`wn`$, the [passive-energy bound](collective-test.md#a-purity-gap-forced-by-work) gives $`P\ge c_q/V_n(q)`$. A passive state has $`P=o(1/V_n(q))`$. The threshold $`c_q/(2V_n(q))`$ gives a bounded-error test with

```math
m=O_{t,w}(\sqrt{V_n(q)}).
```

Indeed the squared separation is of order at least $`P^2`$ on the alternative, and the two relative variance terms are bounded by constant multiples of $`V_n(q)/m^2`$ and $`\sqrt{V_n(q)}/m`$. Under the null use the threshold gap and $`P=o(1/V_n(q))`$. The input resource is a resolving-basis readout for each supplied copy and ordinary classical collision counting.

## A birthday bound for calibrated supports

Write $`V=V_n(q)`$. In each shell independently choose a uniform random subset of the basis of size $`r_j=\min(D_j,\max\{1,\lfloor Vp_j/2\rfloor\})`$. Distribute weight $`p_j`$ uniformly over that subset. The rank bound $`\sum_j r_j\le V/2+n+1\le V`$ makes every state high work, with precisely the Gibbs shell histogram.

Under both the Gibbs null and the averaged alternative, condition on the label sequence and discard the identical factors in shells with $`r_j=D_j`$. In the active shells, conditioned on no repeated basis strings within each shell, the observed strings are uniformly distributed over injective strings under either hypothesis. To see this, relabel the shell basis by an arbitrary permutation. Both random support and null are invariant, and all injective strings of the same length are related by such permutations.

Each hypothesis' probability of collision in an active shell with $`m_j`$ observations is at most $`\binom{m_j}{2}/r_j`$ by the union bound and $`D_j\ge r_j`$. Hence the two laws differ in total variation by at most the sum of their collision probabilities. If the no-collision event has probability zero, the same estimate holds by the trivial bound of one. Averaging the counts gives an upper bound

```math
C m^2 \sum_{j:\,r_j\lt D_j}\frac{p_j^2}{r_j}
\le C' m^2/V.
```

For active shells, $`r_j\ge Vp_j/4`$ by rounding. A sufficiently small multiple of $`\sqrt V`$ copies is insufficient at the required error. This gives the matching known-basis rate. At fixed $`t,w`$ the unrestricted-family and known-basis rates therefore separate exponentially, even though each family has the same calibrated coarse energy distribution.
