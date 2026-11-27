# A real simple-root test for the unrestricted complex conjecture

Write \(J=(1/4,1/2)\) and \(G(x)=(x_j,a_j,b_j)_{j=1}^n\), with \(a_j=e^{x_j}\), \(b_j=\tan(x_j/2)\). We show that a failure of complex Schanuel is equivalent to the existence of the finite data and numerical conditions below.

* An integer \(n\ge1\) and \(n+1\) polynomials \(P_1,\dots,P_{n+1}\in\mathbb Q[X_1,\ldots,X_{3n}]\).
* A simple zero \(x\in J^n\) of the square system \(P_j(G(x))=0\), \(1\le j\le n\).
* The value \(P_{n+1}(G(x))\) vanishes, the \(n+1\) ambient polynomial gradients at \(G(x)\) are linearly independent, and the coordinates of \(x\) are rationally linearly independent.

Here simple means that the real \(n\times n\) Jacobian of the square system has nonzero determinant. Every such zero is computable once a sufficiently small rational isolating box is specified. Exact equality for the last polynomial remains essential.

## Reduction to this short interval

For a finite rational input space \(U\subset\mathbb C\), let \(d(U)=\operatorname{trdeg}_{\mathbb Q}\mathbb Q(U,\exp U)-\dim_{\mathbb Q}U\). Rational powers do not affect these transcendence degrees. Transcendence degree and rational dimension give the submodularity inequality \(d(U+\bar U)+d(U\cap\bar U)\le 2d(U)\). If \(U\) is an inclusion-minimal failure and is not already conjugation invariant, its intersection satisfies the conjecture. Thus \(U+\bar U\) is a failure. Write the resulting conjugation-invariant space \(R+iI\) for real rational spaces \(R,I\). Enlarge it to \(T+iT\), \(T=R+I\). All added inputs already belong to the algebraic closure of the old field, and each new basis direction adds at most one exponential transcendence degree. Hence the paired space still fails. Conversely failure on \(T+iT\) is itself a complex failure. Scale each real basis element by a signed nonzero rational to put it in \(J\). Since \(e^{ix_j}=(1+i b_j)/(1-i b_j)\), its paired graph degree equals \(\operatorname{trdeg}_{\mathbb Q}\mathbb Q(G(x))\). A paired failure is exactly this degree being less than \(2n\).

## Why a minimal paired failure has an invertible real Jacobian

Choose a paired failure of least real dimension \(n\) and put \(F=k_{\mathrm r}(G(x))\subset\mathbb R\) with \(k_{\mathrm r}\) the real algebraic numbers. Let \(d=\operatorname{trdeg}F<2n\). The algebraic locus of \(G(x)\) over \(\mathbb Q\) is smooth there: the generic point lies in its smooth locus in characteristic zero. Its codimension is \(3n-d\ge n+1\).

The tangent to the analytic graph has components \((v_j,a_jv_j,(1+b_j^2)v_j/2)\). If it had a nontrivial intersection with the algebraic tangent, the two tangent spaces, defined by linear equations over \(F\), would have a common nonzero vector over \(F\). This gives a nonzero derivation \(D:F\to F\) over \(k_{\mathrm r}\). Indeed the assigned values on the coordinates annihilate every relation over \(\mathbb Q\), extend by the quotient rule, and extend uniquely through the separable algebraic adjunction of real algebraic constants. They satisfy
\[
Da_j=a_jDx_j,\qquad Db_j=(1+b_j^2)Dx_j/2.
\]
Extend \(D\) to \(F(i)\), put \(C=\ker D\) there, and \(z_j=(1+i b_j)/(1-i b_j)\). Then \(Dz_j/z_j=iDx_j\).

Let \(H=\{h\in\mathbb Q^n:D(h\cdot x)=0\}\) of dimension \(r<n\), using that some \(Dx_j\ne0\). Choose an integral basis over \(\mathbb Q\) of \(H\) and complete it to a rational basis by integral vectors. For each of the first \(r\) combinations \(y=h\cdot x\), both \(e^y=\prod a_j^{h_j}\) and \(e^{iy}=\prod z_j^{h_j}\) belong to \(C\). Minimality gives \(\operatorname{trdeg}_{\mathbb Q}C\ge2r\), by applying the paired inequality to these independent real combinations, then rescaling if necessary. Write \(g_1,\ldots,g_{n-r}\) for the complementary combinations. Their images and those of \(ig_1,\ldots,ig_{n-r}\) are rationally independent modulo \(C\). Apply \(D\) to a proposed dependence and separate real and imaginary parts; either resulting rational coefficient combination belongs to \(H\), proving its coefficients zero. The corresponding integral products of the \(a_j,z_j\) solve the required exponential differential equations. Ax's differential theorem gives
\[
\operatorname{trdeg}_{C}F(i)\ \ge\ 2(n-r)+1.
\]
This would imply \(d\ge2n+1\). Thus the tangent intersection is zero. The proof would also exclude a tangent at equality \(d=2n\) if all proper paired subspaces satisfy their bounds. [Marker, notes on Ax's theorem](https://homepages.math.uic.edu/~marker/msri/ax.pdf)

Rational defining polynomials of the actual locus span its conormal space there. Their restrictions to the analytic graph therefore have rank \(n\). Pick \(n\) with independent restrictions. Their ambient gradients are independent, and the codimension bound provides one further defining polynomial with independent ambient gradient. This gives the asserted witness. Conversely the \(n+1\) independent ambient gradients at a common zero imply that its algebraic locus has dimension at most \(2n-1\) by the Jacobian criterion. Rational independence of \(x\) then gives an actual failure for the ordinary complex inputs \(x_1,ix_1,\dots,x_n,ix_n\).

All analytic evaluations and derivatives in the square system on compact subboxes of \(J\) are computable using ordinary real interval arithmetic. The inverse function theorem permits a rational-box contraction certificate near a simple zero (use a rational approximation to its inverse Jacobian as preconditioner). On enumerating boxes, these certificates allow arbitrarily precise computation of every such root. This gives no decision procedure for exact vanishing of the final residual. Even in the short interval, real inputs spanning \(1,\pi\) lead to the paired field \(\mathbb Q(\pi,e,e^\pi,e^i)\) up to algebraic extension; the paired bound would imply algebraic independence of \(e,\pi\). Kirby's results already put essential counterexamples in exponential algebraic closure. This formulation spells out the rational equations for this particular bounded real graph. [Kirby, *Exponential algebraicity in exponential fields*](https://doi.org/10.1112/blms/bdq044)
