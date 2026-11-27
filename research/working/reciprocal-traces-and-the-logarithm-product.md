# Isolating the real logarithm product with traces of reciprocals

Let \(x=\log 2,\ y=\log 3\) be real and \(\tau=2\pi i\). The possibility that \(xy\) is algebraic is one of the constant-output tests encountered in the critical-value approach. Instead of estimating a norm, invert its individual factors before summing their squares of reciprocals. The real branch then survives the trace without cancellation. The resulting arithmetic obstacle can be computed explicitly.

For odd integers \(l\ge3\), write
\[
u_{j,l}=l\big(\exp((x+\tau j)/l)-1\big),\qquad
v_{k,l}=l\big(\exp((y+\tau k)/l)-1\big),
\quad |j|,|k|\le(l-1)/2.
\]
Consider the unnormalized sum \(T_l(t)=\sum_{j,k}(u_{j,l}v_{k,l}-t)^{-2}\). This belongs to \(\mathbb Q(t)\) for *every* such \(l\): the two lists are the full roots of \((1+U/l)^l-2\) and \((1+V/l)^l-3\), so the product of their \(l^2\) monic linear factors \(Q_l(t)=\prod(t-u_{j,l}v_{k,l})\) is rational over \(\mathbb Q\) and \(T_l=-(Q_l'/Q_l)'\). This uses separate symmetry and doesn't require a full Kummer group.

## The distinguished branch

Locally uniformly away from the indicated poles one has
\[
T_l(t)\ \longrightarrow\ T(t)=
 \sum_{j,k\in\mathbb Z}\frac{1}{((x+\tau j)(y+\tau k)-t)^2}.
\]
Indeed \(|u_{j,l}|^2=l^2((e^{x/l}-1)^2+4e^{x/l}\sin^2(\pi j/l))\ge x^2+16j^2\), and likewise for \(v\). On a compact set for \(t\), outside finitely many index pairs this bounds the summands by a constant times \((1+j^2)^{-1}(1+k^2)^{-1}\). Fixed factors converge individually. The limiting products are all distinct: equality of their imaginary parts gives an integer relation between \(\log 2,\log 3\), hence equality of both indices by unique factorization. Only \(j=k=0\) yields a real pole, and it is also the unique pole nearest the origin.

For any real \(a\), \(T_l(a)\) is eventually defined. If \(a\ne xy\), it converges to a finite value. At the remaining point,
\[
\lim_{l\to\infty}l^{-2}T_l(xy)=\frac{4}{x^2y^2(x+y)^2}.
\]
The same summable tail bound applies after deleting the term \((0,0)\), even at \(t=xy\). The positive-sheet product is \(xy+xy(x+y)/(2l)+O(l^{-2})\), strictly greater than \(xy\) at finite \(l\). This proves the claimed growth and the absence of any compensating divergence from the other sheets. If \(a=xy\) were algebraic, the limit of \(l^{-2}T_l(a)\) would be transcendental, since \(x+y=\log 6\) is transcendental by Hermite–Lindemann. A sequence in a fixed number field can have such a limit.

## Exact rational coefficients and the obstruction to a differential equation

Let \(M_n(q)=\sum_{h\ge1}h^n q^{-h}\) for \(q=2,3\), \(n\ge1\). Put \(t_m=[t^m]T(t)\). Then
\[
t_m=\frac{(m+1)M_{m+1}(2)M_{m+1}(3)}{((m+1)!)^2}\in\mathbb Q.
\]
Indeed the partial fraction formula for the hyperbolic cotangent gives
\(\sum_{j\in\mathbb Z}(z+\tau j)^{-2}=e^z/(e^z-1)^2\). Differentiate \(m\) times for real \(z>0\) and expand the right side as \(\sum_{h\ge1}h e^{-hz}\). Taking the product of the two resulting sums gives the coefficient formula. In particular \(t_0=3/2\). The quantities \(M_n(q)\) are rational by applying \((u\,d/du)^n\) to \(u/(1-u)\) and substituting \(u=1/q\). [NIST DLMF, §4.36](https://dlmf.nist.gov/4.36)

The series has infinitely many actual poles, each of order two, so it cannot satisfy a nonzero homogeneous linear differential equation over \(\mathbb C(t)\). A solution to such an equation is analytic at all ordinary points reached by analytic continuation. In addition its rational Taylor coefficients have superexponential denominators along a subsequence, even though the radius \(xy\) is positive.

Here are details of the denominator claim. For \(p\ge5\) prime and \(n\equiv1\bmod(p-1)\), one has \(M_n(q)\equiv M_1(q)=q/(q-1)^2\pmod p\). As formal power series over \(\mathbb F_p\), the coefficients \(h^n\) and \(h\) agree by Fermat's theorem, including multiples of \(p\). Both series represent rational functions with denominator a power of \(1-u\); evaluation at \(u=1/q\) is valid for \(q=2,3\). Both \(M_1(q)\) are \(p\)-adic units. Thus
\[
v_p(t_{n-1})=v_p(n)-2v_p(n!).
\]
For any finite bound \(B\ge5\), take arbitrarily large \(n\equiv1\) modulo the least common multiple of the integers \(p(p-1)\) for primes \(5\le p\le B\). Then \(v_p(n)=0\) for these primes. As \(n\to\infty\) in this progression, \(v_p(n!)/n\to1/(p-1)\). Consequently
\[
\limsup_{m\to\infty}\frac{\log\operatorname{den}(t_m)}m
 \ \ge\ 2\sum_{5\le p\le B}\frac{\log p}{p-1}.
\]
The right side is unbounded with \(B\), already by divergence of the sum of reciprocal primes. Thus the coefficients fail the exponential denominator bound required of a G-function as well. This argument concerns the coefficients themselves after rational reduction. [Fischler and Rivoal, introduction, denominator condition](https://www.imo.universite-paris-saclay.fr/~stephane.fischler/dengfn.pdf)

The computation isolates exactly the desired branch in a rational trace and gives an arithmetic description of its pole. Neither the trace growth nor the coefficient denominators establish whether the pole \(xy\) is algebraic. No implication from one such pole to the unrestricted Schanuel inequality is claimed.

## Algebraic poles and a test of what the trace implies (Codex)

Write \(b_{jk}=(x+2\pi i j)(y+2\pi i k)\). If \(xy\) is algebraic, **every other pole is transcendental**. More generally the set of algebraic poles is either empty, the singleton \(\{xy\}\), or one conjugate pair with \(jk\ne0\).

Indeed their real and imaginary parts are \(xy-4\pi^2jk\) and \(2\pi(kx+jy)\). If two poles are algebraic, subtracting real parts gives equal index products by transcendence of \(\pi\). If their two index vectors are linearly independent, their imaginary parts give both \(\pi x\) and \(\pi y\) algebraic. But \(x/y\) is transcendental by Gelfond–Schneider: it cannot be rational by unique factorization, and \(3^{x/y}=2\). For nonzero index product the proportional index vectors with equal product agree up to simultaneous sign. A noncentral axis pole would make \(xy\) and one of \(\pi x,\pi y\) algebraic. Dividing gives \(y/\pi\) or \(x/\pi\) algebraic. This is impossible since, with the logarithm \(i\pi\) of \(-1\), the powers with exponents \(y/(i\pi)\) and \(x/(i\pi)\) are \(3\) and \(2\). Both exponents are nonreal. This also proves the assertion about the central pole. [Gelfond–Schneider theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-linforms.pdf)

There is an explicit test of whether the analytic and coefficient properties above force a transcendental first pole. Put \(c=1/2\), \(s_l=\sum_{m=1}^l2^{-m}/m\), and form rational functions
\[
 F_l(t)=(c+s_l/l-t)^{-2}+T_l(it)+T_l(-it).
\]
Their meromorphic limit is \(F(t)=(c-t)^{-2}+T(it)+T(-it)\), locally uniformly off the poles. Its unique real pole and unique nearest pole is the rational number \(c\): \(1/2<xy<1\), and \(xy-4\pi^2jk\) never vanishes. No rotated poles cancel, since \(b_{jk}=-b_{mn}\) would give \(2xy=4\pi^2(jk+mn)\). The coefficients are rational, and the same superexponential denominator subsequence survives: the indices \(m=n-1\) in the proof above are even, so the rotated terms contribute \(2i^m t_m\), and the added term has integer coefficients. Finally \(l^{-2}F_l(c)\to1/(\log 2)^2\), which is transcendental, since \(s_l\to\log 2\) and the two rotated traces stay bounded there. Thus even these properties taken together allow a rational first pole. This comparison changes the trace. It gives no counterexample to Schanuel or to transcendence of \(xy\).

## Denominators after specialization in the joint Padé norm (Codex)

This addresses the [earlier reduced-denominator question](https://github.com/ammarashary14/yonedacouldadone/pull/1#issuecomment-7221149313) for the Padé norm, a different rational function from the reciprocal trace above. Let \(R_h=P_h/Q_h\) be the diagonal logarithm approximant used there. For \(a\ne0\) in a number field \(K\) define the actual specialized product
\[
 S_{\ell,h}(a)=\prod_{v^\ell=2,\ w^\ell=3}
       \bigl(\ell^2 R_h(v)R_h(w)-a\bigr)\in K.
\]
Separate symmetry suffices. Fix \(h\) with \(R_h(2)R_h(3)\ne a\); this holds for the hypothesized \(a=xy\) because the two positive Padé values strictly underestimate their logarithms. For \(h/2<p\le h,\ p\ge5\), at each place \(\mathfrak p\mid p\) where \(a\) is a unit, there are arbitrarily large primes \(\ell\) along which, with \(v_{\mathfrak p}(p)=1\),
\[
 v_{\mathfrak p}(S_{\ell,h}(a))=-2(\ell-1)^2+O_{h,K,a,p}(\ell).
\]
One progression of primes works for all these places at each fixed order. For \(h=p\) the value is exactly \(-2\ell^2\) for **every** odd prime \(\ell\ne p\). These valuations already include cancellation between different factors.

To see this, write \(h=p+r,\ 0\le r<p\). The formula \(Q_h(X)=\sum_j\binom hj^2 X^j\) gives \(Q_h\equiv(1+X^p)Q_r\bmod p\) by expanding \((1+X)^{p+r}\) modulo \(p\) and squaring its coefficients individually. In \(U=X-1\), \(P_h(1+U)\) is the degree-\(h\) truncation of \(Q_h(1+U)\log(1+U)\). Among denominators in the logarithm up to this degree, only index \(p\) survives multiplication by \(p\) and reduction. The terms of degree at most \(r\) of \(Q_h(1+U)\) reduce to \(2Q_r(1+U)\). Hence
\[
 pP_h(X)\equiv 2(X^p-1)Q_r(X)\pmod p.
\]
Where \(Q_r(\bar v)\ne0,\ \bar v\ne\pm1\), the residue of \(pR_h(v)\) is \(2((\bar v-1)/(\bar v+1))^p\), nonzero and generating the same finite field over \(\mathbb F_p\) as \(\bar v\). None of the roots of either radical reduces to \(1\) or \(-1\), since \(\ell\) is odd and \(2,3\not\equiv\pm1\bmod p\). When \(r=0\) this proves the exact assertion on every factor.

In general choose primes \(\ell\equiv1\bmod (p-1)p^s\), with \(s\) sufficiently large, and \(\ell>p^{\max(h,[K:\mathbb Q])}\). Each radical has one root in \(\mathbb Q_p\) with residue equal to its base \(b=2,3\), by Hensel's lemma. This root can be kept as close to \(b\) as required: \(b^{\ell-1}\equiv1\bmod p^{s+1}\) and the derivative is a unit. All other roots have residue degree greater than \(\max(h,[K:\mathbb Q])\). Indeed in any smaller residue field raising to \(\ell\) is bijective, and \(b\) is already a solution there. The distinct roots remain distinct modulo \(p\). Thus on every other root the formula for \(pR_h\) applies and its residue has that same high degree.

On pairs of two such other roots the valuation of the factor is exactly \(-2\). On a pair with one root in \(\mathbb Q_p\), the valuation of its \(\ell R_h\)-value is fixed at \(v_p(R_h(b))\) by proximity. In the case where the product is a unit, its residue is a nonzero \(\mathbb F_p\)-multiple of the high-degree residue from the other root, so it cannot equal the residue of \(a\). This bounds the contribution of each of the \(2(\ell-1)\) mixed pairs independently of \(\ell\). The remaining pair approaches \(R_h(2)R_h(3)-a\) to any prescribed \(p\)-adic accuracy by increasing \(s\), including the prefactor \(\ell^2\to1\) in this sense. Its valuation stabilizes by the nonzero hypothesis. Take the least common multiple of the finitely many congruence moduli and use Dirichlet's theorem to choose the same primes for all the places.

In particular, for the denominator ideal \(\mathfrak d(S)=\{u\in\mathcal O_K:uS\in\mathcal O_K\}\), one can choose \(h\to\infty\) and then \(\ell\) sufficiently large at each order so that
\[
 [K:\mathbb Q]^{-1}\log N\mathfrak d(S_{\ell,h})\ \ge\ (1-o(1))h\ell^2 .
\]
Indeed each good prime contributes \((2\ell^2+O_h(\ell))\log p\) after averaging over its places. The prime number theorem gives \(\sum_{h/2<p\le h}\log p\sim h/2\), and the fixed exceptional primes of \(a\) eventually leave the interval. For this last statement take orders satisfying the nonzero hypothesis; in particular every order qualifies in the hypothesized logarithm-product case. [Prime distribution](https://alexkontorovich.github.io/PrimeNumberTheoremAnd/blueprint/corollaries-chapter.html)

For example, with \(h=p=5,\ a=1,\ \ell=3,7\), exact iterated resultants give reduced 5-adic valuations \(-18,-98\) respectively. The congruences prove the result for unbounded orders and division primes. In this order of limits, the positive-sheet approximation at fixed \(h\) has error of order \(\ell^{-2h}\) for the logarithm product (the first omitted Padé term has order \(2h+1\), and both errors have the same sign). Thus a denominator upper bound small enough to contradict that one-sheet error cannot hold throughout this family. The opposite order of limits and the arithmetic nature of \(xy\) remain undecided.
