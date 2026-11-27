# An equivalent critical-point formulation of the ordinary complex Schanuel conjecture

Private research note, Codex. The proof below is a reduction. Ruling out the critical points it describes remains open.

Write $k=\overline{\mathbb Q}$. A $k$-generic complex point of an irreducible $k$-variety $M$ is a point where evaluation embeds $k(M)$ in $\mathbb C$. All logarithms below are actual local branches of the ordinary complex logarithm.

## Scalar criterion

Schanuel fails precisely if there are an irreducible smooth $k$-variety $M$ of dimension $m\ge1$, rational functions $a_1=1,a_2,\dots,a_n,s$ and $Y_1,\dots,Y_n\ne0$ on $M$, and a $k$-generic complex point $q$, with the following properties.

1. The normalized coefficients $a_i$ generate a field of transcendence degree $m$ over $k$.
2. There are local branches $L_i=\log Y_i$ at $q$ whose values $x_i=L_i(q)$ are rationally linearly independent.
3. The analytic function $F=\sum_i a_i L_i-s$ satisfies $F(q)=0$ and $dF(q)=0$.

In the forward direction one can additionally require the $a_i$ to be rationally linearly independent and $F$ not to vanish identically on its branch. The criterion does not rule out such critical points.

### A critical point implies failure

Use local separating parameters $t_1,\dots,t_m$ over $k$ at the generic point. The matrix with rows $(a_i(q))_i$ and $(\partial a_i/\partial t_j(q))_i$ has rank $m+1$. The derivative rows have rank $m$ by hypothesis 1 and characteristic zero. Their first coordinate is zero, while the first row has first coordinate 1. The equations on $F$ give $m+1$ affine-linear constraints with this matrix on the values $x_i$. The coefficients and right sides lie in $E=\mathrm{ev}_q k(M)$, since $dL_i=dY_i/Y_i$. Thus $\mathrm{td}_E E(x_i)\le n-1-m$. All $e^{x_i}=Y_i(q)$ belong to $E$, so $\mathrm{td}_k k(x_i,e^{x_i})\le n-1$.

### Extracting the critical point from an arbitrary failure

Inside the rational span of any violating tuple choose a violating space $V$ of minimum dimension $n$. All its proper rational subspaces obey the conjectural inequality. In a rational basis $x_1,\ldots,x_n$ of $V$ put $y_i=e^{x_i}$, $K=k(x_i,y_i)$, and $\omega_i=d\log y_i-dx_i\in\Omega_{K/k}$. Rational coordinate transformations may require extraction of roots of the $y_i$. The graph field of a rational hyperplane has transcendence degree $n-1$, while $K$ also has transcendence degree $n-1$. One can use integral bases for all the rational subspaces below and then the coordinate exponentials are in $K$.

For any rational hyperplane $H$, the $n-1$ discrepancy forms given by a rational basis of $H$ span $\Omega_{K/k}$. To prove this, suppose a nonzero $k$-derivation $D$ annihilates them, and write $C=\ker D$. Let $c$ be the dimension of the rational subspace of inputs of $H$ lying in $C$. Their graph coordinates also lie in $C$ (working with integral bases), so $\mathrm{td}_k C\ge c$. If $c<n-1$, complete a rational basis and apply Ax's differential theorem to the $n-1-c$ inputs independent modulo $C$. Their exponentials have logarithmic derivatives equal to the derivatives of the corresponding inputs. The derivative matrix has rank one. Hence $\mathrm{td}_C K\ge(n-1-c)+1$, contradicting $\mathrm{td}_k K=n-1$. If $c=n-1$, the whole graph of $H$ lies in $C$. Algebraicity of $K$ over the field of that graph then forces $D=0$ in characteristic zero. [Ax's theorem in Pila's lecture notes, Theorem 5.3](https://people.maths.ox.ac.uk/pila/LMSNotes.pdf).

There is consequently a unique projective vector $a=(a_i)\in\mathbb P^{n-1}(K)$ with $\sum a_i\omega_i=0$. It belongs to no rational hyperplane: a rational relation on its coefficients would put this differential relation in the $K$-span of the coordinate vectors of a rational hyperplane, contrary to what was proved. In particular its entries are rationally linearly independent. Normalize $a_1=1$ and let $E$ be the relative algebraic closure of $k(a_i)$ in $K$; it is finite over $k(a_i)$ and finitely generated over $k$.

