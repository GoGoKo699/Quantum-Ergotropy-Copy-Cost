# Finite verification

Run from the root with Python 3.10 or newer. The script uses only the standard library.

```bash
python3 verification/verify_ergotropy.py
```

The suite checks the masked-swap and known-basis collision moments by explicit finite enumeration, including energy-band selection. It reproduces the Schur–Plancherel likelihood and second-moment identity using Young diagram dimensions and permutation cycles. It also checks the collision-free classical transcript law and verifies feasible rounded ranks and spectral clipping for finite examples. Rational computations use exact fractions. Fractional weights in the quantum rank allocation are evaluated at two decimal precisions and checked for consistent rounding.

These checks exercise proof identities and boundary cases. The copy laws follow from the uniform analytic estimates in the [collective test](../science/collective-test.md), [quantum converse](../science/lower-bound.md), and [known-basis account](../science/known-basis.md).
