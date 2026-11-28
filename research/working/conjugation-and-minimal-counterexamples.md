# What complex conjugation forces on a potential counterexample

Private proof attempt, Codex. Fix \(k=\overline{\mathbb Q}\subset\mathbb C\). For a finite-dimensional rational space \(W\subset\mathbb C\), set
\[
F(W)=\operatorname{acl}_{\mathbb C}k(W,\exp W),\qquad
d(W)=\operatorname{td}_kF(W)-\dim_{\mathbb Q}W.
\]
A basis suffices to generate the field up to algebraic closure, since rational powers introduce only radical extensions. The unrestricted assertion is \(d(W)\ge0\) for all \(W\).

## Retaining a violation upon conjugation

For finite-dimensional spaces \(W,V\), one has \(F(W+V)=\operatorname{acl}_{\mathbb C}(F(W)F(V))\) and \(F(W\cap V)\subset F(W)\cap F(V)\). Subadditivity of transcendence degree over the intersection, together with the dimension formula on rational spaces, gives
\[
d(W+V)+d(W\cap V)\le d(W)+d(V).
\]
An inclusion-minimal violation \(W\) of rank \(n\) has \(d(W)=-1\). Indeed, each rational hyperplane \(H\subset W\) has graph degree at least \(n-1\), and \(W\) has degree at most \(n-1\). In particular \(F(H)=F(W)\).

If \(W\ne\overline W\), then \(W\cap\overline W\) has nonnegative defect, and
\[
d(W+\overline W)\le-2-d(W\cap\overline W)\le-2.
\]
The sum is conjugation-stable. Every conjugation-stable rational vector space splits into real and purely imaginary eigenspaces. Unrestricted Schanuel is therefore equivalent to verifying it on spaces admitting bases consisting of real and purely imaginary entries together. Such spaces can be tested wholly with real coordinates: replace an imaginary input \(iy\) by the real coordinate \(y\), and its exponential by \((\cos y,\sin y)\), using \(e^{-iy}=1/e^{iy}\). This preserves graph degree over \(k\).

## A dimension estimate for the real and imaginary projections

Let \(C\subset G=\mathbb G_a^n\times\mathbb G_m^n\) be the algebraic locus over \(k\) of \((z_j,e^{z_j})_{j=1}^n\), for a rationally independent list. It cannot be contained in a \(k\)-defined coset of dimension less than \(n\). To prove this, take the connected subgroup underlying the coset (or its relevant component). A connected algebraic subgroup here splits as a vector subspace of dimension \(a\) times a subtorus of dimension \(b\). This follows, for instance, by taking the semisimple and unipotent parts of each element. A coset of the subtorus gives \(n-b\) independent integral multiplicative relations whose constants belong to \(k^\times\). The corresponding integral combinations \(L_1,\ldots,L_{n-b}\) of the \(z_j\) are rationally independent logarithms of algebraic numbers. They lie on the affine image, under the same integral matrix, of the additive \(a\)-plane. If \(a<n-b\), the affine image lies on a \(k\)-hyperplane. This contradicts Baker's linear independence of \(1,L_1,\ldots,L_{n-b}\) over \(k\). Thus \(a+b\ge n\).

If \(X,Y\) are closed irreducible varieties of the same positive dimension \(h\) inside a commutative algebraic group, the closure of \(XY\) can have dimension \(h\) only when both varieties are cosets of the same connected subgroup. Indeed every translate \(Xy\) must equal the closure, so \(\operatorname{Stab}(X)\) contains a translate of \(Y\) and has dimension at least \(h\). An orbit of its identity component lies in \(X\), forcing equality and making \(X\) a coset. Then \(Y\) is also a coset. This applies to \(Y^{-1}\) as well.

