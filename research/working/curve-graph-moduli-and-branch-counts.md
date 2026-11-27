# Counting possible rank-two witnesses on an algebraic curve

Private working note. Write \(k=\overline{\mathbb Q}\), let \(C/k\) be a smooth projective irreducible curve, and choose \(X_1,X_2\in k(C)\) and \(Y_1,Y_2\in k(C)^\times\). The \(X_i\) are assumed linearly independent over \(\mathbb Q\) as functions, allowing constants. Work on the open set where these functions are regular and the \(Y_i\) are nonzero. A graph point is a complex point \(q\) satisfying \(e^{X_i(q)}=Y_i(q)\) for \(i=1,2\); we ignore the case \(X_1(q)=X_2(q)=0\).

## A single curve and a single remaining equality

Any such graph point is algebraically generic on \(C/k\). Otherwise \(q\in C(k)\), so a nonzero algebraic input has algebraic exponential, contradicting Hermite–Lindemann. Genericity now makes \(X_1(q),X_2(q)\) rationally independent, and their graph lies in a field of transcendence degree one. Conversely, any rank-two failure supplies these functions on the smooth projective model of the joint field, with the given generic evaluation. Excluding graph points on all such curves is equivalent to rank-two Schanuel.

If a nonzero solution exists, neither input value is zero, by genericity and the independence assumption. Every root with \(X_1(q)\ne0\) of the first equation alone is generic. Such a root is simple. Indeed the rational differential \(\omega_1=dX_1-dY_1/Y_1\) would otherwise vanish at the generic point and thus identically. Residues of an exact differential are zero, whence \(Y_1\) has trivial divisor; \(Y_1\) and then \(X_1\) are constants. Hermite–Lindemann excludes a nonzero solution in that case. Thus one may isolate roots of the first analytic equation and then test the second at one specified root. On algebraic charts the equations and derivatives are computable, and certified simple roots are enumerable by local contraction on rational boxes. The second equality requires an exact arithmetic decision. Numerical precision alone cannot certify it.

## Finitely many candidates off the imaginary axis

If at least one nonzero graph point exists, the ratio \(T=\omega_2/\omega_1\in k(C)\) is nonconstant. The preceding argument applies to \(\omega_2\) as well. Suppose \(T=\lambda\in k^\times\). Taking residues gives \(\operatorname{ord}_pY_2=\lambda\operatorname{ord}_pY_1\) at every point. If one output function is nonconstant, both must be nonconstant and \(\lambda=a/b\) is rational. On the complete curve \(Y_2^b/Y_1^a\) is then constant, as is \(bX_2-aX_1\) by the differential identity. At the graph point the exponential of the latter algebraic constant is algebraic, so the constant is zero. This violates rational independence. If both outputs are constant, \(X_2-\lambda X_1\in k\). At a nonzero graph point the inputs are rationally independent logarithms of algebraic numbers, so Baker's inhomogeneous independence of \(1,X_1(q),X_2(q)\) over \(k\) excludes that equation.

Consider the real definable set
\[
S=\{q:\operatorname{Re}X_i(q)=\log|Y_i(q)|,\ i=1,2\}.
\]
It is definable in the o-minimal real exponential field. Suppose it has a nonconstant smooth real arc. Discard the finite zeros of \(\omega_1\) and finitely many poles and ramification points. Both \(\omega_i\) take purely imaginary values on a real tangent vector to the arc, so \(T(q)\) is real there. Let \(\bar C\) be the variety with conjugate coefficients. The arc \(q\mapsto(q,\bar q)\) is contained in the algebraic curve in \(C\times\bar C\) given by \(T(q)=\bar T(\bar q)\). This fiber product is one-dimensional because \(T\) is a nonconstant rational function on a curve. On the normalization of an irreducible \(k\)-component containing a subarc, put
\[
U_i=X_i(q)+\bar X_i(\bar q),\qquad V_i=Y_i(q)\bar Y_i(\bar q).
\]
On the subarc \(U_i=\log V_i\). The rational differential \(dU_i-dV_i/V_i\) vanishes on its nonzero real tangents, hence vanishes identically on the component. Indeed a holomorphic one-form on a complex curve is zero at a point if it kills any nonzero real tangent there. Residues on the completion show \(V_i\in k^\times\) and then \(U_i\in k\). Since \(e^{U_i}=V_i\) on the arc, Hermite–Lindemann gives \(U_i=0,V_i=1\). In particular this subarc consists of points with \(X_1,X_2\) purely imaginary and \(|Y_1|=|Y_2|=1\).

