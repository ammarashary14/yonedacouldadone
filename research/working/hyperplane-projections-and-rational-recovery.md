# Birational recovery from a rational hyperplane of inputs

Let \(k=\overline{\mathbb Q}\). Suppose \(Z\) is the \(k\)-locus of the ordinary graph point \((x_1,\ldots,x_n,y_1,\ldots,y_n)\), \(y_i=e^{x_i}\), for rationally independent \(x_i\), where \(n\ge2\). Suppose each of the following three fields has transcendence degree \(n-1\):
\[
 k(x,y),\qquad k(x),\qquad k(y).
\]
After multiplying all the inputs by a common positive integer, one can choose a unimodular integral basis \(u_1,\ldots,u_n\) of the rescaled input lattice such that
\[
 k(u_1,\ldots,u_n,e^{u_1},\ldots,e^{u_n})
 =
 k(u_1,\ldots,u_{n-1},e^{u_1},\ldots,e^{u_{n-1}}).
\]
This is equality of finitely generated fields before algebraic closure. In particular both missing coordinates are rational functions of the retained ones. The common rescaling leaves the rational input space unchanged.

For \(n=2\), this applies to **every** hypothetical violation having a transcendental output. The joint degree must be one by rank-one Schanuel. The output field then has degree one, and if both inputs were algebraic the Lindemann–Weierstrass theorem would give independence of the two exponentials. Hence the input field also has degree one. Excluding the remaining mixed rank-two cases suffices in the following concrete form: a nonzero number \(u\), with \(u,e^u\) on a \(k\)-algebraic curve, and some \(v\notin\mathbb Q u\) with *both* \(v\) and \(e^v\) rational functions of \(u,e^u\). Conversely such data are a rank-two counterexample. The all-algebraic-output case remains separate. The rational functions need not be rational in \(u\) alone.

## Proof of the projection theorem

The argument works for any irreducible \(d=n-1\) dimensional \(k\)-variety \(Z\subset \mathbb G_a^n\times\mathbb G_m^n\) whose two coordinate projections have dimension \(d\). Write \(A\) for the closure of the additive image in affine space and \(Y\) for the closure of the multiplicative image in the torus. Both projections from \(Z\) are generically finite. Put
\[
 E_Z=\{\lambda\in(k^\times)^n:(x,y)\longmapsto(x,\lambda y)\ \text{preserves }Z\}.
\]
This group is finite because it acts faithfully, indeed freely on points, on a nonempty generic finite additive fiber over \(k\).

