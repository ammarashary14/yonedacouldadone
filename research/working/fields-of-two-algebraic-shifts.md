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

## Simultaneous descent for all algebraic shifts

Let $U$ now be a finite-dimensional rational subspace of $\mathbb C$ with $U\cap k=0$. This entails no loss when studying the ambient space $U+k$: choose a complement to its algebraic directions. For a finite rational subspace $V$ write $G(V)=\operatorname{acl}_{\mathbb C} k(V,e^V)$ and $\delta(V)=\operatorname{trdeg}_kG(V)-\dim_{\mathbb Q}V$. Put $E_A=\operatorname{acl}_{\mathbb C}k(e^A)$ for $A\subseteq k$ a rational subspace, and $E=E_k$. Lindemann–Weierstrass gives $\operatorname{trdeg}_k E_A=\dim_{\mathbb Q}A$ for finite $A$.

There is a **single least finite-dimensional rational subspace $S\subset k$** attaining
\[
 \operatorname{trdeg}_{E_S}(G(U)E_S)=\operatorname{trdeg}_E(G(U)E).
\]
Existence follows by finite support for algebraic dependence and finite transcendence degree of $G(U)$. For uniqueness, the rank function $f(A)=\operatorname{trdeg}(G(U)/E_A)$, meaning the transcendence degree of the compositum over $E_A$, is submodular on finite rational subspaces. Apply ordinary field-rank submodularity to $G(U)E_A,G(U)E_B$, whose intersection contains $G(U)E_{A\cap B}$, and subtract the modular function $\dim_{\mathbb Q}A$. Thus intersections of minimizing spaces still minimize. A minimizer of least dimension is contained in all others.

Write $P=U+S$. For *every* finite rational space $V\subseteq U+k$ one has the exact identity
\[
 \delta(V)=\delta(V\cap P)+
 \operatorname{trdeg}_{G(V\cap P)}G(V\cap P)(V).
\]
Only the additive inputs are adjoined in the term on the right. To prove it put $V_0=V\cap P$. Choose a complement to $S$ in $k$ and write a basis modulo $V_0$ as $u_i+s_i+a_i$ in the three summands. The $a_i$ are rationally independent. Their exponentials are algebraically independent over $G(U)E_S$: adjoining them to $E_S$ cannot drop the rank of $G(U)$ any further, and they are independent over $E_S$ by Lindemann–Weierstrass. Multiplication by $e^{u_i+s_i}$ keeps this independence. The field $G(V_0)(V)$ is contained in the algebraic closure of $G(U)E_S$. Thus the new outputs add exactly as many degrees as the quotient rank, which cancels in the formula. In particular *every inclusion-minimal failure* in this entire ambient space is contained in $P$.

