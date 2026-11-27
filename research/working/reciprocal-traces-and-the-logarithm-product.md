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
