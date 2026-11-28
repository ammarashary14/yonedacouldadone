# Degrees of hypothetical relations under rational rescaling

Let \(k=\overline{\mathbb Q}\). Suppose \(x,y>0\) and that every \(x^a y^b\) with \((a,b)\in\mathbb Z^2\setminus\{(0,0)\}\) is transcendental. This holds for both pairs \((e,e^\pi)\) and \((e^\pi,e^{\pi\sqrt2})\), by Baker and Gel'fond–Schneider respectively, as detailed in the [certificate note](certified-exponential-pairs/README.md). For \(r>0\) rational let \(d_r\) be the smallest total degree of a nonzero polynomial over \(k\) vanishing at \((x^r,y^r)\), or infinity if none exists.

**Uniform bounded-degree restriction.** If \(d_r,d_s\le D\) and \(s/r=m/n\) in lowest positive terms, then
\[
mn\le 4D^4 .
\]
There is no coefficient height constraint. In particular, at fixed degree only finitely many positive rational times can support any algebraic-coefficient relation. More specifically, if \(d_r=d<\infty\), then for every prime \(p>2d^2\) one has \(d_{pr}=d_{r/p}=pd\). The case of no relation at any time remains possible.

## Exact degree formula

Absorb \(r\) in the pair and suppose \(d=d_1<\infty\). The point is generic on a unique irreducible curve \(C\) in the two-dimensional torus over \(k\), of projective plane degree \(d\). All rational powers still have transcendence degree one. The stabilizer \(H=\{\zeta:\zeta C=C\}\) under coordinatewise multiplication is finite. Let \(h_m=|H\cap\mu_m^2|\), and let \(g_n\) count the irreducible components of the inverse image of \(C\) under coordinatewise \(n\)-th powering. Then
\[
d_{m/n}=\frac{mn\,d}{g_n h_m}\quad(\gcd(m,n)=1).
\]

Take the component \(B\) containing the positive root point. The \(n\)-torsion group acts transitively on the components: over any generic point the fiber is a torsor under that group. They have equal degree, and their union is defined on the torus by the polynomial \(F(X^n,Y^n)\) for a minimal equation \(F\) of \(C\). This polynomial is reduced because the power map is étale on the torus at generic points, and it has neither coordinate variable as a factor. Its total degree is \(nd\). Thus \(\deg B=nd/g_n\).

For the image of \(B\) under \(m\)-th powering, the generic degree of the map from \(B\) equals \(|\operatorname{Stab}(B)\cap\mu_m^2|\). Indeed a generic point of the irreducible curve lies in no distinct translate from this finite collection, and equal images differ by one such torsion translation. Pulling a general projective line back through \([X:Y:Z]\mapsto[X^m:Y^m:Z^m]\) now gives the image degree \(m\deg B/|\operatorname{Stab}(B)\cap\mu_m^2|\). This is the usual power-map degree formula. [Amoroso, equation (5)](https://www.rivmat.unipr.it/fulltext/2004-3s/pdf/01.pdf)

Coprimality identifies the last cardinal with \(h_m\). Raising to the \(n\)-th power acts invertibly on \(\mu_m^2\) and takes stabilizers upstairs to stabilizers downstairs. Conversely lift \(\eta\in H\cap\mu_m^2\) to its unique \(m\)-torsion \(n\)-th root. This root permutes the components over \(C\), commuting with their transitive \(\mu_n^2\) action. The components form a torsor for a quotient of the abelian group \(\mu_n^2\). Thus this permutation is a translation of order dividing \(n\), and its order also divides \(m\). It is trivial. This proves the formula for the actual branch.

## Bounds independent of the coefficients

The exponent differences in the support of \(F\) span a rank-two lattice. Rank one would put all monomials on a line and force a nonconstant \(x^a y^b\) to be algebraic. A stabilizing translation must multiply \(F\) by a scalar, since a nonzero shift cannot preserve its finite support. Two independent exponent differences therefore cut out a finite torus subgroup containing \(H\) of order their absolute determinant. Each coordinate difference is at most \(d\) in absolute value, so \(|H|\le2d^2\).

On the smooth projective normalization of \(C\), write \(u,v\) for its two coordinate functions. The vectors \((\operatorname{ord}_P u,\operatorname{ord}_P v)\) span rank two. Otherwise some nontrivial \(u^a v^b\) would have trivial divisor and be constant. Each valuation has absolute value at most \(d\), since \(u,v\) are ratios of projective coordinates and a pulled-back line cuts an effective divisor of degree \(d\). Select two independent valuation vectors, with determinant of absolute value \(\Delta\le2d^2\). On the punctured normalization take small loops around the corresponding points, based away from the punctures and singularities. Their actions on the \(n\)-th roots of \(u,v\) are translations by the two valuation vectors modulo \(n\). Consequently the number of orbits of the covering monodromy, equal to \(g_n\), is at most their lattice index \(\Delta\). In particular \(g_p=1\) for primes \(p>\Delta\). These arguments are unchanged after extending scalars from \(k\) to \(\mathbb C\).

Substitution in the exact formula gives \(mn\le4d^3d_{m/n}\) and the stated bound. For a prime \(p>2d^2\), neither stabilizer nor covering contributes a factor of \(p\), giving the two degree equalities.

This result describes what an exact relation at one time would force at all rational powers. It does not first produce a relation or exclude one at time \(1\). In particular, contradicting a hypothetical relation by passing to other rational powers would require an independent upper bound on degrees at those times.
