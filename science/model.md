# Energy calibration and extractable work

[Repository guide](../README.md) · [Collective test](collective-test.md) · [Converse](lower-bound.md) · [Known basis](known-basis.md) · [Positive temperature](temperature.md) · [Coherence-width law](coherence-groups.md)

An energy measurement sorts a spin battery into sectors. It reveals how many spins are excited but leaves the state within each sector unresolved. A cyclic global unitary can subsequently rearrange individual eigenvalues across sectors. Its potential to decrease mean energy depends on that unresolved spectrum.

## Physical and statistical model

The battery has $`n`$ spins with common unit gap. Let $`H=\sum_{i=1}^n |1\rangle\langle1|_i`$, let $`\Pi_j`$ project on energy $`j`$, and let $`D_j=\binom nj`$. Fix a Gibbs excitation probability $`t\in(0,1/2]`$ and a work density $`w\in(0,t)`$. Then

```math
p_j=\mathrm{tr}(\Pi_j\rho)=\binom nj t^j(1-t)^{n-j},
\qquad
\rho=\bigoplus_{j=0}^n p_j\rho_j ,
```

where each $`\rho_j`$ is a density operator on its shell. This expression encodes two assumptions: $`[\rho,H]=0`$ and exact Gibbs calibration of the energy outcomes. It fixes $`\mathrm{tr}(H\rho)=nt`$ for every state considered. The bath temperature for a unit gap is specified by inverse temperature $`\beta=\log((1-t)/t)`$. Here $`t=1/2`$ is infinite temperature.

One unknown $`\rho`$ is held fixed and the receiver is supplied independent copies $`\rho^{\otimes m}`$. It must decide between a passive calibrated state and a calibrated state of ergotropy at least $`wn`$. The error must be at most $`1/3`$ for each state in the promise. The null includes the known Gibbs state $`\bigoplus_j p_j I_{D_j}/D_j`$. The receiver knows $`H,t,w`$. In the quantum regime it can make any joint measurement. In the known-basis regime there is a supplied common resolving basis within the shells and the promise restricts every state to be diagonal in that basis.

**Ergotropy** is $`\mathcal W(\rho)=\mathrm{tr}(H\rho)-E_{\mathrm{pas}}(\rho)`$, with

```math
E_{\mathrm{pas}}(\rho)=\min_U\mathrm{tr}(HU\rho U^\dagger)
=\sum_{i=1}^{2^n} E_i\lambda_i.
```

Here $`E_i`$ lists energies in nondecreasing order and $`\lambda_i`$ lists eigenvalues of $`\rho`$ in nonincreasing order. In an energy basis the output populations of a unitary conjugation are a doubly stochastic transform of the input spectrum. The rearrangement inequality gives the lower bound, attained by a unitary sorting the spectrum into the energy basis. Zero ergotropy is passivity. Within this stationary class, being passive means that every eigenvalue of a lower shell is at least every eigenvalue of a higher shell.

At $`t=1/2`$, the mean eigenvalue in each shell is $`2^{-n}`$. Passivity orders adjacent shells and their equal means force all their eigenvalues to be the same. Thus the passive calibrated null is uniquely maximally mixed there. At finite positive temperature the null can include other passive states.

## Matching copy laws

For $`q=t-w`$, put $`V_n(q)=\sum_{j\leq\lfloor qn\rfloor}\binom nj`$. For fixed $`t,w`$ and large $`n`$, the quantum minimax copy cost is $`\Theta_{t,w}(V_n(q)n^{-1/4})`$. In the known-basis family it is $`\Theta_{t,w}(\sqrt{V_n(q)})`$. These orders hold both for the composite passive null and for its Gibbs member alone. The [quantum](collective-test.md) and [known-basis](known-basis.md) receivers have matching [lower bounds](lower-bound.md). The ratio of consecutive binomial coefficients below $`\lfloor qn\rfloor`$ is bounded away from one for fixed $`q\lt 1/2`$. Stirling's formula gives

```math
V_n(q)=\Theta_q\!\left(\frac{2^{n h_2(q)}}{\sqrt n}\right),
\qquad h_2(q)=-q\log_2 q-(1-q)\log_2(1-q).
```

Every energy-only record has the same law under both hypotheses. Copies offer evidence through purity and spectral statistics within the shells. At any fixed calibration, the lower-bound states retain all $`p_j`$ while confining the total rank to $`V_n(q)`$. If a state has rank at most this number, its eigenvalues can all be placed at energies at most $`\lfloor qn\rfloor`$. Its work is at least $`wn`$ even though the source histogram is unchanged.

As a simple finite example, for four spins at $`t=1/2`$, concentrate each shell's probability on one vector within that shell. The nonzero eigenvalues are $`6/16,4/16,4/16,1/16,1/16`$. They fit exactly into the one ground state and four states at energy one. The passive energy is $`10/16`$ and the mean source energy is two, so the state has ergotropy $`11/8`$. Its energy-only outcome probabilities equal those of the maximally mixed state.

## Relaxing stationarity at infinite temperature

The [coherence-width theorem](coherence-groups.md) keeps all energy-shell probabilities fixed at $`p_j=D_j/2^n`$, but permits arbitrary coherence between energy shells within each known consecutive group of $`b`$ shells. The state is block diagonal across groups, not necessarily across individual shells. For fixed $`w\in(0,1/2)`$ and all $`1\le b\le n+1`$, including widths depending on $`n`$, the sharp collective copy cost is

```math
\Theta_w\!\left(V_n(1/2-w)\min\{1,\sqrt b\,n^{-1/4}\}\right).
```

The groupwise spectral statistic preserves coherence within the groups. In the matching converse, shellwise filtering of Haar alternatives restores all calibrated probabilities while preserving total rank; the correction vanishes in trace distance even for the charged number of copies. The result concerns the same ergotropy and error promise and recovers the stationary case at $`b=1`$. A single group yields the unrestricted-coherence result. The stationary positive-temperature and known-basis results above retain their original assumptions.

## Interpretation

This is a promise test against passive states. For work between zero and $`wn`$ the decision carries no guarantee. The energy measurement here is the spectral measurement of $`H`$ with one label per shell. A full spin-basis record is a different measurement. Every input copy counts even if its energy is unused by the statistic. The statement concerns single-battery ergotropy and copy access, with ideal collective processing and no claim about implementing the optimal work-extraction unitary.