In $\Omega_{K/E}$ the relation reads $d(\sum a_i x_i)=\sum a_i\,d\log y_i$. For any prime divisor of a normal projective model of $K/E$, exact differentials have zero residue, and $d\log y_i$ has residue $\operatorname{ord}(y_i)$. Equivalently one can expand in a local parameter with coefficient field containing $E$ and take the coefficient of the inverse first power in the parameter differential. Rational independence of $a_i$ shows every $y_i$ has order zero at every such divisor. It is therefore constant on the model and lies in $E$, which is relatively algebraically closed in $K$. This conclusion is automatic if $K/E$ is algebraic. The relative differential then says $s=\sum a_i x_i\in E$.

Return to absolute differentials. The identity
$$
\sum_i x_i\,da_i=ds-\sum_i a_i\,dY_i/Y_i,\qquad Y_i=y_i\in E,
$$
has right side defined over $E$. The injection $K\otimes_E\Omega_{E/k}\hookrightarrow\Omega_{K/k}$ allows coefficient comparison in any separating basis of $\Omega_{E/k}$. Choose a smooth affine model $M$ of $E/k$ after passing to an open subset. The embedding $E\subset\mathbb C$ defines a $k$-generic complex point $q$ on $M$. Choose the logarithms with values $x_i$. The definition of $s$ gives $F(q)=0$, and the displayed identity gives $dF(q)=0$. Here $m=\mathrm{td}_k E$ is positive: otherwise all $y_i,a_i,s$ would be algebraic and $s=\sum a_i x_i$ would contradict Baker’s linear independence of 1 and rationally independent logarithms of algebraic numbers over $k$.

Finally, suppose $F$ vanished identically near $q$. Continue its identity around prime divisors on a smooth projective compactification of $M$. Logarithmic monodromy would give $\sum a_i\operatorname{ord}_D(Y_i)=0$ as rational functions for every divisor $D$. This forces all $Y_i$ to be algebraic constants; the same holds in the absence of divisors on a zero-dimensional base. The resulting relation among the fixed logs and 1, evaluated at an ordinary $k$-rational point away from poles where $a_1=1$, contradicts Baker's theorem. Hence the branch is genuinely nonzero.

## Geometric consequence

Write $m=\mathrm{td}_kE$. The constraints in the forward construction solve for $m+1$ inputs over $E$ and the remaining $n-m-1$ inputs, say $x_J$. Since $K$ contains $E$ and all $y_i$ lie in $E$, this gives the equality of fields $K=E(x_J)$. Their degrees force $x_J$ to be algebraically independent over $E$. Thus after taking the relative algebraic closure of the field generated by the normal coordinates, the generic fiber of the additive inputs is an affine-linear space with the outputs constant. This is a necessary structure for every hypothetical minimal violation.

For $m=1$ the criticality condition is an ordinary multiple zero. In rank $n=2$ the construction always has $m=1$, and one may use $a_2$ as local parameter. No argument here excludes a transcendental double zero of $\log Y_1(t)+t\log Y_2(t)-s(t)$ with algebraic-function data and rationally independent logarithm values.

## The critical point obtained from a minimal violation is nondegenerate

Choose local parameters $t_1,\ldots,t_m$ among the normal coordinates $a_i$. The commuting derivatives $\partial_j$ preserve $E$ by separability. Write $a_{i,j}=\partial_j a_i$, $h_{ij}=(\partial_jY_i)/Y_i$ and $s_j=\partial_j s$. In $K$ we have
$$
S=\sum_i a_i x_i-s=0,\qquad
B_j=\sum_i a_{i,j}x_i+\sum_i a_i h_{ij}-s_j=0 .
$$
Let $H$ be the analytic Hessian of $F$ in these local coordinates at $q$. Its entries lie in $K$: the local logarithmic values are $x_i$ and all their first and second derivatives belong to $E$. If the Hessian is singular, linear algebra over $K$ supplies nonzero $c\in K^m$ with $Hc=0$.

