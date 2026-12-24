# Finite verification

Run from the root with Python 3.10 or newer. All three scripts use only the standard library.

```bash
python3 verification/verify_ergotropy.py
python3 verification/verify_coherence_groups.py
python3 verification/verify_banded_coherence.py
```

The suite checks the masked-swap and known-basis collision moments by explicit finite enumeration, including energy-band selection. It reproduces the Schur–Plancherel likelihood and second-moment identity using Young diagram dimensions and permutation cycles. It also checks the collision-free classical transcript law and verifies feasible rounded ranks and spectral clipping for finite examples. Rational computations use exact fractions. Fractional weights in the quantum rank allocation are evaluated at two decimal precisions and checked for consistent rounding.

The coherence-width extension verifies the two-copy Haar covariance by its exact trace constraints, checks normalized rank-one coherent filter examples and their exact shell masses, exercises finite groupwise rank allocations and calibration bounds, and enumerates group-masked swap moments. Finite binomial width examples illustrate the scale estimates; the uniform tail proof establishes the asymptotic law.

The [band checks](verify_banded_coherence.py) enumerate ordered shell pairs up to 32 spins. They also check the clipping margin after moving probability from the most likely shell into the upper tail in 216- and 512-spin examples. They compute the full two-, three- and four-copy averages in a three-dimensional example by two routes. One traces reference strings directly using the phases and Dirichlet moments of Haar coordinates. The other evaluates the count-dependent factor times the permutation sum. A separate comparison constructs the Schur law by inserting weighted words into tableaux and checks its second moment against the permutation cycle formula for both uniform and nonuniform spectra.

Expected output of the band checks follows.

```text
Ordered shell pairs covered by offset windows: 210000
Clipping checks under calibration error: 16
Shared-reference matrix entries: 7371
Schur likelihood moments from word insertion: 15
```

The first two scripts report case counts for the stationary and known-group identities. All three should exit successfully with assertions enabled. The copy laws follow from uniform analytic estimates in the [collective test](../science/collective-test.md), [quantum converse](../science/lower-bound.md), [known-basis account](../science/known-basis.md), [known-group proof](../science/coherence-groups.md) and [band theorem](../science/banded-coherence.md).