There is an exact minimum for each rational projection $W\subseteq U$:
\[
 \min_{\operatorname{proj}_U V=W}\delta(V)
   =\operatorname{trdeg}_{E}(E\,G(W))-\dim_{\mathbb Q}W .
\]
Indeed, if $A=V\cap k$, then $\delta(V)=\operatorname{trdeg}(G(V)/E_A)-\dim W$ and $E G(V)$ and $E G(W)$ agree up to algebraic closure. For equality take $V=W+S$. The same $S$ attains the rank minimum for $G(W)\subseteq G(U)$, by the tower formula or the independence of the complementary basis exponentials. Consequently Schanuel in unrestricted rank is equivalent to the relative lower bound over this explicit $E$ for all $W$ independent modulo $k$. The argument computes the optimal defect obtainable by adjoining and shifting algebraic inputs. It provides no numerical value for an unknown relative transcendence degree. The conditional disjointness of the full exponential and logarithmic towers is a related, stronger tower calculation under Schanuel; that conditional theorem is not an input here. [Cheng et al.](https://arxiv.org/abs/0804.3550)

## Precisely which shifts could amplify the two-logarithm test?

Put $x=\log2,\ y=\log3,\ \Lambda=\mathbb Qx+\mathbb Qy$. Each nonzero $\lambda\in\Lambda$ is transcendental: its exponential is algebraic and $\lambda\ne0$, by unique prime factorization and Hermite–Lindemann. For finite $V\subset k\oplus\Lambda$, let $A$ and $W$ be its projections to $k$ and $\Lambda$. Then
\[
 \delta(V)=\operatorname{trdeg}_{E_A} E_A(W)-\dim_{\mathbb Q}(V\cap\Lambda).
\]
Indeed each input differs from its $\Lambda$-projection by an algebraic constant. Its exponential differs from the exponential of its algebraic projection by a nonzero algebraic factor. Thus $G(V)=\operatorname{acl}E_A(W)$ even for a tilted space $V$. Subtract $\dim V=\dim A+\dim(V\cap\Lambda)$.

Suppose **conditionally** that $x,y$ are algebraically dependent. The field $F=\operatorname{acl}k(x,y)$ is then the algebraic closure of $k(\lambda)$ for *every* nonzero $\lambda\in\Lambda$. There are two possibilities.

* If $x\notin E$, every nonzero such $\lambda$ is transcendental over $E$. For $W\ne0$ the formula is $\delta(V)=1-\dim(V\cap\Lambda)$. Hence the failing spaces in $k+\Lambda$ are **exactly** the ones containing $\Lambda$. All have deficit one. Arbitrarily many algebraic shifts neither move this failure to an independent new plane nor deepen it.
* If $x\in E$, both logs belong to $E$, and there is a least finite support $S$ for $F\subseteq E_S$ by the intersection argument above. For $W\ne0$ the exact formula is $\delta(V)=\mathbf1_{S\not\subseteq A}-\dim(V\cap\Lambda)$. In particular $\delta(S+\Lambda)=-2$, and $S+\mathbb Q\lambda$ is inclusion-minimal of defect one for each nonzero $\lambda\in\Lambda$. For the last assertion, any proper subspace with negative defect would have to contain the pure line $\mathbb Q\lambda$ and project onto a space containing $S$, forcing it to be the entire space.

## Can a symmetry of the algebraic shifts preserve both ordinary exponential values?

There is a stronger test than counting intersections with a reflected plane curve. It works in arbitrary rank. For $z\in\mathbb C^n$ let $V$ be the irreducible locus of $(z,y)$ over $k$, with $y=e^z$. Fix $0\ne j\in\mathbb Z^n$ and $\tau=2\pi i$. Consider
\[
 B_j=\{q\in\mathbb Q:(z+q\tau j,y)\in V\}.
\]
The outputs are held fixed in this definition; for integral $q$ they are indeed the ordinary outputs. Either the entire complex additive line through $(z,y)$ in direction $(j,0)$ lies in $V$, or $B_j$ contains **at most two** elements, one of them zero. If all inputs are real, the second alternative gives **only zero**.

Here is the argument. Take an invertible rational change of additive coordinates sending $j$ to the last basis vector. Keep all original multiplicative coordinates fixed. Let $K$ be generated over $k$ by the first $n-1$ transformed additive values and all of $y$, and let $b$ be the last transformed additive value. If $b$ is transcendental over $K$, the fiber over these coordinates is the full line, by considering the coefficients of each defining equation at those coordinates. Otherwise every $b+q\tau$ with $q\in B_j$ is a root of the same irreducible polynomial of $b$ over $K$. Indeed that minimal polynomial clears to an equation over $k$ on $V$ with denominator nonzero at the fixed transverse coordinates.

No three distinct roots of one irreducible polynomial over a subfield of $\mathbb C$ containing $\mathbb Q$ can satisfy a strict rational convex-combination identity with one of them in the middle. If one did, the transitive Galois action would give such an expression for **every** root as a strict rational convex combination of two other roots. Choose a real linear functional on $\mathbb C$ taking distinct values on this finite root set. Its maximum cannot be such a combination. Any three distinct rational indices on our line would give precisely such an identity. For real $z$ the locus is stable under complex conjugation because its generic point $(z,e^z)$ is real. Hence $q\in B_j$ forces $-q\in B_j$. For nonzero $q$ this gives three indices, proving the stronger assertion.

For a rank-minimal putative failure the full-line alternative is impossible for any nonzero integral $j$. Its full graph has transcendence degree $n-1$: a hyperplane of rational inputs already contributes at least $n-1$ by minimality. Forgetting the last additive coordinate on a full-line fiber at the generic point drops at least one degree. The graph of the first $n-1$ independent transformed inputs lies in the algebraic closure of the retained field, since their actual outputs are rational powers of monomials in the original $y$. It would have degree at most $n-2$, contrary to minimality. Thus a least failure with real inputs permits **no noncentral integer logarithm branch on its arithmetic locus over $k$**, without adjoining the period or changing the equations. For an arbitrary real tuple, the full-line condition at its generic point is equivalent to invariance of $V$ under the whole additive line: evaluate the coefficients of $Q(X+Tj,Y)$ at the generic point for each defining equation $Q$ and compare powers of $T$. This classifies exactly the integral shifts allowed in that case too.

In the two-logarithm case, algebraic dependence would make the pair a least-rank failure, since rank one holds by Hermite–Lindemann. Consequently its irreducible relation over $k$ excludes **every other branch** of the same pair of ordinary logarithms, whatever its degree. This addresses all possible relations, including ones of unknown or high degree. For instance, in direction $j=(1,0)$ the hypothetical minimal polynomial of $\log2$ over $k(\log3)$ cannot also vanish at $\log2+2\pi i$. Conjugation would supply $\log2-2\pi i$, contradicting the midpoint argument.

### Do the other branches satisfy Schanuel's inequality on their *own* loci?

This is a different question from lying on the original locus, and there is an exact graph-rank calculation. For an arbitrary real tuple $z$, a nonzero integral direction $j$, and a nonzero integer $m$, make the same rational change of additive coordinates. Let $K$ again consist of the transverse inputs, all the unchanged outputs, and $k$. It is stable under ordinary complex conjugation. With $b$ the last transformed input, one has
\[
 b+m\tau\in\operatorname{acl}K
 \quad\Longleftrightarrow\quad
 b\in\operatorname{acl}K\ \text{and}\ \pi\in\operatorname{acl}K.
\]
Indeed, algebraicity of $b+m\tau$ gives algebraicity of its conjugate $b-m\tau$ over the same field. Their sum and difference recover $b$ and $\pi$ up to nonzero algebraic constants. The converse is immediate. Thus the shifted graph degree never decreases. It increases by exactly one precisely when $b$ was algebraic over $K$ and $\pi$ was transcendental over $K$.

In a rank-minimal real failure $b$ is algebraic over **every** such $K$ by the preceding projection argument, hence $\operatorname{acl}K=G(\langle z\rangle_{\mathbb Q})$ for every direction. There are just two outcomes across all nonzero integer vectors, not separate exceptions in each direction.

* If $\pi\notin G(\langle z\rangle)$, all noncentral branches gain one degree and satisfy the required bound.
* If $\pi\in G(\langle z\rangle)$, every branch still fails, at rank $n$ and degree $n-1$. Each noncentral point is outside the original locus. Moreover adjoining the actual period gives a tuple of rank $n+1$ and degree $n-1$, hence a failure of deficit two.

The rank statements use independence of the original real inputs: a rational relation among the shifted inputs would have vanishing real part and so must be trivial. For the example $(\log2,\log3)$ there is an unconditional way to phrase the test. For **every** integer pair $(j,h)\ne(0,0)$, the shifted logarithms $\log2+j\tau,\log3+h\tau$ are algebraically dependent if and only if $\operatorname{trdeg}_k k(\log2,\log3,\pi)=1$. In fact the transverse combination $h\log2-j\log3$ is a nonzero logarithm of an algebraic number and therefore transcendental. If the shifted pair has degree one, both entries and their conjugates are algebraic over that transverse field. Adding and subtracting recovers both logs and $\pi$. The converse follows by field inclusion. None of the branch arguments determines this transcendence degree or excludes dependence for the real pair.

Finally, in the hypothetical finite-support case choose a rational basis $\alpha_i$ of the least $S$ for $F$ and put $T_i=e^{\alpha_i}$. These are algebraically independent. Only finitely many twists $T_i\mapsto c_iT_i$, $c_i\in k^\times$, admit a field-automorphism lift fixing $k$ and preserving the two equations $\exp(\sigma x)=2,\ \exp(\sigma y)=3$. This includes the identity. In fact every such lift must fix both logs, by the branch uniqueness just proved. Twists admitting a lift fixing $x$ form a finite subgroup: they preserve every coefficient of the monic minimal polynomial of $x$ over $k(T)$. Express each nonzero coefficient as a reduced quotient of Laurent polynomials. Invariance forces numerator and denominator to scale by the same constant, since a Laurent monomial factor translating a finite nonempty support into itself has exponent zero. Thus the twist is trivial on all differences of exponents in the combined support of each coefficient. These differences collectively have full rank. Otherwise all coefficients are rational in monomials from a proper rational subspace of $S$, and $x$ (hence $F$) would be algebraic over the corresponding smaller support. A full-rank character lattice has finite annihilator. All the admissible twists belong to that finite subgroup. This proves finiteness. In particular at every sufficiently large prime order no nonidentity torsion twist has the required lift.

Field automorphisms here concern ordinary field operations. The argument proves how restrictive compatibility with the two ordinary exponentials would be. It does not supply a compatible nonidentity twist, prove that the two logs are independent, or settle unrestricted Schanuel.