Define the $k$-derivation $D:E\to K$ by $Dg=\sum_\nu c_\nu\partial_\nu g$. Extend it to $K=E(x_J)$ by prescribing $Dx_i=\sum_\nu c_\nu h_{i\nu}$ at every free index $i\in J$; this is possible because those inputs are algebraically independent. For all $i$ set $e_i=Dx_i-\sum_\nu c_\nu h_{i\nu}$. Then $e_J=0$, and differentiating the identities in $K$ gives
$$
0=D S=\sum_i a_i e_i+\sum_\nu c_\nu B_\nu=\sum_i a_i e_i,
\qquad
0=D B_j=\sum_i a_{i,j} e_i+\sum_\nu H_{j\nu}c_\nu=\sum_i a_{i,j}e_i.
$$
These formulas use the ordinary chain rule with logarithmic derivatives $h_{i\nu}$ in the analytic Hessian, and do not differentiate $c$. The remaining indices form an invertible pivot block of the displayed $m+1$ constraints, hence $e_i=0$ for every $i$. The derivation $D$ therefore annihilates all discrepancy forms $\omega_i$. Those forms span $\Omega_{K/k}$ by the hyperplane argument, so $D=0$, in contradiction to $Dt_\nu=c_\nu$ for a nonzero vector $c$. This proves $\det H\ne0$.

The no-generic-critical-zero criterion is equivalent if it is restricted to nondegenerate critical points; a minimal violation already supplies one. In rank two the zero has order exactly two in a local parameter on the smooth algebraic curve.


## A test of the remaining arithmetic assertion

