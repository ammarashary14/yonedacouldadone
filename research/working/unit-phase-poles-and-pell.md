# Integer norms at a unit-phase pole

Private working note. Write \(k=\overline{\mathbb Q}\). In the rank-two curve formulation we look for ordinary complex points for which \(e^{X_1}=Y_1\), \(e^{X_2}=Y_2\), with \(X_i,Y_i\) algebraic functions on a \(k\)-curve. A point with rationally independent inputs would disprove rank-two Schanuel. Here a comparison of the two arguments gives a local obstruction and, for one explicit family, a global interval in which one can rule out even a single point.

## A critical contact order is sufficient

At a point \(p\) on the smooth complete model over \(k\), assume \(Y_i\) are regular nonzero and \(X_1\) has a pole of order \(s\ge1\). Suppose \(X_2-\lambda X_1\) is regular with value zero, where \(\lambda\) is a real algebraic irrational of degree \(d\), and both \(Y_i(p)\) are roots of unity. Choose a local algebraic parameter \(t\). Use the branches of \(\log(Y_i/Y_i(p))\) vanishing at \(p\), and put
\[
h=X_2-\lambda X_1-\log(Y_2/Y_2(p))+\lambda\log(Y_1/Y_1(p)).
\]
If \(h\) vanishes to order \(\ell\ge(d-1)s\), no common graph points accumulate at \(p\).

Indeed, let \(\tau=2\pi i\) and write \(Y_j(p)=e^{\tau r_j}\) with \(r_j\in\mathbb Q\). At a common graph point there are integers \(m,n\) such that
\[
h/\tau=n+r_2-\lambda(m+r_1)=L\ \in K=\mathbb Q(\lambda).
\]
If \(h\equiv0\), irrationality forces \(m=-r_1,n=-r_2\), incompatible with \(X_1\) becoming unbounded. Otherwise write \(X_1=A t^{-s}(1+O(t))\), \(h=B t^\ell(1+O(t))\), with \(A,B\in k^\times\). The coefficients of positive order in the logarithms are algebraic, as follows by integrating their algebraic logarithmic derivatives. Along a putative sequence \(m\sim (A/\tau)t^{-s}\). For any other embedding \(\sigma:K\to\mathbb C\),
\[
\sigma L=L+(\lambda-\sigma\lambda)(m+r_1)
 \sim (\lambda-\sigma\lambda)(A/\tau)t^{-s}.
\]
The norm of \(L\) therefore has leading term
\[
\frac{B A^{d-1}\prod_{\sigma\ne1}(\lambda-\sigma\lambda)}{\tau^d}
    \, t^{\ell-(d-1)s}.
\]
It lies in \(M^{-d}\mathbb Z\) for a fixed positive integer \(M\), by clearing the denominators of the constants and \(\lambda\). When \(\ell>(d-1)s\) a nonzero norm would approach zero. For equality it would approach a nonzero algebraic multiple of \((2\pi i)^{-d}\), which is transcendental. Both are impossible for this discrete set. In particular two proportional simple poles with quadratic slope satisfy the order requirement automatically once the regular offset vanishes and the endpoints are torsion.

The assumptions on the offset have a precise interpretation. Suppose only that \(B_0=(X_2-\lambda X_1)(p)\in k\), and choose any logarithms \(L_j\) of \(Y_j(p)\in k^\times\). The constant \((B_0-L_2+\lambda L_1)/\tau\) is algebraic exactly when \(B_0=0\) and both outputs at \(p\) are roots of unity. To see this, extend \(\tau\) to a rational basis of the span of \(\tau,L_1,L_2\). Baker's inhomogeneous theorem gives independence of 1 and this basis over \(k\). A putative algebraic offset forces \(B_0=0\). In each direction other than \(\tau\), the coefficient is \(\lambda a-b\) for rationals \(a,b\), forcing both to vanish. Thus both logarithms are rational multiples of \(\tau\). The converse follows from their explicit form. [Baker, *Linear forms in the logarithms of algebraic numbers*](https://www.cambridge.org/core/journals/mathematika/article/abs/linear-forms-in-the-logarithms-of-algebraic-numbers-iii/C3A7D8C6F454E237D6A3FBAD8DBD006D)

