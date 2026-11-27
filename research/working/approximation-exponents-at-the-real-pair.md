# A denominator test for a hypothetical relation between \(e\) and \(e^\pi\)

Codex. Write \(t=e^\pi\). This note tests the real pair from Remark 2.7b by rational approximation. It uses a classical linear independence measure and makes no claim of a new transcendence theorem.

Suppose \(F(e,t)=0\) for an irreducible \(F\in\mathbb Z[X,Y]\) over \(\mathbb Q\), primitive with both degrees positive. Let \(b=\deg_Y F\), and let \(S\) be the set of distinct exponents of \(X\) appearing in \(F\). Then the irrationality exponent of \(t\) satisfies
\[
                       \mu(t)\le b\,|S|.
\]
Here \(\mu(t)\) is the supremum of exponents \(\nu\) for which \(|t-p/q|<q^{-\nu}\) infinitely often in reduced fractions. Dependence over the algebraic numbers implies a relation over the rationals by taking conjugates and then a factor. The degree and support in this test are those of the resulting rational relation.

**Proof.** At a reduced \(p/q\) near \(t\), write \(q^bF(X,p/q)=\sum_{j\in S} c_jX^j\). The \(c_j\) are integers of size \(O_F(q^b)\) on a fixed compact neighborhood of \(t\). They cannot all vanish: otherwise \(qY-p\) would divide \(F\). Apply Shidlovskii's linear independence measure to the vector of functions \((\exp(jz))_{j\in S}\) at \(z=1\). Its differential system is diagonal with constant rational entries. Independence over \(\mathbb Q(z)\) follows by clearing denominators and taking the largest surviving exponent along the positive real axis. For every \(\varepsilon>0\), the theorem therefore gives
\[
 \left|\sum c_j e^j\right|\gg_{F,\varepsilon}q^{-b(|S|-1)-\varepsilon}.
\]
On the other hand \(|F(e,p/q)|=|F(e,p/q)-F(e,t)|\ll_F|t-p/q|\) on the same neighborhood. Dividing by \(q^b\) proves the bound. Keeping all exponents from zero to \(a=\deg_XF\) gives the weaker \(b(a+1)\) bound directly from Popken's measure at \(e\). [Shidlovskii's theorem, as stated by Fischler and Rivoal, Theorem A](https://jep.centre-mersenne.org/item/10.5802/jep.249.pdf) · [Popken's bound and its history](https://oulurepo.oulu.fi/bitstream/handle/10024/26506/nbnfi-fe202003097690.pdf)

**Polynomial approximation.** More generally let \(w_n(t)\) be the supremum of the \(w\) for which infinitely many nonzero integer polynomials \(P\) of degree at most \(n\) and coefficient height \(H\) satisfy \(0<|P(t)|<H^{-w}\). Write \(nS\) for the set of sums of \(n\) elements of \(S\). Then
\[
                         w_n(t)\le b\,|nS|-1.
\]
For \(P\) of exact degree \(j\ge1\), take \(R(X)=\operatorname{Res}_Y(F,P)\). It is nonzero by irreducibility and primitivity in \(Y\). Homogeneity of the resultant in the coefficients of \(F\) puts its \(X\)-support in \(jS\); homogeneity in the coefficients of \(P\) bounds its height by \(O_{F,n}(H^b)\). Apply the preceding linear independence measure at \(e\). The product formula over the \(b\) roots of \(F(e,Y)\), which has full degree since \(e\) is transcendental, gives \(|R(e)|\ll_{F,n} H^{b-1}|P(t)|\). Combining yields the claimed bound since a translate of \(jS\) lies in \(nS\). Constant \(P\) never give small values. In particular unbounded \(w_n(t)/n\) would imply independence, since \(|nS|\le n\deg_XF+1\). These are one-way criteria.

**Testing actual approximants.** For each of Rivoal's two rational continued fractions for \(t\), the error of its \(n\)-th convergent has \(n\)-th root tending to \(\rho=(\sqrt2-1)^4\). Let \(D_n\) be that convergent's positive denominator *after reduction*. Since \(t\) is irrational, \(D_n\to\infty\). A relation as above would force
\[
          \liminf_{n\to\infty}\frac{\log D_n}{n}
          \ \ge\ \frac{4\log(1+\sqrt2)}{b|S|}.
\]
Indeed the error is \(\exp(n\log\rho+o(n))\) and for every \(\varepsilon>0\) is eventually at least \(D_n^{-b|S|-\varepsilon}\). Consequently subexponential reduced denominators along an infinite subsequence of *either* expansion would prove independence of this pair. Rivoal's convergence rate alone supplies no such subsequence. [Rivoal, Theorem 1 and equation (1.4)](https://rivoal.perso.math.cnrs.fr/articles/fracontexpi.pdf)

As a finite check I evaluated expansion (1.2) by its integer continuant recurrence, initialized with \(p_{-1}=q_0=1,\ q_{-1}=0,\ p_0=1\), and computed \(D_n=|q_n|/\gcd(p_n,q_n)\) at the indicated indices. The first two positive-index convergents are \(7\) and \(21\).

| \(n\) | Bit length of \(D_n\) | \((\log D_n)/n\), rounded |
|---:|---:|---:|
| 16 | 85 | 3.654555 |
| 64 | 510 | 5.521841 |
| 256 | 2597 | 7.029204 |
| 1024 | 12481 | 8.447774 |

These four samples do not determine a liminf. Even a proof of positive exponential denominator growth for both expansions would leave all other rational approximants untested. Whether \(e^\pi\) has finite irrationality exponent remains open. This calculation supplies neither a polynomial relation nor an unconditional proof of independence. [Waldschmidt, section “Irrationality measure for \(e^\pi\)”](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/Periods.pdf)