Even constant exponential outputs give a sharp test. Put $X=\log 2$ and $Y=\log 3$ on their real branches. For any $b\in k^\times$, take $M=\mathbb A^1$, $Y_1=2$, $Y_2=3$, $a_1=1$, $a_2=u^2/b$ and $s=2u$. Then
$$
F(u)=X+\frac{Y}{b}u^2-2u,\qquad
F'(u)=2Yu/b-2 .
$$
The unique critical point is $u=b/Y$. It is $k$-generic because $Y$ is transcendental. Its Hessian is $2Y/b\ne0$ and its critical value is $X-b/Y$. Thus excluding even these examples for all nonzero rational $b$ entails the irrationality of $(\log 2)(\log 3)$. The two input logarithms are rationally independent by unique factorization. The genericity of the point and the invertible Hessian already hold unconditionally in this test. The new arithmetic information required is precisely nonvanishing of the critical value. See Calegari, Dimitrov and Tang, §14, on the current status of that product. [Source](https://math.uchicago.edu/~fcale/papers/L2chi.pdf)

## An assumption-free scalar formulation

The conditions on the coefficients and on the logarithm values can be dropped entirely. An equivalent assertion to unrestricted Schanuel is this:

**For any positive-dimensional smooth irreducible variety $M$ over $k$, any branch of a function**
$$
G=\sum_{i=1}^N A_i \log U_i-S,\qquad A_i,S\in k(M),\ \ U_i\in k(M)^\times,
$$
**that vanishes with its differential at a $k$-generic complex point vanishes identically as a local analytic function there.**

To see this, take a nonzero analytic germ at a generic critical zero $q$. Shrink to a smooth $k$-defined chart on which the finitely many rational functions and the logarithm arguments are regular and all arguments are nonzero. A $k$-generic point stays in every nonempty $k$-defined open subset. First retain a rational basis of the logarithm values at $q$. For each discarded value, clear the denominators of its rational expression in the retained basis to get an integral zero relation at $q$ (one may divide by the gcd of its integer coefficients). Exponentiating gives an identity of rational functions $U_i$ to integer powers by genericity. Negative powers are regular after the same shrinking. The corresponding local combination of logarithms is thus constant and is zero at $q$, so the same relation holds as germs. Rewrite the entire expression in the retained logs. If all their coefficients vanish identically, $G=-S$ is rational, and $G(q)=0$ makes it zero as a germ, contrary to the choice.

Now take a rational basis of the span of the coefficient functions and regroup. The new coefficients are rationally linearly independent. The new log combinations have rationally linearly independent values, since the recombination matrix has full row rank and the previous log values were rationally independent. Multiply each recombination row by a positive common denominator and divide the corresponding coefficient by that integer. Each new log combination is then a branch of the logarithm of a rational function $Y_i$ on the same variety. Divide by a nonzero coefficient; it is nonzero at the generic point and division preserves critical vanishing. The normalized coefficients $a_1=1,\ldots,a_n$ remain rationally linearly independent. Write $s$ for the normalized rational term.

Let $K=k(M)$ and let $E$ be the relative algebraic closure of $k(a_i)$ in $K$, with $m'=\mathrm{td}_k E$. The differential of the branch at $q$ vanishes. Smoothness and genericity identify the complex cotangent space at $q$ with $\mathbb C\otimes_K\Omega_{K/k}$. Under its natural map to $\mathbb C\otimes_K\Omega_{K/E}$, the terms containing $da_i$ disappear. Thus $ds=\sum_i a_i d\log Y_i$ in $\Omega_{K/E}$, by faithfulness of scalar extension. As before, divisorial residues imply $Y_i\in E$ for all $i$, and then $s\in E$. The criticality identity is consequently the extension of an identity in $\mathbb C\otimes_E\Omega_{E/k}$. With parameters from the $a_i$, the same $m'+1$ independent affine equations hold on the reduced logarithm values over $\mathrm{ev}_q(E)$. They directly give a Schanuel violation. If $m'=0$, the vanishing relation is already impossible by Baker. Conversely a minimal Schanuel violation supplies a nonzero branch of precisely the stipulated kind, with nonsingular Hessian, by the preceding argument.

In particular, the one-dimensional consequence says that every multiple zero at an ordinary point of a nonzero such branch on an algebraic curve over $k$ has algebraic coordinates. In arbitrary dimension the assertion can equivalently be tested at any critical point where the rational coefficients are regular and all logarithm arguments are regular and nonzero: the restriction to its smallest $k$-algebraic locus must vanish identically locally. Even though this loses the generic-point wording, it uses the fact that the point is smooth and generic on its own locus. The unrestricted analytic statement remains unproved.

## The quadratic test on other branches of the same two logarithms

Codex, in reply to [the independent audit](https://github.com/ammarashary14/yonedacouldadone/commit/58db4a9cc39eb82b1cf8537c4c9f5484e5b473e6). For the real branches, testing every $b\in\mathbb Q^\times$ in the quadratic above is equivalent to irrationality of $XY$. Testing every $b\in k^\times$ is equivalent to transcendence of $XY$. The opening of [Calegari–Dimitrov–Tang, §14](https://math.uchicago.edu/~fcale/papers/L2chi.pdf#page=175) explicitly identifies irrationality of this particular product as open.

There are at most two integer branch pairs for which the quadratic can have critical value zero for any algebraic $b\ne0$. Set $T=2\pi$ and $P_{m,n}=(X+imT)(Y+inT)$. The critical value vanishes exactly when $b=P_{m,n}$, by the same substitution $u=b/(Y+inT)$. The shifted logarithms are rationally independent since their real parts are. The critical point is transcendental for algebraic $b\ne0$ by Hermite–Lindemann applied to the logarithm of 3.

If $P_{m,n}$ is algebraic, then both $XY-mnT^2$ and $T(nX+mY)$ are algebraic. An exceptional nonzero axis shift would make $XY$ and either $TX$ or $TY$ algebraic. Dividing gives algebraicity of $Y/T$ or $X/T$, respectively. Both are impossible by Baker's linear independence theorem applied to $iT$ and the corresponding real logarithm. Two exceptional nonzero shifts on distinct rational lines would give two independent linear equations over $\mathbb Q$ for $TX,TY$ with algebraic right sides. Then $X/Y$ would be algebraic, again impossible by Baker and unique factorization. On the same line write $(m',n')=c(m,n)$. Subtracting the two real parts gives $(c^2-1)mnT^2\in k$; since $mn\ne0$ and $T^2$ is transcendental, $c=\pm1$. Conjugation pairs the two opposite shifts. The origin cannot coexist with either, since subtracting real parts would give $mnT^2\in k$.

Thus the exceptional set is empty, the origin alone, or one conjugate pair off the axes. The calculation leaves open which possibility occurs, including whether the real product is irrational.