If the subset of \(S\) where some \(X_i\) has nonzero real part were infinite, o-minimal cell decomposition would give a smooth arc entirely in that subset, contradicting the subarc result. Thus all graph points off the simultaneous imaginary locus form a finite set. No effective upper bound or exclusion of an individual point follows from this finiteness argument.

## Subpolynomial counting when an output varies

Suppose some \(Y_i\) is nonconstant and a nonzero graph point exists. The local analytic functions \(g_i=X_i-\log Y_i\) are algebraically independent over \(\mathbb C\) as germs. In fact, if polynomially related, their analytic image is Zariski dense in an irreducible plane curve, since \(dg_1=\omega_1\ne0\). Continuation around a point with at least one nonzero output valuation adds a nonzero vector in \(2\pi i\mathbb Z^2\) to the pair. The same relation still holds, so the plane curve is invariant under translation by that vector. Iteration makes the curve contain a line, and hence be a line. That would give a constant differential ratio, already excluded.

On the simultaneous imaginary/unit locus take the arguments of the \(Y_i\) in finitely many bounded branch charts. The images in the real plane under
\[
q\longmapsto \left(\frac{\operatorname{Im}X_i(q)-\arg Y_i(q)}{2\pi}\right)_{i=1,2}
\]
are definable in \(\mathbb R_{\mathrm{an},\exp}\). Their domains have real dimension at most one, since \(\omega_1\ne0\) precludes an open modulus set. Their fibers are uniformly finite: a positive-dimensional fiber would contain a real arc on which \(g_1\) is constant, forcing \(\omega_1=0\), and o-minimality gives uniformity. These planar images contain no positive-dimensional semialgebraic arc. Such an arc would obey a nonzero real polynomial; on a subarc of its inverse image on a single branch, the holomorphic functions \(g_i\) would satisfy a polynomial relation, contradicting their independence just proved. The same argument permits a constant \(Y_i\), for which a fixed branch suffices.

The integer lattice points in these images are exactly the phase matches. For \(\max_i|X_i(q)|\le H\), both integer coordinates have absolute value \(O(1+H)\). By the Pila–Wilkie counting theorem, the number of graph points with these bounds, including the finite complement of the imaginary locus, is \(O_{C,X,Y,\epsilon}((1+H)^\epsilon)\) for every \(\epsilon>0\). This bounds growth with height for a fixed curve. A single graph point would already violate rank-two Schanuel. [Pila and Wilkie, The rational points of a definable set](https://people.maths.ox.ac.uk/pila/PilaWilkie.pdf)

## A degree bound when both outputs are constant

An elementary statement applies to any irreducible nonlinear \(F\in k[Z_1,Z_2]\) of degree \(d\), any \(b=(b_1,b_2)\in\mathbb C^2\), and any transcendental \(\tau\). At most \(d(d-1)\) rational pairs \(h\in\mathbb Q^2\) satisfy \(F(b+\tau h)=0\).

To prove it, form \(P(H)=\tau^{-d}F(b+\tau H)\). Its homogeneous part of degree \(d\) is the top part of \(F\) and is therefore fixed by every automorphism of \(\mathbb C/k\). Choose one such automorphism \(\sigma\) carrying \(\tau\) to \(2\tau\), by extending an isomorphism of rational function fields on a transcendence basis to an algebraic closure. If \(\sigma P=P\), the affine curve \(F=0\) is invariant under \(z\mapsto2z+\sigma(b)-2b\), a homothety with dilation 2. Iterating it at any point on the curve different from its center yields infinitely many points on a line. Irreducibility forces the curve to be that line, a contradiction. Now every rational zero of \(P\) also vanishes on \(P-\sigma P\), a nonzero polynomial of degree at most \(d-1\). The two have no common component since \(P\) is irreducible over \(\mathbb C\). Bézout proves the bound.

For constant outputs fix \(b_i\) to be their logarithms and take \(\tau=2\pi i\). Each graph point maps to a point of the branch lattice \(b+\tau\mathbb Z^2\). If the projective image of the input pair is a curve, meaning the closure of its affine image in the projective plane, the affine equation is irreducible over \(k\). In the nonlinear case of degree \(d\), at most \(d(d-1)\) input pairs can occur. Each has finitely many preimages on \(C\). If the input pair is constrained to a line (or constant), Baker's inhomogeneous theorem excludes a nonzero graph point with rationally independent inputs. This counts branches satisfying one fixed algebraic relation; the possibility that different branches satisfy different relations is left open.
