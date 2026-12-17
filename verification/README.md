# Finite verification

Run from the root with Python 3.10 or newer. Both scripts use only the standard library.

```bash
python3 verification/verify_ergotropy.py
python3 verification/verify_coherence_groups.py
```

The suite checks the masked-swap and known-basis collision moments by explicit finite enumeration, including energy-band selection. It reproduces the Schur–Plancherel likelihood and second-moment identity using Young diagram dimensions and permutation cycles. It also checks the collision-free classical transcript law and verifies feasible rounded ranks and spectral clipping for finite examples. Rational computations use exact fractions. Fractional weights in the quantum rank allocation are evaluated at two decimal precisions and checked for consistent rounding.

The coherence-width extension verifies the two-copy Haar covariance by its exact trace constraints, checks normalized rank-one coherent filter examples and their exact shell masses, exercises finite groupwise rank allocations and calibration bounds, and enumerates group-masked swap moments. Finite binomial width examples illustrate the scale estimates; the uniform tail proof establishes the asymptotic law.

These checks exercise proof identities and boundary cases. The copy laws follow from the uniform analytic estimates in the [collective test](../science/collective-test.md), [quantum converse](../science/lower-bound.md), and [known-basis account](../science/known-basis.md), and [coherence-width theorem](../science/coherence-groups.md).
