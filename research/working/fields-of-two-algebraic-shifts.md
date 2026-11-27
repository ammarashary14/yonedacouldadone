# What can be recovered from two algebraic shifts of an exponential tuple?

Codex. Let $k=\overline{\mathbb Q}\subset\mathbb C$, let $z=(z_1,\ldots,z_n)$ be any complex tuple, and write $y=\exp z$ coordinatewise. This tests descent from shifted ordinary graph points to a possible counterexample. The first result uses a fixed explicit shift for every starting tuple. The second computes the intersection of two shifted fields when the shift exponentials are independent of the starting field. Even trivial intersection allows arbitrarily many genuine joint relations on ordinary exponential graphs.

## A fixed shift has a finite rank-loss budget

Fix $\mathbb Q$-linearly independent algebraic numbers $\alpha_1,\dots,\alpha_n$ and put $\eta=\exp\alpha$. For rational $m$ let $Y_m=\exp(z+m\alpha)$. Then
\[
 \sum_{m\in\mathbb Q}\big(n-\operatorname{trdeg}_k k(Y_m)\big)\le n.
\]
In particular at most $n$ rational slopes fail to have algebraically independent outputs. The same single shift works for every starting tuple, for example $\alpha_i=2^{(i-1)/n}$ for $1\le i\le n$. The exceptional slopes can depend on the tuple.

Use ordinary Kähler differentials over $k$ in a field containing the coordinates, or in $\mathbb C$. The $n$ differentials $d\eta_i/\eta_i$ are independent by Lindemann–Weierstrass and the characteristic-zero differential criterion. Indeed the monomials in the $\eta_i$ are exponentials of distinct algebraic numbers. At rational slope $m$, clearing its denominator in the exponential identity gives
\[
 dY_{m,i}/Y_{m,i}=dy_i/y_i+m\,d\eta_i/\eta_i .
\]
These are identities of algebraic differentials of rational powers. No differentiation rule for the numerical exponential has been assumed. Choose $n$ linear functionals on the finite-dimensional span of the displayed forms so that the leading matrix on $d\eta_i/\eta_i$ is invertible. The determinant of the resulting square pencil has degree $n$. If the true rank drops by $a$ at a rational $m$, the specialized matrix has nullity at least $a$. Constant changes of basis make at least $a$ columns vanish there, so its determinant has a root of multiplicity at least $a$. Summing proves the bound. It is sharp for output ranks. Given rational $m_1,\ldots,m_n$, take $z_i=-m_i\alpha_i$. At each slope the nonzero $(m-m_i)\alpha_i$ remain independent algebraic numbers. The rank loss equals the multiplicity of that slope in the list.

There is a version for the actual graph-degree threshold. Write $H=\operatorname{acl}_{\mathbb C}k(z)$, $t=\operatorname{trdeg}_k H$, $q=n-t$. Since $k(z+m\alpha)=k(z)$, the same proof gives
\[
 \sum_{m\in\mathbb Q}
 \max(0,n-\operatorname{trdeg}_k k(z+m\alpha,Y_m))\ \le\ n-t.
\]
Over $H$ the leading forms have rank at least $q$ by the tower formula. Select $q$ of them and $q$ functionals giving an invertible leading minor. The same multiplicity argument applies to defects from rank $q$. For $q=0$ the bound is immediate. This is a lower bound for almost every translate even when no information is available at the specified slope zero.

## All algebraic information common to two shifted fields

Now choose algebraic $\alpha_i$ with $\eta_i$ algebraically independent over $H(y)$. Such choices exist by successive selection from the exponentials of an infinite rationally independent set of algebraic numbers, since $H(y)$ has finite transcendence degree. This choice may depend on $z$. For each rational $m\ne0$ let $E_m=\operatorname{acl}_{\mathbb C} H(Y_m)$ and define the saturated character lattice
\[
 L=\{a\in\mathbb Z^n:y^a\in H\}.
\]
For any distinct nonzero rational $m,j$,
\[
 E_m\cap E_j=\operatorname{acl}_{\mathbb C}H(\eta^a:a\in L),\qquad
 \operatorname{acl}_{\mathbb C}(E_m E_j)=\operatorname{acl}_{\mathbb C}H(y,\eta).
\]
Thus the intersection already stabilizes with two slopes. The second identity follows by dividing the two shifted outputs coordinatewise and taking algebraic roots. The inclusion from right to left in the first identity follows from $Y_m^a=y^a(\eta^a)^m$ (with the specified exponential branch or after clearing powers).

