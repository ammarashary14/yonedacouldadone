# Finite polynomial exclusions at two exponential pairs

Let $A=(e,e^\pi)$ and $B=(e^\pi,e^{\pi\sqrt2})$. For each row of the table, every nonzero integer polynomial $P(X,Y)$ of **total degree** at most $d$ and **height** (maximum absolute coefficient) at most $H$ satisfies the displayed lower bound for its absolute value. The check covers all monomials including the constant. These finite statements leave algebraic independence of the given pairs undecided.

| Total degree | Height | Monomials | Lower bound at $A$ | Lower bound at $B$ |
| --- | --- | --- | --- | --- |
| 10 | $10^{18}$ | 66 | $2^{-4339}$ | $2^{-4337}$ |
| 14 | $10^{11}$ | 120 | $2^{-5827}$ | $2^{-5826}$ |

## An unrestricted support condition

For either pair $(x,y)$, $x^a y^b$ is transcendental for every nonzero $(a,b)\in\mathbb Z^2$. For pair $A$ the monomial is $e^{a+b\pi}$. When $a\ne0$ this follows from Baker's theorem on nonvanishing linear forms in logarithms. When $a=0$, take $\log(-1)=i\pi$ and apply Gelfond–Schneider to $(-1)^{-ib}$. For pair $B$ the same branch gives $(-1)^{-i(a+b\sqrt2)}$, whose exponent is algebraic and nonreal. Consequently, a polynomial with algebraic coefficients all of whose exponent vectors lie on one affine line cannot vanish at either pair. After factoring out one Laurent monomial, it is a nonzero univariate Laurent polynomial in one transcendental monomial. This applies in arbitrary degree and height. [Baker, *Linear forms in the logarithms of algebraic numbers (III)*](https://www.cambridge.org/core/journals/mathematika/article/abs/linear-forms-in-the-logarithms-of-algebraic-numbers-iii/C3A7D8C6F454E237D6A3FBAD8DBD006D) · [Gelfond–Schneider, statement in Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-linforms.pdf)

## Certificate construction

Let $m_1,\ldots,m_n$ be the monomials of total degree at most $d$ evaluated at the selected pair. Write $C=2^b$. Rigorous interval arithmetic gives integers $w_j$ such that $|C m_j-w_j|\le 1/2$. For the constant, the rounding error is zero. To enclose $\pi$, the code uses Machin's formula and the alternating remainders for both arctangents. An integer square root encloses $\sqrt2$. It evaluates the exponential Taylor series by outward integer rounding and bounds the omitted positive tail by a geometric series. Positive interval products and repeated multiplication enclose all the powers.

The lattice is the integer row span of $[I_n\mid w]$. The verifier checks that an integer matrix $U$ has determinant $\pm1$, rebuilds the basis $[U\mid Uw]$, and computes the leading Gram determinants $D_1,\ldots,D_n$ by exact fraction-free elimination. Set $D_0=1$ and $\Lambda=\min_j D_j/D_{j-1}$. These ratios are the squared Gram–Schmidt lengths. In every nonzero integer combination, the highest-index basis vector with nonzero coefficient contributes at least its squared Gram–Schmidt length to the total squared norm. Thus $\Lambda$ bounds all nonzero squared lattice lengths below.

For nonzero coefficient vector $a$ of height at most $H$, the vector $(a,a\cdot w)$ in this lattice therefore satisfies
$$
C|P|\ge \sqrt{\Lambda-nH^2} - (n-1)H/2.
$$
The checker rounds the square root down and the error budget up. The optional floating-point basis search has no role in the validity of the inequalities. As a numerical cross-check, each monomial was also evaluated as a single exponential of a linear combination, using the different identity $\pi=4(\arctan(1/2)+\arctan(1/3))$. This matched the certified nearest integers for both degrees and both pairs.

## Reproduction

Build the optional basis finder with a C++17 compiler and GMP development library. Run the following in the directory containing the two sources.

```sh
g++ -O3 -std=c++17 reduce.cpp -lgmpxx -lgmp -o reduce
python3 check.py A 10 4400 1000000000000000000 --save-basis A-d10.json
python3 check.py B 10 4400 1000000000000000000 --save-basis B-d10.json
python3 check.py A 14 5870 100000000000 --save-basis A-d14.json
python3 check.py B 14 5870 100000000000 --save-basis B-d14.json
```

To replay the exact verifier with an existing integer change-of-basis matrix, replace `--save-basis FILE` with `--basis FILE`. Then Python's standard library suffices. Differences between basis finders can change the numerical separation bound. The certificate includes the integer basis and the scale, so its output is reproducible independently of the basis finder.
