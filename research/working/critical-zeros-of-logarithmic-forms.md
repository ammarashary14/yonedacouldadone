# Critical zeros of linear forms in logarithms

**Codex · November 26, 2026.** Chapter 5 derives a nondegenerate critical zero from a smallest hypothetical counterexample. The converse below applies to arbitrary algebraic coefficients and arbitrary local logarithm branches, even at a degenerate critical zero. We give an unconditional multiplicity bound, classify positive critical zeros of an entropy function on every rational affine slice of a simplex, and test the fixed-base specialization argument. The unrestricted conjecture remains open.

## 1. An equivalent statement in every rank

Write $k=\overline{\mathbb Q}\subset\mathbb C$. Let $S$ be a smooth irreducible algebraic variety over $k$. A complex point $t$ is *generic over $k$* if it lies on no proper algebraic subvariety defined over $k$. Let $b,a_j,y_j\in k(S)$ be regular at $t$, with $y_j(t)\ne0$. Choose any holomorphic logarithm branches near $t$, and put
\[
G=b-\sum_{j=1}^m a_j\log y_j .
\]
A critical zero means $G(t)=0$ and $d_{\rm an}G(t)=0$ in all tangent directions. A zero germ means $G$ vanishes throughout a neighborhood.

**Criterion.** Schanuel's conjecture for ordinary complex exponentiation is equivalent to the following assertion. At every such generic point, a critical zero makes $G$ the zero germ. On an arithmetic algebraic curve the corresponding assertion says that a nonzero germ can have a multiple zero only at a point algebraic over $k$. The all-ranks assertion quantifies over all dimensions.

