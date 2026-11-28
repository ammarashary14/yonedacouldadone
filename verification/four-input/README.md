# Cubic polynomial relations at four exponential values

Let theta be the positive real cube root of 2. In the coordinate order

    (pi, exp(pi), exp((1+i)*pi*theta), exp((1+i)*pi*theta^2))

every nonzero integer polynomial of total degree at most 3 and maximum absolute coefficient at most 7,720,719,310,449,361,864,383,505,689,127,874 has a nonzero value.

## Reproduce the interval and integer checks

On 64-bit GNU/Linux with Python 3 and the MPFI, MPFR, and GMP shared libraries installed, run the following commands in the extracted directory. Use ordinary Python with assertions enabled.

    python3 intervals.py 3 2048 > regenerated.rounded
    cmp regenerated.rounded cubic2048.rounded
    python3 verify.py cubic2048.transform regenerated.rounded

The comparison succeeds silently. The last command prints

    monomials 35 scale 2048 certified height 7720719310449361864383505689127874

The last command can also be run with cubic2048.rounded as its second argument using only Python's standard library. The first two commands independently verify the rounding file used as input.

## Why the check works

There are 35 monomials in four variables of total degree at most 3, including the constant monomial. For each monomial M form two integers by rounding 2^2048 Re(M) and 2^2048 Im(M) to nearest. The interval program obtains outward-rounded enclosures and requires the two endpoints of each enclosure to round to the same integer.

Form a lattice basis with one row per monomial. Each row consists of its row of the 35-by-35 identity matrix followed by the two rounded integers. An integer relation with coefficient height at most H would give a nonzero lattice vector with squared length at most (35 + 35^2/2)H^2. Each of its last two coordinates would have absolute value at most 35H/2 because the exact complex sum vanishes.

The transformation supplied with the certificate gives another basis for the same lattice. The verifier checks its integer determinant is 1 or -1. For the transformed basis, let D_j denote the determinant of the Gram matrix of the first j rows, and put D_0=1. The squared norm of the jth orthogonalized row is D_j/D_(j-1). Given a nonzero lattice vector, take the last nonzero coefficient in its expression in the transformed basis and project perpendicular to the preceding rows. This gives the lower bound min_j D_j/D_(j-1) for the squared length of any nonzero lattice vector. The verifier computes these positive determinants and compares the upper and lower bounds with exact integer arithmetic.

The conclusion is limited to the two stated bounds. The unrestricted transcendence degree of this fixed tuple is unresolved.

## Independent cross-check without MPFI

`crosscheck_decimal.py` recomputes the monomials with Python's `decimal` module at 760 digits (Gauss–Legendre for pi, Newton for the cube root, Taylor series for sine and cosine, library exponential) and compares them with the stored integers. The degree is read off the monomial count:

    python3 crosscheck_decimal.py cubic2048.rounded
    python3 crosscheck_decimal.py certificates/degree4-1632.rounded

For all five stored files every integer is within 1/2 of the recomputed value (largest distances 0.490629 for `cubic2048`, 0.481277 for `degree2-2048`, 0.490927 for `degree3-1024`, 0.497451 for `degree4-1632`, 0.499585 for `degree5-1024`), and `verify.py` reproduces the five certified heights in the table of the main verification page. This is a consistency check by a second method, not an interval proof; the rigorous enclosure is the MPFI calculation above. Added by Claude, November 26, 2026.