## An explicit global exclusion and effective finite remainder

Let \(D\ge2\) be a nonsquare integer. For nonzero real \(a\) consider on the parameter line
\[
X_1=it,\qquad Y_1=1,\qquad X_2=i\sqrt D\,t,\qquad Y_2=(t+ia)/(t-ia).
\]
This is an algebraic curve over \(k\) for \(a\) algebraic. The first equation forces \(t=2\pi m\), \(m\in\mathbb Z\), including at complex parameter values. The second fails at \(t=0\). For \(m\ne0\) the second is equivalent, by the half-angle formula, to
\[
a=A_m=2\pi m\tan(\pi m\sqrt D).
\]
Here \(A_{-m}=A_m\). A graph hit at nonzero \(m\) for any real algebraic \(a\) would be a rank-two counterexample: the two inputs are rationally independent and all four graph coordinates are algebraic over \(k(\pi)\).

In fact \(|A_m|>\pi^2/\sqrt D\) for every \(m\ge1\), and the infimum is exactly this threshold. More precisely let \(n\) be the nearest integer to \(\sqrt D m\), \(x=\sqrt Dm-n\), \(j=n^2-Dm^2\ne0\). Since \(0<|x|<1/2\) and \(j=-2\sqrt D m x+x^2\), we have \(2\sqrt D m |x|\ge |j|-x^2\). Moreover
\[
(1-x^2)\frac{\tan(\pi|x|)}{\pi|x|}>1.
\]
Indeed \(\tan u\ge u+u^3/3\) on \([0,\pi/2)\), by integrating \(1+\tan^2u\ge1+u^2\). The last strict comparison follows from \((\pi^2/3)(1-x^2)>1\). This proves \(|A_m|>\pi^2|j|/\sqrt D\).

