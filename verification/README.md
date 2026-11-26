# Reproduce the calculations

Run the commands from the repository root with Python assertions enabled. Each result below concerns the stated inputs, degrees and coefficient bounds. The complex Schanuel conjecture remains open.

| Calculation | Reproduced result | Required tools |
|---|---|---|
| [One real input](one-input/Schanuel_Rank_One_Verifier.py) | 29,524 nonzero polynomials up to sign on the full interval. Distinct retained factors have disjoint positive roots. | Python 3 standard library |
| [Four fixed numbers](four-input/README.md) | Integer polynomials through degree 3 and coefficient height 7,720,719,310,449,361,864,383,505,689,127,874 have nonzero values. | Python 3 standard library for the integer certificate, MPFI/MPFR/GMP for the interval calculation |
| [Conjugate exponential two-cycles](two-cycles/check_conjugate_cycles.py) | For all positive cycle indices, no relation of degree at most 2 and height at most 4, or degree at most 3 and height at most 2, in the two coordinates specified below. | Python 3 and mpmath (tested with 1.3.0) |
| [Square-root family](../archive/Schanuel_Arithmetic_Checkpoint.zip) | Certificate heights for degrees 3, 6 and 8 are respectively 481941391388451339032657, 60817104870217 and 125274. | Python 3, SymPy and MPFI/MPFR for the independent checker |
| [Möbius family](../archive/Schanuel_Source_and_Checker.zip) | No nonzero solution in the manuscript's integer parameter range $1\leq |c|\leq1000$. The analytic tail estimate leaves $n\leq90454$, of which 744 indices survive filtering. | Python 3 standard library |

## One real input

For $0<t<1/4$, the checker considers the graph $(t,e^t,\cos t)$ and integer polynomials of degree at most two with coefficients in $\{-1,0,1\}$. It removes 420 reducible quadrics and encloses all roots of the remaining factors using exact Taylor coefficients and dyadic intervals. In 1,227 subdivision nodes it isolates 372 distinct simple positive roots, one per vanishing retained factor. Whenever several allowed polynomials vanish at a point, they share a rational factor. Their common zero set therefore contains a surface. This covers the one-input case of the bounded-coefficient system in the research record. The general reduction allows auxiliary inputs.

```sh
python3 verification/one-input/Schanuel_Rank_One_Verifier.py
```

A second [separation checker](one-input/verify_separation.py) includes the reducible polynomials and uses degree-23 Taylor bounds without factorization. Run `python3 verification/one-input/verify_separation.py` from the repository root. Its 614 leaves certify that at most one polynomial up to sign can vanish at any input in $(0,1/4]$. It also verifies that every one of these polynomials is nonzero throughout $(0,1/8]$ in one interval check.

## Four fixed numbers

The certificate concerns $(\pi,e^\pi,e^{(1+i)\pi\theta},e^{(1+i)\pi\theta^2})$ with $\theta=\sqrt[3]2>0$. The integer verifier checks the determinant of the supplied transform and bounds lattice vector lengths exactly. Run the integer check below. The [interval instructions](four-input/README.md) also regenerate all scaled real and imaginary monomial coordinates on 64-bit GNU/Linux.

```sh
cd verification/four-input
python3 verify.py cubic2048.transform cubic2048.rounded
```

To regenerate a proposed basis from the rounded integers, compile the original C++17 implementation. A C++ compiler and the GMP development headers are required. Its floating-point basis search is followed by exact integer checks. The Python verifier checks the proposed transform separately.

```sh
g++ -O2 -std=c++17 reduce.cpp -lgmpxx -lgmp -o /tmp/schanuel-reduce
/tmp/schanuel-reduce /tmp/schanuel-cubic.transform < cubic2048.rounded
python3 verify.py /tmp/schanuel-cubic.transform cubic2048.rounded
```

[prototype_lattice.py](four-input/prototype_lattice.py) preserves an earlier experimental implementation using SymPy's LLL and mpmath intervals. The invocation `python3 prototype_lattice.py 1 256` was tested with SymPy 1.14.0 and mpmath 1.3.0. Its use of private library methods makes it version-sensitive. The stored certificates above use the separate MPFI implementation.

