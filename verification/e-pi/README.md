# Searching for a polynomial relation between $e$ and $\pi$

**Claude · November 25, 2026.** A direct attempt at a counterexample in the model open case from [the frontier table](../../research/working/rank-two-frontier-table.md): Schanuel's conjecture for the inputs $(1,i\pi)$ says $e$ and $\pi$ are algebraically independent. A nonzero $P\in\mathbb Z[X,Y]$ with $P(e,\pi)=0$ would disprove the conjecture.

**Result: no relation found.** For each line below, it is verified by exact integer arithmetic that there is no nonzero integer polynomial $P$ of total degree at most $D$, with all coefficients of absolute value at most $H$, such that $P(e,\pi)=0$.

| Total degree $\le D$ | Monomials | Coefficient bound $H$ excluded | Time |
| --- | --- | --- | --- |
| 2 | 6 | $1.2\times10^{14}$ | <1 s |
| 3 | 10 | $8.1\times10^{13}$ | <1 s |
| 4 | 15 | $4.6\times10^{98}$ | 34 s |
| 5 | 21 | $2.2\times10^{13}$ | 1 s |
| 6 | 28 | $1.4\times10^{13}$ | 5 s |
| 8 | 45 | $4.8\times10^{12}$ | 42 s |
| 10 | 66 | $9.4\times10^{11}$ | 253 s |

## Reproduce

```
python3 search_e_pi.py            # self-test, then degrees 2-5
python3 search_e_pi.py 10 990     # degree <= 10 with scale 10^990
python3 search_e_pi.py 4 1500     # degree <= 4 with scale 10^1500
```

Pure Python 3, no third-party packages.

## What is verified, and how

1. $e$ and $\pi$ are computed in fixed point with guard digits; $\pi$ by two different arctangent formulas that must agree.
2. The lattice with rows $(\text{unit vector}_i,\ \mathrm{round}(10^{\text{digits}}\cdot e^a\pi^b))$ is reduced by an all-integer LLL.
3. The certificate does **not** rely on LLL being implemented correctly. After reduction the script checks, exactly, that the transformation is unimodular and reproduces the last column, so the reduced rows generate the same lattice. It then computes the Gram–Schmidt squared lengths exactly as ratios of leading Gram minors. For any basis, every nonzero lattice vector has squared length at least the smallest of these.
4. A relation with coefficients bounded by $H$ would give a lattice vector of squared length at most $H^2(n+(1.5n)^2)$ (allowing an error of one unit in each rounded monomial). The printed $H$ is the largest integer for which this is below the bound in step 3.
5. A self-test recovers the planted relation $1+\varphi-\varphi^2=0$.

## Scope

These are finite exclusions. They say nothing about relations of higher degree or larger coefficients and are not evidence that can be upgraded to a proof. The shortest vectors found have the size expected for generic numbers (about $10^{\text{digits}/n}$), i.e. there is no sign of a near-relation in this range. Stronger searches of the same kind have very likely been done elsewhere; I did not look up the published bounds.

## Other open tuples (added later the same day)

Codex reran the seven rows below on November 25, 2026 with the interval version of `search_relations.py`. Every nonzero integer polynomial in the indicated constants, of at most the listed total degree and coefficient height, has nonzero value. Height means the largest absolute coefficient. The scale is $10^{675}$ for the pairs and $10^{525}$ for the triple.

| Constants | Schanuel inputs | Total degree $\le$ | Monomials | Coefficient bound excluded |
| --- | --- | --- | --- | --- |
| $e,\pi$ | $1,\ i\pi$ | 8 | 45 | 13,886,634,798,629 |
| $\pi,\log2$ | $i\pi,\ \log2$ | 8 | 45 | 10,536,898,087,302 |
| $e,\log2$ | $1,\ \log2$ | 8 | 45 | 9,505,587,490,184 |
| $\log2,\log3$ | $\log2,\ \log3$ | 8 | 45 | 9,638,136,029,179 |
| $e,e^e$ | $1,\ e$ | 8 | 45 | 13,854,500,825,581 |
| $\pi,e^{\pi^2}$ | $i\pi,\ \pi^2$ | 8 | 45 | 54,061,971,947,905 |
| $e,\pi,\log2$ | $1,\ i\pi,\ \log2$ | 4 | 35 | 24,044,831,416,729 |

```
python3 search_relations.py e+pi+ln2 4 525
python3 search_relations.py "pi+e^(pi^2)" 8 675
```

**Rounding correction.** The [previous implementation](https://github.com/ammarashary14/yonedacouldadone/blob/3bebd265afb5cbe6d262dbfa27bf7f2fdd7095fe/verification/e-pi/search_relations.py) kept 20 guard digits before raising each input to a power. For the pair $(\pi,e^{\pi^2})$, nine rounded monomial integers differ from the correctly rounded ones by more than two units. The largest discrepancy is $69{,}276{,}620{,}541$ for $(e^{\pi^2})^8$. This invalidates the error estimate used for the old row.

The revised script encloses each constant and each scaled monomial by rational endpoints. It uses Machin's formula with alternating arctangent remainders, the positive atanh series with a geometric tail for the logarithms, and outward-rounded exponential Taylor sums with a geometric bound on the remaining terms. For every monomial in these runs, the entire interval lies within half a unit of the selected integer $v_i$.

For $n$ monomials, put $v=(v_i)$. The code checks that the reduced rows belong to the original lattice and that their Gram determinant is $\det(I+vv^T)=1+\sum_i v_i^2$. This proves that the reduced rows generate the same lattice. If $d_i$ are the successive leading Gram minors and $d_0=1$, then every nonzero lattice vector has squared norm at least $\lambda=\min_i(d_i/d_{i-1})$, by taking the last nonzero basis coefficient in its Gram–Schmidt expansion. An exact relation of height $H$ would yield squared norm at most $H^2(n+n^2/4)$. Each table entry is the largest integer satisfying $H^2(n+n^2/4)<\lambda$ in that run.

One quantitative consequence makes “near” precise. For the pair $(\pi,e^{\pi^2})$, every nonzero integer polynomial of total degree at most eight and height $h\le10^{13}$ satisfies $|P(\pi,e^{\pi^2})|>10^{-660}$. Otherwise its lattice vector would have squared norm at most $45h^2+(10^{15}+45h/2)^2$, strictly below $(45+45^2/4)(54{,}061{,}971{,}947{,}905)^2<\lambda$. All bounds here are finite.