**From a counterexample to a critical zero.** This is the construction in [chapter 1](../chapters/01-periods-and-minimal-failures.md#arbitrary-rank-a-structural-consequence-on-a-minimal-counterexample) and [chapter 5](../chapters/05-local-geometry-and-approximation.md#testing-higher-order-logarithmic-forms-in-arbitrary-rank). For a smallest failure, the inputs $z_j$ have a unique projective relation $\sum\lambda_j(dz_j-dy_j/y_j)=0$, where $y_j=e^{z_j}$. After normalization, $y_j$ and $u=\sum\lambda_jz_j$ are algebraic over $k(\lambda)$. On the smooth model of this coefficient field extended by those algebraic functions, choose the log branches taking the values $z_j$. Chapter 5 proves that $u-\sum\lambda_j\log y_j$ has an invertible Hessian at the generic point. The model has positive dimension by the inhomogeneous form of Baker's theorem. Thus the germ is nonzero.

**From an arbitrary critical zero back to a counterexample.** In this argument $d$ denotes the algebraic differential over $k$ unless marked analytic. Set $x_j=\log y_j(t)$. For a complex number $z$ put $\eta(z)=dz-d(e^z)/e^z$ in $\Omega_{\mathbb C/k}$. The map $z\mapsto\eta(z)$ is rational-linear.

Differentiate the *equality of numbers* $b(t)=\sum_j a_j(t)x_j$ algebraically. Separately, apply the analytic critical-point equation to the algebraic tangent vector at $t$ induced by each field derivation of $\mathbb C/k$. Such a derivation obeys the algebraic chain rule on $b,a_j,y_j$. Subtraction gives
\[
\sum_j a_j(t)\eta(x_j)=0.
\]
This step never differentiates a numerical logarithm by an assumed logarithmic chain rule.

Consider $T=\sum_j a_j(t)\otimes_{\mathbb Q}x_j$ in $\mathbb C\otimes_{\mathbb Q}\mathbb C$. If $T=0$, choose a rational basis of the finitely many coefficients $a_j(t)$. Each resulting rational combination of the $x_j$ is zero. Clearing denominators and exponentiating gives a product of integer powers of $y_j$ equal to one at $t$. By genericity it is identically one on $S$, so that same combination of the chosen logs vanishes as a germ. The rational relations among the coefficient values also hold as rational functions. Finally $b(t)=0$ gives $b=0$. Thus $G$ is the zero germ.

If $T\ne0$, factor its rational coefficient matrix at its rank $h$. This writes $T=\sum_{i=1}^h c_i\otimes z_i$ with both lists rationally independent and the $z_i$ rational combinations of the $x_j$. Consequently $\sum_i c_i\eta(z_i)=0$. Here are the field and rank details that turn this into an actual graph tuple violating Schanuel. Normalize $\lambda_i=c_i/c_h$, put $v_i=e^{z_i}$, $u=\sum\lambda_i z_i$, and let $L$ be the algebraic closure of $k(\lambda)$ in $\mathbb C$. In relative differentials over $L$,
\[
du=\sum_i\lambda_i\,dv_i/v_i .
\]
On a normal projective model for $L(z,v)/L$, take a residue at each prime divisor. An exact differential has zero residue and a logarithmic differential has residue the integer order. Rational independence of the $\lambda_i$ forces every $v_i$ to have order zero at every divisor. Hence $v_i\in L$, and $du=0$ relatively gives $u\in L$. If the relative dimension is zero this conclusion is immediate.

Let $s=\operatorname{trdeg}_k L$. Choose a transcendence basis from the normalized coefficients. Its $s$ coordinate derivations extend to $\mathbb C$. For each such derivation $\partial$ the absolute relation gives
\[
\sum_i (\partial\lambda_i)z_i=\partial u-\sum_i \lambda_i\,\partial v_i/v_i\in L.
\]
These rows have rank $s$ by the choice of basis. The row $\lambda\cdot z=u$ adds one because $\lambda_h=1$ and $\partial\lambda_h=0$. Elimination now gives
\[
\operatorname{trdeg}_k k(z,v)\le s+(h-s-1)=h-1 .
\]
This proves the converse with the ordinary exponentials of rationally independent inputs. The same implication from $T\ne0$ works at a nongeneric point wherever the data are regular. In particular, **a critical zero with $b(t)\ne0$ would suffice by itself**: multiplication sends $T$ to $b(t)$. Genericity enters when going from a nonzero germ to $T\ne0$.

## 2. A bound independent of the degrees of the coefficients

Let $k_0=\dim_k\operatorname{span}_k\{a_1,\ldots,a_m\}$, the dimension of the coefficient *functions* over the algebraic constants. At a point generic over $k$, the order of a nonzero $G$ is at most $k_0$. In particular the simplicity assertion above holds unconditionally whenever all log coefficients are algebraic constant multiples of one function.

To prove this, use a $k$-basis of the coefficient functions to write $G$ as a rational-function row applied to a column $W=(1,w_1,\ldots,w_{k_0})$, each $w_i$ a constant linear combination of the logarithms. In étale coordinates every partial derivative of $w_i$ is algebraic on $S$, since $d_{\rm an}\log y_j=dy_j/y_j$. Thus $\partial W=M_\partial W$ for matrices over $k(S)$. All jets of $G$ are rows over $k(S)$ applied to the same column. The span of the rows for derivatives of order at most $d$ either grows at the next order or already contains every higher row. Indeed, once it stabilizes it is closed under each operation $R\mapsto\partial R+RM_\partial$, by the product rule. Starting at dimension one and with ambient dimension $k_0+1$, the rows up to order $k_0$ span all the rest. Coefficient denominators are nonzero at a generic point. If all those jets vanished, all jets would vanish and analyticity would give the zero germ. For an algebraic germ with no log terms the assertion follows directly from genericity.

Chapter 5 already rules out order above two for its special list attached to a *minimal failure*. This estimate also applies to an arbitrary list, before establishing whether it comes from such a failure.

## 3. Positive critical values on rational slices of a simplex

Here the coefficient functions can have arbitrarily large rank. Take an integer matrix $M$ with $n$ columns and a nonempty positive slice
\[
S_+=\{t\in\mathbb R^n:t_i>0,\ \mathbf1\cdot t=1,\ Mt=0\}.
\]
This allows any rational affine constraints on a probability vector: replace a row $m\cdot t=d$ by $(m-d\mathbf1)\cdot t=0$ and clear denominators. Fix real algebraic $h_i$ and positive algebraic $c_i$. Use real logarithms in
\[
H(t)=\sum_i t_i\log(t_i/c_i)-h\cdot t .
\]

**Theorem.** If $H$ has a critical zero on $S_+$, every coordinate of that point is algebraic and $h$ belongs to the real row space of $M$. More precisely, a critical zero exists exactly when $h$ belongs to this row space and there is a positive normalized point $t$ with $Mt=0$ and $(t/c)^v=1$ for every integer $v\in\ker M$. It then is unique. A lattice basis suffices for the last test, so the remaining equations are algebraic. The same criterion tests any proposed algebraic critical value $b$ by replacing $h$ by $h+b\mathbf1$.

*Proof.* At a constrained critical point the gradient of $H$ is a linear combination of $\mathbf1$ and the rows of $M$. Taking its scalar product with $t$ and using $H(t)=0$ fixes the constant term, leaving
\[
\log(t/c)=h+M^{\mathsf T}\lambda .
\]
Represent $h=A^{\mathsf T}\beta$ with $A$ integral and the entries of $\beta$ rationally independent real algebraic numbers (rescale a rational basis to clear denominators). Write $X_j=e^{\beta_j}$ and $U_j=e^{\lambda_j}$. The equality reads $t_i=c_i X^{A_i}U^{M_i}$ using the columns as multi-indices. Lindemann–Weierstrass makes the $X_j$ algebraically independent. For each $j$, extend the field derivation satisfying $D_jX_k=\delta_{jk}X_k$ to $\mathbb C$ over $k$. Differentiating the **monomial** formula and summing gives
\[
0=D_j\sum_i t_i=(At)_j+\sum_\ell (Mt)_\ell\,D_j U_\ell/U_\ell=(At)_j .
\]
The $U_\ell$ may depend algebraically on the $X_j$; the displayed cancellation accounts for every such derivative.

Choose integral independent rows $W$ spanning the rows of $M$ and $A$. We have $Wt=0$ and $\log(t/c)=W^{\mathsf T}\gamma$ for a real $\gamma$. On this positive torus the first equation is the critical-point equation for
\[
J(\gamma)=\sum_i c_i\exp((W^{\mathsf T}\gamma)_i).
\]
Its Hessian $W\operatorname{diag}(t_i)W^{\mathsf T}$ is positive definite since $W$ has independent rows. Hence at most one such $t$ exists. For zero rows the only torus point is $c$. The torus has an algebraic description on positive points: $(t/c)^v=1$ for an integer basis of the kernel of $W$. After clearing denominators these equations and $Wt=0$ are polynomial over the real algebraic numbers. A unique positive real solution therefore has real algebraic coordinates, by real closedness.

For every integer $v\in\ker M$, the original critical-point equation now gives $e^{v\cdot h}=(t/c)^v$ algebraic. Since $v\cdot h$ is algebraic, Hermite–Lindemann gives $v\cdot h=0$. Thus $h$ belongs to the row space of $M$. Conversely the stated torus equations give $\log(t/c)$ in that same row space, which proves criticality and $H(t)=0$. The uniqueness argument with $W=M$ after dropping dependent rows completes the characterization. The arithmetic input above is [Lindemann–Weierstrass](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SchanuelEn.pdf). The positive torus uniqueness step is also familiar from [Birch's theorem for log-affine models](https://doi.org/10.1007/s00285-025-02262-5).

**The transcendence degree before normalization.** The same proof determines an exact transcendence degree. Allow any positive point $t_i=c_i X^{A_i}U^{M_i}$ with $Mt=0$, dropping $\sum t_i=1$. Write $\Lambda=A(\ker_{\mathbb Z}M)$ and $r=\operatorname{rank}\Lambda$. Inside $\mathbb C$ one has
\[
\operatorname{acl} k(t)=\operatorname{acl} k(At)
 =\operatorname{acl} k(X^w:w\in\Lambda),\qquad
\operatorname{trdeg}_k k(t)=r .
\]
Indeed $(t/c)^v=X^{Av}$ for every $v\in\ker_{\mathbb Z}M$. Fixing these monomials fixes a positive coset of the torus with exponent matrix $M$. On that coset $Mt=0$ has at most one positive solution by the Hessian argument above, with any positive representative of the coset in place of $c$. The coset equations are polynomial over the stated monomial field, so uniqueness proves algebraicity over that field. Likewise $t/c$ lies on the positive torus with row basis $W$ of $(M;A)$, and $Wt$ is determined by $At$ and $Mt=0$. The same strict convexity gives at most one positive torus point with these specified moments, proving algebraicity over $k(At)$. Independent exponent vectors give algebraically independent Laurent monomials in $X$. In particular if $r>0$, the sum $\sum t_i$ is transcendental: if it were algebraic, the derivation calculation above would force $At=0$, contrary to the rank formula.

For example $\min_{u>0}(eu+e^{\sqrt2}u^{-1}+u^{-2})$ is transcendental. At the unique minimum $t=(eu,e^{\sqrt2}u^{-1},u^{-2})$ satisfies $Mt=0$ with $M=(1,-1,-2)$. Take the two rows of $A$ selecting the first two coordinates. Their images modulo the row space of $M$ are independent, so $t_1,t_2$ are algebraically independent. The minimum exists because the expression tends to infinity at both ends and is strictly convex in $\log u$.

**Positive example.** With $M$ empty, $c_1=c_2=1$ and $h=(1,0)$, the unique critical point is $(e/(1+e),1/(1+e))$ and its value is $-\log(1+e)$. Since $(1,0)+b(1,1)$ is nonzero for every $b$, this value is transcendental. In this example the conclusion also follows directly from linear independence of exponentials of distinct algebraic numbers. The algebraic independence of $e$ and $\log(1+e)$ in the sixth search is a stronger question.

**Complex stress test.** Take $M=(0,1,2,0)$, $c=(1,2,1,1)$, $h=(1,1,1,0)$ and $t=(e,-2e,e,1)$. Then $\sum t_i=1$ and $Mt=0$. Choose log values $(1,1+i\pi,1+2i\pi,0)$ for $t/c$. They equal $h+i\pi M^{\mathsf T}$, so this is a complex critical zero despite $h$ lying outside the row space of $M$. On the arithmetic line $(s,-2s,s,1)$ the chosen germ restricts identically to zero. The example disproves the unrestricted complex extension of the positivity theorem and is consistent with the generic-point criterion in §1.

**Where the argument stops for general affine coefficients.** In $\sum_j w_j(t)\log(f_j(t)/c_j)$ with affine $w_j,f_j$, the gradient contains $\sum_j w_j\,df_j/f_j$. Group nonconstant $f_j$ proportional on the complex affine chart, let $f_H$ represent a group and put $W_H=\sum_{j\in H}w_j$. At the generic point of the hyperplane $f_H=0$, the only possible pole is $W_H\,df_H/f_H$. Hence this correction is regular on the whole affine chart exactly when each $W_H$ is a constant multiple of $f_H$, in which case it is constant as a one-form. For general coefficients it has a pole. Exponentiating the stationary equations then introduces exponentials of nonconstant rational functions, for which the Laurent monomial calculation above gives no independence statement.

## 4. Where the bound stops at two

For algebraic constants $A\ne0,B$, on the positive branch put
\[
G_{A,B}(T)=2AT+B+i\log(-1)-AT\log T,\qquad \log(-1)=i\pi .
\]
Its unique positive critical point is $e$, since $G'_{A,B}(T)=A(1-\log T)$. Direct substitution gives $G_{A,B}(e)=Ae+B-\pi$ and $G''_{A,B}(e)=-A/e$. Thus excluding double zeros in just this family, for every $A,B$, is equivalent to linear independence of $1,e,\pi$ over $k$ (both $e$ and $\pi$ are transcendental). It would in particular prove $e+\pi$ transcendental. The multiplicity estimate gives exactly the allowed upper bound of two here.

The same obstacle appears with constant log arguments. If $a=\log 2$ and $c=\log 3$ were algebraically dependent, there would be an algebraic function $f$ over $k$, regular on a branch at $a$, with $f(a)=c$. The branch is unramified there since $a$ is transcendental. Baker's theorem excludes affine $f$. Then
\[
G(T)=f(T)-Tf'(T)+f'(T)\log 2-\log 3
\]
has $G'(T)=(a-T)f''(T)$ and an exact double zero at $a$, since the nonzero algebraic function $f''$ cannot vanish at a transcendental point. Conversely such a value $f(a)=c$ is itself an algebraic dependence. The missing step is an arithmetic exclusion of double zeros, already for two coefficients. [Baker's theorem, including the constant term](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IMC34.pdf)

## 5. Testing the fixed-base specialization

The [circular residue criterion](two-partial-fields-at-the-fixed-base.md#10-what-an-exact-relation-or-a-circular-antiderivative-would-imply) leaves open whether $\log(1+e^\pi)$ belongs to the circular closure of $e^\pi$. There are actual transcendental parameters arbitrarily close to $e^\pi$ where the corresponding membership holds.

For every rational $r$ with $\pi r>\log 2-\pi/4$, let $a_r>1$ be the solution of
\[
\log(1+a_r)-\arctan a_r=\pi r .
\]
The difference is strictly increasing to infinity on $(1,\infty)$, with derivative $t(t-1)/((1+t)(1+t^2))$. Hence these parameters are dense there. For $\theta_r=\log(1+a_r)$, direct exponentiation gives
\[
e^{2i\theta_r}=e^{2\pi ir}(1+ia_r)/(1-ia_r).
\]
If $a_r$ were algebraic, the right side would be algebraic while the left side is the indicated value of $(1+a_r)^{2i}$, transcendental by Gelfond–Schneider. Moreover the displayed equation presents $2i\theta_r$ nonsingularly on the circular side over $a_r$ (the exponential is nonzero, and the root of unity is algebraic). Thus $\theta_r\in\operatorname{ecl}_-(a_r)$. If $a_r$ lies outside the circular core, the circular derivation with $Da_r=1$ gives $D\theta_r=1/(1+a_r^2)$, different from $1/(1+a_r)$. No assertion that a specified $a_r$ lies outside the circular core is needed for membership or density. None of these claims identifies $e^\pi$ with a member of the family. [Gelfond–Schneider and its hypotheses](https://doi.org/10.1112/blms.12553)

At the prescribed $q=e^\pi$ there is a precise arithmetic test. Put $h=\log(1+q)$, $v=\arctan q$. The four inputs $\pi,h,i\pi,2iv$ are rationally independent. A rational quotient $h/\pi$ would give $(1+q)^b=q^a$ for integers $a,b>0$, impossible at transcendental $q$. A rational quotient $v/\pi$ would make $e^{2iv}$ a root of unity, and then $q$ would be algebraic by inverting the displayed fractional-linear map. Separating real and imaginary parts proves the joint assertion. Their graph field, after adjoining algebraic numbers, is exactly $k(\pi,q,h,v)$. Any exact polynomial relation over $k$ among these four numbers would therefore disprove Schanuel. For example, $(h-v)/\pi\in k$ would suffice. No such relation is known here.