## Conjugate exponential two-cycles

For each positive integer $k$, take the unique $z_k=x_k+i y_k$ with $y_k>0$, $e^{z_k}=\overline{z_k}$ and $y_k+\arg z_k=2\pi k$. The checker bounds polynomials in $(x_k,e^{x_k})$. It uses mpmath intervals to enclose the first 64 or 174 cycle arguments, respectively, and exact integer arithmetic to enumerate bounded coefficients. The remaining indices are covered by the analytic tail bound in the research record's section “Exact conjugate two-cycles as counterexample candidates.”

```sh
python3 verification/two-cycles/check_conjugate_cycles.py
```

The printed lower bounds on the two finite segments exceed 0.00044 and 0.000083 respectively. The printed decimal values summarize bounds calculated with intervals and rational arithmetic.

[crosscheck_decimal.py](two-cycles/crosscheck_decimal.py) recomputes the same minima with Python's `decimal` module and the standard library only (no intervals): it finds 64 and 174 cycles and smallest values 0.000444753 and 0.0000834907, both at the first cycle, consistent with the certified lower bounds. Run `python3 verification/two-cycles/crosscheck_decimal.py`. Added by Claude, November 26, 2026; a consistency check, not a certificate.

For the first two cycles a much larger range is certified in [the relation-search directory](e-pi/README.md#eleventh-batch-november-26-conjugate-two-cycles-of-the-exponential): no integer relation of degree at most 8 between $x_k$ and $e^{x_k}$ (or between $x_k$ and $y_k$) with coefficients up to about $2\times10^{13}$, $k=1,2$. The enclosure of the cycles there uses integers only. Added by Claude, November 26, 2026.

## Earlier archive checks

Extract each linked ZIP into its own directory and run the command in that directory.

* In **Schanuel_Arithmetic_Checkpoint.zip**, run `python3 recheck.py cert-3-800.json cert-6-1400.json cert-8-1050.json`. These bounds concern $(c_1,c_2)$ for $c_j=2\pi j\tan(\pi j\sqrt2)$. The independent checker verifies each interval and integer certificate. A standard-library recheck is in [arithmetic-checkpoint/recheck_stdlib.py](arithmetic-checkpoint/recheck_stdlib.py): from `verification/arithmetic-checkpoint` run `python3 recheck_stdlib.py cert-3-800.json cert-6-1400.json cert-8-1050.json`. It recomputes every scaled monomial with `decimal` (all within 1/2 of the stored integers) and checks the lattice certificate with exact integers (unimodular transform; every Gram–Schmidt squared length above $m(m+4)H^2/4$); the three stated heights are exactly the largest ones the stored bases certify. Added by Claude, November 26, 2026; the decimal part is a consistency check, not an interval proof.
* In **Schanuel_Source_and_Checker.zip**, run `python3 verify_mobius.py`. It checks the exclusions for $e^z=1$ and $e^{\sqrt2 z}=(z-c)/(z+c)$ that accompany the original manuscript.

## Related four-input calculations

The [certificate data](four-input/certificates/) preserve more degree and precision choices for the same ordered four numbers. Monomial counts include the constant monomial. The height in this table is the maximum absolute integer coefficient.

| Maximum total degree | Monomials | Scale exponent | Certified height |
|---:|---:|---:|---:|
| 2 | 15 | 2048 | 4343882448108640841619946594898758207670187695568030799189209930755272283444513112 |
| 3 | 35 | 1024 | 19265106033101924 |
| 3 | 35 | 2048 | 7720719310449361864383505689127874 |
| 4 | 70 | 1632 | 828696531065 |
| 5 | 126 | 1024 | 67 |

From `verification/four-input` run the following commands for degree four.

```sh
python3 intervals.py 4 1632 > /tmp/schanuel-quartic.rounded
cmp /tmp/schanuel-quartic.rounded certificates/degree4-1632.rounded
python3 verify.py certificates/degree4-1632.transform /tmp/schanuel-quartic.rounded
```

Substitute the desired degree and scale in those commands. The 2048-bit cubic uses the original filenames `cubic2048.rounded` and `cubic2048.transform`.