Let \(W\) be a minimal rank-\(n\) violation, and suppose \(F(W)\) and \(\overline{F(W)}\) are algebraically independent over \(k\), in the sense that their compositum has degree \(2(n-1)\). Then \(W\cap\overline W=0\): a nonzero common \(z\) would have \(z,e^z\in k\), contrary to Hermite–Lindemann. The two rational spaces
\[
W_+=\{w+\bar w:w\in W\},\qquad W_-=\{w-\bar w:w\in W\}
\]
therefore each have rank \(n\). The graph points for a basis and its conjugate are product-generic in \(C\times\bar C\) by independence. Consequently their sign projections have algebraic loci the closures of \(C\bar C\) and \(C(\bar C)^{-1}\) under the group law of \(G\). Since \(C\) has dimension \(n-1\) and cannot be a coset of that dimension, each product closure has dimension at least \(n\). Both real and purely imaginary projected spaces satisfy their respective Schanuel inequality. Their union spans a rational space of rank \(2n\) and graph degree \(2n-2\). This identifies a type of joint dependence that neither separate projected bound would exclude.

## An exact rank-two dichotomy

Suppose a rank-two violation exists and let \(F=F(W)\). The field has transcendence degree one, since rank one is unconditional. If \(F=\bar F\), consider \(X(F)=\{z\in F:\exp z\in F\}\). This is a conjugation-stable rational space and contains \(W\). Any two independent conjugation eigenvectors in it give a rank-two violation with real and/or purely imaginary inputs. If both real-only and imaginary-only rank-two Schanuel hold, the two eigenspaces of \(X(F)\) have dimension at most one each. Thus \(W=X(F)\) is exactly a real line plus an imaginary line. Either rank-one graph generates \(F\) up to algebraic closure.

If \(F\ne\bar F\), these two algebraically closed degree-one fields are algebraically independent over \(k\). Otherwise their compositum would have degree one and its algebraic closure would be each of them. The preceding projection estimate now forces both degree bounds to be exactly two, since the compositum has degree two. Consequently
\[
F(W_+)=F(W_-)=F(W+\bar W).
\]
Both projections satisfy rank-two Schanuel, yet each would generate the whole complex rank-four graph field up to algebraic closure. This expresses a necessary condition on an asymmetric rank-two violation. It neither produces such a field nor excludes it.

The transcendence input used here is the inhomogeneous logarithmic independence theorem of Baker together with rank-one Hermite–Lindemann. The coset and projection arguments are algebraic. The mixed real–imaginary inequality remains open in this argument.

### The asymmetric case seen from one input

There is a stronger conclusion for every \(0\ne w\in W\) for which both \(w\) and \(e^w\) are transcendental. Rank-one Schanuel and \(\operatorname{td}_k F=1\) imply \(F(\mathbb Qw)=F\). The locus \(C_w\) of \((w,e^w)\) in the *individual* group \(\mathbb G_a\times\mathbb G_m\) is a curve. Both its coordinate projections are nonconstant, so it is not a coset of a connected one-dimensional subgroup; the only such subgroups are the two factors. If \(F\ne\bar F\), the graph of \(w\) and its conjugate are product-generic in \(C_w\times\overline{C_w}\). The product closures for each sign must now have dimension two and equal the entire two-dimensional group. Thus
\[
F(\mathbb Q(w+\bar w))=F(\mathbb Q(w-\bar w))=F(W+\bar W).
\]
In particular \(\operatorname{Re}w\) and \(e^{\operatorname{Re}w}\) are algebraically independent. So are \(\operatorname{Im}w\) and \(\cos(\operatorname{Im}w)\): setting \(t=e^{i\operatorname{Im}w}\), its square is the exponential of \(w-\bar w\), and \(t\) is algebraic over \(k(\cos(\operatorname{Im}w))\) by \(t+t^{-1}=2\cos(\operatorname{Im}w)\).

Except when every input in \(W\) exponentiates to an algebraic number, this conclusion covers \(W\) outside at most two rational lines. The inputs with algebraic outputs form a proper rational subspace. The algebraic inputs also form a proper subspace, since any two rationally independent algebraic inputs have algebraically independent exponentials by Lindemann–Weierstrass. The remaining inputs meet both transcendence conditions. All implications in this section assume the asymmetric counterexample exists.