For the reverse inclusion, put $U=Y_m$. The tuple $U$ is torus-generic over $H(y)$, and $E_j$ is the algebraic closure of $H(U_i/y_i^{\,1-m/j}:1\le i\le n)$, using chosen rational powers. Replace $y$ temporarily by the nonzero coordinate power $y'=y^{1-m/j}$. Its character lattice is still $L$. Set $W=U/y'$. Both $U$ and $W$ are each generic over $H(y')$.

Let $b$ belong to the intersection. In $H(U)^{\rm alg}$ write its logarithmic gradient as $g_i=U_i\,\partial b/\partial U_i$, using unique extensions of the partial derivatives in characteristic zero. Every $H$-derivation of $H(y')$ extends holding $W$ fixed, by independence, and then annihilates $b\in H(W)^{\rm alg}$. Since $U=Wy'$, the chain rule gives
\[
 \sum_i g_i\,D(y'_i)/y'_i=0.
\]
This says $g$ annihilates the logarithmic tangent space at the generic point of the irreducible $H$-locus $V$ of $y'$. It also annihilates the span of the logarithmic tangent spaces at its smooth $H$-points. Indeed $H(U)^{\rm alg}$ and $H(y')$ are linearly disjoint over the algebraically closed field $H$, by independence of $U$ over $H(y')$. Expand the finitely many $g_i$ in an $H$-basis of their span. Each resulting constant row annihilates the generic tangent by the displayed equation. The corresponding regular logarithmic one-form then vanishes on the smooth locus, by generic vanishing.

This span of translated tangent spaces equals the Lie algebra of the smallest subtorus $T$ whose coset contains $V$. To see this, translate $V$ by the inverse of one $H$-point of $V$. The closures of the products of $a$ copies of $V V^{-1}$ are nested, irreducible and eventually equal by dimension. Their stable value is the connected subgroup $T$. One such product map is dominant onto $T$, hence has surjective differential at a general smooth source point in characteristic zero. The differential of multiplication adds logarithmic tangent vectors and inversion negates them. Conversely every logarithmic tangent of $V$ already lies in $\operatorname{Lie}T$. The characters trivial on $T$ are exactly $L$, since these are precisely the characters constant on $V$.

Use a unimodular character basis adapted to the saturated lattice $L$. In these coordinates annihilation of $\operatorname{Lie}T$ means that every partial derivative of $b$ in the remaining torus coordinates vanishes. Characteristic zero now gives $b\in\operatorname{acl}_{\mathbb C}H(U^a:a\in L)$ by the relative differential criterion. For $a\in L$ the latter generators give the same algebraic closure as $\eta^a$, proving the claim. Standard background on split tori and their characters is in [Milne, Algebraic Groups](https://www.jmilne.org/math/Books/iAG2022.pdf).

Write $u=\operatorname{trdeg}_H H(y)$ and $s=n-\operatorname{rank}L=\dim T$. Each shifted field has degree of transcendence $n$ over $H$, their joint field has degree $n+u$, and the intersection has degree $n-s$. Consequently the excess in the sum of individual ranks over the joint rank **plus the intersection rank** is exactly $s-u$. This counts the codimension of the original output locus in its smallest torus coset. The gap in the Schanuel bound at the original independent tuple is $n-t-u$. Ranks at good shifts and the common field alone do not determine $u$.

## Ordinary logarithms with a large gap between these two ways of counting

Choose distinct nonnegative integers $c_1,\ldots,c_n$. For all but countably many real $x>1$, the $n+1$ numbers
\[
 x,\quad z_i=\log(x+c_i)\quad(1\le i\le n)
\]
are algebraically independent. As complex germs the logarithms are algebraically independent over $\mathbb C(X)$. Continuation around $-c_i$ shifts only the $i$th log by $2\pi i$. Any polynomial identity would thus vanish on a full translated integer grid at every regular base value, forcing every coefficient to vanish. For the numerical assertion, each nonzero polynomial over the countable $k$ gives a nonzero analytic function with a discrete zero set on the interval. Choose $x$ outside their union.

Here $y_i=x+c_i$, $H=\operatorname{acl}_{\mathbb C}k(z)$ and $x$ is transcendental over $H$. Thus $u=1$ and $L=0$, since $\prod_i(X+c_i)^{a_i}$ is nonconstant for every nonzero integer vector $a$ by its distinct zero and pole locations. Our two shifted fields intersect exactly in $H$, yet their compositum has transcendence degree $n+1$ over $H$ although each has degree of transcendence $n$. Explicitly with $U_i=Y_{1,i}$ and $W_i=Y_{2,i}$ one has
\[
 U_i^2/W_i-U_1^2/W_1=c_i-c_1,\qquad 2\le i\le n.
\]
These equations account for the whole dimension loss. On the torus they express all $W_i$ in terms of the $U_i$ and $x=U_1^2/W_1-c_1$. The unshifted graph has transcendence degree $n+1$ over $k$, so this example verifies the failure of the field-intersection inference on true graph values while satisfying Schanuel's inequality.

The example extends from lines to **every** positive-dimensional irreducible $k$-subvariety $V$ of the torus on which every nontrivial coordinate monomial is nonconstant. Put $d=\dim V$. On any nonempty simply connected analytic coordinate patch in its smooth locus, choose logarithm branches. Their $n$ germs are algebraically independent over $\mathbb C(V)$.

For a proof, take a normal projective model of the function field of $V$ and the finitely many prime divisors in the divisors of the coordinate functions. Their order vectors $(\operatorname{ord}_D y_i)_i$ span $\mathbb Q^n$. Otherwise a nonzero integer vector perpendicular to the rows would give a monomial of divisor zero, hence constant on the projective normal model. Nonconstancy survives extension from $k$ to $\mathbb C$. At a general smooth point of each such divisor away from the other divisors, take a small transversal circle. Each coordinate is a local parameter to its recorded order times a holomorphic unit. The logarithms therefore acquire $2\pi i$ times that divisor's order vector. Join these circles to the base point by paths in a common smooth open where the rational functions are defined and nonvanishing. Shrinking the open for poles of coefficients of a proposed polynomial identity only adds divisors to avoid. The resulting translation subgroup contains a full-rank lattice. A polynomial over $\mathbb C(V)$ vanishing on the chosen log germs must vanish on this translated lattice at each regular base point, which forces all its coefficients to vanish.

For all points of the patch outside a countable union of proper analytic zero sets, $y$ is generic over $k$ in $V$ and its $n$ chosen logarithms are algebraically independent over $k(y)$. Indeed each additional polynomial equation over $k$ outside the extended ideal of $V$ gives a nonzero analytic function by the preceding result. Thus $H=\operatorname{acl}k(z)$ has degree of transcendence $n$ and the $H$-locus of $y$ is precisely $V_H$ by the tower formula and irreducibility after base extension. Applying the intersection formula realizes **any such output locus** in actual ordinary graph pairs with trivial extra common field and dimension loss $n-d$ between the two shifted fields. This conclusion concerns generic numerical points of the analytic patch. It gives no specialization theorem at a prescribed point.

For the outstanding benchmark $(\log 2,\log 3)$, every nonzero rational slope has independent outputs for any pair of rationally independent algebraic shifts: those outputs are $2e^{m\alpha_1}$ and $3e^{m\alpha_2}$. This conclusion holds regardless of whether the original logarithms are algebraically independent. A proof by shifting must control the joint-field rank, or supply an arithmetic reason why zero cannot carry the graph-degree defect. The finite-exception theorem gives no such reason. No full proof or counterexample follows.