For a primitive integral vector \(v\) let \(\pi_v\) take the additive linear forms and multiplicative characters indexed by an integral basis of \(\{a\in\mathbb Z^n:a\cdot v=0\}\). Equality of two images means
\[
 x'-x\in k v,\qquad y'_j/y_j=t^{v_j}\quad(1\le j\le n)
\]
for a common \(t\in k^\times\), with the same statement over function fields. Since \(v\) is primitive, \(t=\prod_j(y'_j/y_j)^{b_j}\) for any integral \(b\) with \(b\cdot v=1\).

Let \(T_v=\{(t^{v_j})_j:t\in k^\times\}\). We show there are arbitrarily large choices of primitive \(v\) with
\[
 [k(Z):k(\pi_vZ)]=|E_Z\cap T_v|.
\]

**Choosing directions.** The irreducible hypersurface \(Y\) is defined by an irreducible Laurent polynomial with at least two monomials. Translations preserving \(Y\) scale that polynomial by a constant, since its finite exponent support cannot be invariant under a nonzero lattice translation. The difference of two distinct exponents therefore gives a character trivial on every such translation. Write that difference as \(h w\), with \(h\ge1\) and \(w\in\mathbb Z^n\) primitive. We choose integral \(v\) on \(w\cdot v=1\), so primitivity of \(v\) is automatic. Insist that the leading homogeneous form of an equation of \(A\) is nonzero at \(v\). The linear projection of \(A\) along \(v\) is then generically finite, as the equation along a line parallel to \(v\) has a nonzero leading coefficient. We may impose finitely many additional exclusions of projective directions and an arbitrary lower bound on \(\max_j|v_j|\). The integer points on \(w\cdot v=1\) are Zariski dense on that affine hyperplane; their directions are projectively dense. These requirements can be met simultaneously.

**The bounded-degree step.** Put \(B=\deg\overline{Z\times Z}\) in the ordinary affine embedding using the coordinates of the two points, followed by projective closure. Consider an irreducible correspondence of points \(P,Q\in Z\) having equal \(\pi_v\)-images, dominant on both factors. Its dimension is \(d\) by generic finiteness of the additive projected map. It is therefore a component, over the generic open, of the larger relation \(x(Q)-x(P)\in k v\), because the latter relation is also generically finite over either factor. That larger relation is cut on \(Z\times Z\) by linear equations. Each such component has degree at most \(B\). For the degree bound, intersect successively with the projective linear equations: a component contained in the next hyperplane persists, and otherwise the sum of degrees of its new components is at most its previous degree. Discarding any components at infinity preserves the bound.

If the rational function \(t\) on such a correspondence \(D\) is nonconstant, cut by general affine hyperplanes to a curve where it remains nonconstant and whose projective degree is at most \(B\). One justification is to first take a general level set of \(t\) and to cut it properly at a smooth ordinary point by \(\dim D-1\) hyperplanes. A resulting curve component through a transversal intersection is not contained in that level set. On its normalization each rational function \(y'_j/y_j\) has degree at most \(B\), since its fibers come from hyperplane sections, away from possible base points. But as a power of \(t\) its degree equals \(|v_j|\deg t\) for every \(v_j\ne0\). Taking \(\max_j|v_j|>B\) rules this out.

Thus \(t\) is constant on \(D\), and \(\lambda=(t^{v_j})\) translates \(Y\) to itself because \(D\) dominates both copies of \(Z\). Consequently \(t^h=\lambda^{h w}=1\). All possible \(\lambda\) lie in the fixed finite set \(\mu_h^n\), independent of \(v\).

**The finite list of correspondences.** For each \(\lambda\in\mu_h^n\), list the components dominating \(Z\) on both factors in the relation \(y(Q)=\lambda y(P)\). Each has dimension \(d\) by generic finiteness of the output projection. Hence our correspondence \(D\) must be one of these finitely many components. On any one with \(x(Q)-x(P)\) not identically zero there is at most one projective direction to which the difference is identically parallel. Exclude these directions in choosing \(v\). On every remaining correspondence the two additive coordinates agree identically, so it is exactly the graph of a translation by an element of \(E_Z\cap T_v\). Conversely each such translation supplies a correspondence and a distinct point in the generic fiber. The stated degree formula follows, using separability.

**Common rescaling.** The map \(Z\to Z_M\) given by \((x,y)\mapsto(Mx,y^M)\) sends \(E_Z\) onto \(E_{Z_M}\). To see surjectivity, lift any translation of \(Z_M\) through the coordinatewise power map on the torus. The lifted translate of \(Z\) must be an irreducible component of the full inverse image of \(Z_M\). That inverse image is the union of the translates of \(Z\) by \(\mu_M^n\): the map is finite, onto the closed image, and two points with the same image differ by such a translate. So the lift can be adjusted by \(\mu_M^n\) to preserve \(Z\) itself. Taking \(M\) equal to the exponent of \(E_Z\) gives \(E_{Z_M}=\{1\}\). Apply the degree formula to \(Z_M\) and extend an integral basis of \(v^\perp\) to a unimodular basis of the full lattice. The projection is birational, proving the field equality.

This geometric reduction does not preclude even one common exponential point on the curve. Pure-logarithm failures and the high-rank cases where either coordinate image has smaller dimension are unaffected.

## A one-variable criterion with no algebraic branch choices in the mixed rank-two case

Equivalently, a rank-two failure with a transcendental output exists if and only if there are an irreducible plane polynomial \(P(T,Y)\in k[T,Y]\), rational functions \(R,S\in k(T,Y)\) defined generically on \(P=0\), and a nonzero complex \(u\), such that
\[
 P(u,e^u)=0,\qquad
 \exp(R(u,e^u))=S(u,e^u),\qquad
 R/T\notin\mathbb Q\text{ in }k(P=0),
\]
where \(e^u\) or \(S(u,e^u)\) is transcendental. For the latter condition it suffices to check that \(Y\) or \(S\) is nonconstant in the function field of the curve. In fact \((u,e^u)\) is generic on \(P=0\): if the point were algebraic, Hermite–Lindemann would give \(u=0\). It follows that rational independence and transcendence of an output are structural tests in the explicit function field. Necessity is the birational theorem and sufficiency follows from the degree-one graph field.

Each candidate \(u\ne0\) is a simple zero of \(P(T,e^T)\). The curve is smooth at its generic point. If the zero were multiple then \(P\) would divide \(\partial_TP+Y\partial_YP\) by genericity. The latter polynomial has total degree at most \(\deg P\), giving \(\partial_T P+Y\partial_Y P=cP\) for a constant \(c\), including the case \(c=0\). Writing \(P=\sum p_j(T)Y^j\) gives \(p'_j=(c-j)p_j\), which only permits a single nonzero \(p_j\), constant. The resulting monomial has no zero with \(Y=e^u\). Thus candidate roots can be isolated and approximated in the complex plane, and the remaining numerical test is one exact equality between elementary functions at a specified simple zero. There is no passage to an algebraic cover or choice of local logarithmic branches in this test. Dismissing it in full would, among other things, prove the algebraic independence of \(e,\pi\): if they were dependent take \(u=1+i\pi,\ R=1,\ S=-Y\) and the algebraic curve of \((u,-e)\). Both displayed identities then hold, with \(R/T\notin\mathbb Q\) in its function field.