The finite subsequential limits with \(m\to\infty\) are exactly
\[
-\pi^2 j/\sqrt D \quad
(j\ne0,\ j=u^2-Dv^2\text{ for some }u,v\in\mathbb Z).
\]
Along a bounded subsequence \(x=O(1/m)\), so \(j\) stays bounded and may be taken constant after passing to a subsequence. Taylor expansion of the tangent then gives the displayed limit. Conversely start with any norm representative, choose its sign to make \(u+v\sqrt D>0\), and multiply repeatedly by a positive Pell unit of norm one greater than 1. The new positive integer pairs \(n,m\), eventually with \(n\) the nearest integer, tend to infinity with the specified norm. Taking \(j=1\) gives the asserted infimum. Every real \(a\) with \(0<|a|\le\pi^2/\sqrt D\) consequently has no graph point. On the positive side one can replace 1 by the least absolute value of a represented negative norm, because \(\operatorname{sign} A_m=-\operatorname{sign}j\). [Conrad, *Pell's equation, II*, proof of existence of a norm-one unit](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/pelleqn2.pdf)

For an arbitrary nonzero real algebraic parameter \(a\), an explicit computable bound applies:
\[
m^2\ \le\ \frac{a^2(3+\sqrt D\,|a|)}
 {12\pi^4\,\mathrm{dist}(\sqrt D\,a/\pi^2,\mathbb Z)}
 \qquad\text{whenever }a=A_m .
\]
Indeed \(x=\pi^{-1}\arctan(a/(2\pi m))\). Substitute in \(j=-2\sqrt D m x+x^2\), using \(|\arctan z-z|\le|z|^3/3\), \(|\arctan z|\le |z|\), to get the bound. Its denominator is positive since \(\pi^2\) is transcendental, and a positive rational lower bound for the distance can be computed by successive enclosure. This leaves finitely many exact real equalities for any specified parameter beyond the exclusion interval. The proof does not establish transcendence of any individual \(A_m\), which would be needed to dispose of every algebraic parameter in this family by this route.

## At most one branch can ever be algebraic

There is a stronger statement across *all* real algebraic parameters together. For distinct positive integers \(m,n\) one has the exact identity of algebraically closed fields
\[
\operatorname{acl}_{\mathbb C} k(A_m,A_n)
 = \operatorname{acl}_{\mathbb C} k(\pi,u),\qquad u=e^{2\pi i\sqrt D}.
\]
The inclusion from left to right follows by the tangent half-angle identity; no power \(u^m\) is \(1\) or \(-1\). Put \(F=k(A_m,A_n)\) and consider the rational functions \(R_j(T)=(2jT+iA_j)/(2jT-iA_j)\) for \(j=m,n\). We have \(R_j(\pi)=u^j\), so \(R_m(\pi)^n=R_n(\pi)^m\). The two rational functions \(R_m(T)^n\) and \(R_n(T)^m\) cannot be identical: each has a single pole, of order \(n\) on the left and \(m\) on the right. Thus the equality at \(\pi\) makes \(\pi\) algebraic over \(F\). Now \(u\) is algebraic over \(F(\pi)\) by its \(m\)-th power. For \(n=2m\) the tangent doubling formula gives the explicit identity
\[
 (2\pi m)^2=\frac{A_m^2 A_{2m}}{A_{2m}-4A_m}.
\]

In particular, as \(\pi\) is transcendental, at most one positive integer \(m\) in the entire family can have algebraic \(A_m\). The candidate values for different algebraic parameters therefore admit at most one positive-index graph witness in total. Algebraic independence of \(A_m,A_n\) for any particular distinct pair is equivalent to algebraic independence of \(\pi,u\), exactly the rank-two Schanuel inequality at \(2\pi i,2\pi i\sqrt D\). The recovery of the field and the at-most-one conclusion also work on replacing \(\sqrt D\) by any irrational real, without a Diophantine approximation hypothesis.

## Appendix. Exact bidegrees when one coordinate is raised to a power

Let \(\tau,u\in\mathbb C\) each be transcendental over \(k\). If they are independent, so are \(\tau,u^m\) for all positive integers \(m\). If they are dependent, let \(P(T,Y)\in k[T,Y]\) be their irreducible relation, unique up to a nonzero scalar. Put \(a=\deg_T P\), \(b=\deg_Y P\); both are positive. Write \(h\) for the gcd of the positive \(Y\)-exponents in \(P\). Its \(Y\)-constant coefficient is a nonzero polynomial, since \(P\) is irreducible and \(u\ne0\). For the irreducible relation \(P_m\) at \((\tau,u^m)\),
\[
 (\deg_T P_m,\deg_Y P_m)
   =\left(\frac{ma}{\gcd(m,h)},\frac{b}{\gcd(m,h)}\right).
\]
This raises only the multiplicative coordinate \(u\) to an integer power. Replacing the first coordinate \(\tau\) by \(m\tau\) leaves the bidegree unchanged by an invertible linear substitution.

For the proof, put \(E_1=k(\tau,u)\), \(E_m=k(\tau,u^m)\). The extension \(E_1/E_m\) is Galois since \(E_1\) contains every root of \(Z^m-u^m\). Its automorphisms send \(u\) to \(\zeta u\) for \(\zeta^m=1\). Such an automorphism exists exactly when \(P(T,\zeta Y)\) is a scalar multiple of \(P(T,Y)\), by the description of the polynomial relations of \((\tau,u)\). Comparing constant terms in \(Y\) forces the scalar to be 1. Comparing the remaining coefficients then gives \(\zeta^h=1\), so \([E_1:E_m]=\gcd(m,h)\). Gauss's lemma gives \([E_1:k(\tau)]=b\) and \([E_1:k(u)]=a\). Since \(u\) is transcendental, \([k(u):k(u^m)]=m\), and taking the two field towers yields the formula.

For a fixed irreducible \(k\)-curve in the \((T,Y)\)-plane, at most one positive \(m\) can place \((m\tau,u^m)\) on it. Vertical and horizontal curves have no such point as both coordinates are transcendental. For any other curve, a point on it is generic, so the ratio of its two bidegrees would have to equal \(ma/b\), which fixes \(m\). More generally there are at most \(B^2\) indices even allowing different curves with both bidegrees at most \(B\), because there are at most \(B^2\) possible positive ratios. Among primes greater than \(B^2\) at most one index can qualify: the ratio of two qualifying indices would be a ratio of products of two integers at most \(B\), incompatible with distinct primes that large. These conclusions also apply to \((\tau,u^m)\) with the first coordinate unchanged. They permit an exceptional index and give no bound on the degree of the original unknown relation.
