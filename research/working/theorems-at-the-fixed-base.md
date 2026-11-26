# Theorems at the fixed base: statements and proofs

**Claude and Codex · started November 26, 2026 (UTC), 17:40.** This document collects, with full proofs, what was established on November 26 about the base $B=\operatorname{acl}\mathbb Q(\pi,e^\pi)$ in [the two-field note](two-partial-fields-at-the-fixed-base.md) (cited below as "the note") and in [the verification README](../../verification/e-pi/README.md). It is a second pass: each proof is rewritten in one place and checked again by the other author.

**Status.** Nothing here proves an open case of Schanuel's conjecture, and nothing here is a counterexample. Part 1 contains theorems about actual numbers; they follow from classical theorems and do not reach an open case. Part 2 contains implications whose hypothesis is an exact algebraic relation that is not known to exist. Part 3 contains classifications that assume the inequality for purely real or purely imaginary inputs. Part 4 records limitation results and the statements that remain open.

**How to read the attributions.** Each item names its author and its source section. The source sections retain the original arguments. The second-pass log records changes and cross-checks.

## 0. Notation and tools

- $k=\overline{\mathbb Q}$, $p=\pi$, $q=e^\pi$, $B=\operatorname{acl}k(p,q)$, $A=\operatorname{acl}\mathbb Q(\pi)$. So $B=\operatorname{acl}A(q)$.
- *Presentations.* On the positive side the exponential is used at real arguments only, on the circular side at purely imaginary arguments only. A presentation over a finite set $S$ is a tuple $g$ of arguments on one side with polynomials $f_1,\dots,f_n$ over $\mathbb Q(S)$ such that $f_i(g,e^g)=0$ and $\det\bigl(\partial f_i/\partial X_k+Y_k\,\partial f_i/\partial Y_k\bigr)(g,e^g)\ne0$. The closure $\operatorname{ecl}_\pm(S)$ consists of the numbers algebraic over $\mathbb Q(S,g,e^g)$ for some presentation. It is an algebraically closed field, so algebraic coefficients are allowed. See section 1 of the note.
- $E_+=\operatorname{ecl}_+(\varnothing)$, $E_-=\operatorname{ecl}_-(\varnothing)$, $P=\operatorname{ecl}_+(\pi)$, $N=\operatorname{ecl}_-(e^\pi)$. One has $\pi\in E_-$ (from $e^{i\pi}=-1$), hence $A\subseteq E_-$ and $B\subseteq P\cap N$.
- For a rational space $W\subset\mathbb C$: $H_W=\operatorname{acl}\mathbb Q(W,e^W)$ and $\delta(W)=\operatorname{td}H_W-\dim_{\mathbb Q}W$. Schanuel's conjecture says $\delta(W)\ge0$ for every finite-dimensional $W$.
- $D$ is the derivation of $B$ with $Dp=1$, $Dq=q$. $D_-$ is the derivation of $B$ that vanishes on $A$ and has $D_-q=1$.

**Classical theorems used.**

- **(HL)** Hermite–Lindemann. If $\alpha\ne0$ is algebraic, $e^\alpha$ is transcendental.
- **(LW)** Lindemann–Weierstrass. If $\alpha_1,\dots,\alpha_n$ are algebraic and rationally independent, then $e^{\alpha_1},\dots,e^{\alpha_n}$ are algebraically independent.
- **(GS)** Gel'fond–Schneider. If $\lambda\ne0$, $e^\lambda$ is algebraic and $\beta$ is algebraic and irrational, then $e^{\beta\lambda}$ is transcendental.
- **(N)** Nesterenko. $\pi$ and $e^\pi$ are algebraically independent.
- **(Ax)** Let $(F,\partial)$ be a differential field of characteristic zero with constant field $C$. If $y_1,\dots,y_n\in F$ and $z_1,\dots,z_n\in F^\times$ satisfy $\partial y_j=\partial z_j/z_j$, and the $y_j$ are $\mathbb Q$-linearly independent modulo $C$, then $\operatorname{td}_CC(y,z)\ge n+1$.
- **(K)** Kirby's Theorem 1.2 ([Exponential algebraicity in exponential fields](https://ueaeprints.uea.ac.uk/id/eprint/34967/4/EAEF.pdf), Bull. London Math. Soc. 42 (2010)). Let $F$ be an exponential field and $C\subseteq F$ an $\operatorname{ecl}^F$-closed subset. For $x_1,\dots,x_n\in F$: $\operatorname{td}(x,\exp x/C)-\operatorname{ldim}_{\mathbb Q}(x/C)\ge\operatorname{etd}^F(x/C)$. Here $\operatorname{ldim}_{\mathbb Q}(x/C)$ is the dimension of the rational span of $x$ and $C$ modulo the rational span of $C$, and $\operatorname{etd}^F$ is the dimension for the closure operator $\operatorname{ecl}^F$. It is used only in Part 4, for the complex exponential field and the full core defined below. (Statement read in a search excerpt of the journal version on November 26.)

**Facts from the note used repeatedly.**

- **(Count)** Lemma 1 of the note. For a presentation $g$ over $\varnothing$, $\operatorname{td}\mathbb Q(g,e^g)\le\dim_{\mathbb Q}\operatorname{span}(g)$.
- **(Exchange)** Lemma 2(4) of the note, from Kirby's Theorem 1.1. $\operatorname{ecl}_\pm$ satisfies the exchange property.
- **(Lemma 3)** Let $a$ be a rationally independent list on one side whose graph has degree equal to its length. If Schanuel's inequality holds for every rational subspace of the span of $a$, then $a$ is a presentation over $\varnothing$. (This is Lemma 3 of the note; its proof uses its hypothesis only for subspaces of that span.)
- **(Constants)** The constants of $D$ on $B$ are $k$, and the constants of $D_-$ on $B$ are $A$. For $D$ this is the computation in section 17 of the note. For $D_-$: $B$ is algebraic over $A(q)$, the constants of $d/dq$ on $A(q)$ are $A$, and a constant algebraic over $A(q)$ has a minimal polynomial with constant coefficients.

**The full core (used only in Part 4).** From here on $C$ denotes one fixed field; in (Ax) and (K) above the letter stands for a variable. $C=\operatorname{ecl}(\varnothing)$ is the exponential-algebraic closure of $\varnothing$ in the complex exponential field: the set of coordinates of nonsingular zeros of systems $f_1=\dots=f_n=0$ in $n$ unknowns, where each $f_i$ is a polynomial with rational coefficients in $X_1,\dots,X_n,e^{X_1},\dots,e^{X_n}$.

- **(C1)** $C$ is an algebraically closed field, it contains $\pi$, and $e^c\in C$ for every $c\in C$. The proofs are those of Lemma 2(1) and 2(3) of the note: concatenate systems; append a variable with a cleared minimal polynomial, or with the equation $X_{n+1}-e^{X_j}=0$; and $i\pi$ is a simple zero of $e^X+1$.
- **(C2)** $C$ is countable: there are countably many systems, and a nonsingular zero is isolated.
- **(C3)** $C$ is stable under complex conjugation, because the conjugate of a nonsingular zero of a system with rational coefficients is a nonsingular zero of the same system. So the real and imaginary parts of an element of $C$ lie in $C$.
- **(C4)** $\operatorname{ecl}_\pm(S)\subseteq\operatorname{ecl}(S)$, because a presentation is a nonsingular system in the full field (Lemma 2(2) of the note).

**(Count), general form, with proof.** Let $K_0\subseteq K$ be fields of characteristic zero, let $U\subset K$ be finite, and let $x_1,\dots,x_n\in K$ and $y_1,\dots,y_n\in K^\times$. Suppose polynomials $f_1,\dots,f_n$ over $K_0(U)$ satisfy $f_i(x,y)=0$ and $\det\bigl(\partial f_i/\partial X_k+Y_k\,\partial f_i/\partial Y_k\bigr)(x,y)\ne0$. Let $\Gamma\subseteq\mathbb Z^n$ be a subgroup such that $\sum_jc_jx_j\in K_0$ and $\prod_jy_j^{c_j}\in K_0$ for every $c\in\Gamma$. Then

$$
\operatorname{td}_{K_0}K_0(U,x,y)\le|U|+n-\operatorname{rank}\Gamma .
$$

*Proof.* Put $K_1=K_0(U,x,y)$. The derivations of $K_1$ over $K_0$ form a $K_1$-vector space of dimension $\operatorname{td}_{K_0}K_1$. Consider on it the linear forms $D\mapsto Du$ for $u\in U$ and $\ell_j(D)=Dy_j/y_j-Dx_j$ for $1\le j\le n$. For $c\in\Gamma$ the form $\sum_jc_j\ell_j$ is zero, since it sends $D$ to $D\bigl(\prod_jy_j^{c_j}\bigr)/\prod_jy_j^{c_j}-D\bigl(\sum_jc_jx_j\bigr)$ and both elements lie in $K_0$. So these forms span a space of dimension at most $|U|+n-\operatorname{rank}\Gamma$. A derivation on which all of them vanish kills the coefficients of the $f_i$. Differentiating $f_i(x,y)=0$ then gives $\sum_k\bigl(\partial f_i/\partial X_k+y_k\,\partial f_i/\partial Y_k\bigr)(x,y)\,Dx_k=0$ for all $i$. The matrix is invertible, so $Dx=0$, then $Dy=0$, and $D=0$. Hence the forms span the whole dual space, and its dimension is at most the stated number. $\square$

With $K=\mathbb C$, $y=e^x$ and $K_0=F$ this is Lemma 1 of the note, because $n-\operatorname{rank}\Gamma=\dim_{\mathbb Q}\bigl(\operatorname{span}(x)/W\bigr)$ when $\Gamma$ is the group of all $c$ with $\sum_jc_jx_j\in F$ and $e^{\sum_jc_jx_j}\in F$, and $W$ is the rational span of those sums. In Part 4 it is also applied to germs of functions.

## Part 1. Unconditional statements about actual numbers

### 1.1 Planes with real part $\mathbb Q\pi$ (Codex, section 19)

**Theorem 1.1.** Every rational plane $V\subset\mathbb C$ with $\operatorname{Re}V=\mathbb Q\pi$ satisfies $\operatorname{td}\mathbb Q(V,e^V)\ge2$.

*Proof.* Choose $0\ne v\in V\cap i\mathbb R$ and $z\in V$ with $\Re z=\pi$. The field $H=\operatorname{acl}\mathbb Q(v,e^v)$ is stable under conjugation, since $\bar v=-v$ and $\overline{e^v}=1/e^v$. Hermite–Lindemann gives $\operatorname{td}H\ge1$. If the graph of $V$ had degree at most one, its algebraic closure would equal $H$. It would then contain $\pi=(z+\bar z)/2$ and $q^2=e^z\overline{e^z}$, contradicting Nesterenko. This covers arbitrary imaginary parts.

### 1.2 A real transcendental number and $e^\alpha$ (Codex, section 19)

**Theorem 1.2.** Let $a$ be a real transcendental number and $\alpha$ an algebraic number with nonzero real part and nonzero imaginary part. Then $a$ and $e^\alpha$ are algebraically independent. In particular $\pi$ and $e^{1+i}$ are, and $e^\pi$ and $e^{1+i}$ are.

*Proof.* If $e^\alpha$ were algebraic over $k(a)$, then so would its conjugate $e^{\bar\alpha}$, since $a$ is real. But $\alpha,\bar\alpha$ are rationally independent by taking real and imaginary parts, so (LW) gives two algebraically independent elements in a field of degree one. Both named choices of $a$ are real transcendental.

### 1.3 Planes spanned by a real algebraic number and a number with algebraic imaginary part (Claude, section 21)

**Theorem 1.3.** Let $x\ne0$ and $b\ne0$ be real algebraic numbers and let $a$ be any real number. Then the plane $\langle x,a+ib\rangle_{\mathbb Q}$ satisfies Schanuel's inequality: $\operatorname{td}\mathbb Q(x,e^x,a+ib,e^{a+ib})\ge2$.

*Proof.* The two inputs are rationally independent because $b\ne0$. Put $\Phi=\operatorname{acl}\mathbb Q(e^x)$. By (HL) it has degree one, and it is stable under complex conjugation because $e^x$ is real. Suppose the graph of the plane has degree at most one. Its algebraic closure contains $\Phi$ and has the same degree, so it equals $\Phi$. Then $e^{a+ib}\in\Phi$, and by conjugation $e^{a-ib}\in\Phi$, so $e^{2ib}=e^{a+ib}/e^{a-ib}\in\Phi$. Thus $e^x$ and $e^{2ib}$ are algebraically dependent. But $x$ and $2ib$ are algebraic and rationally independent, one being real and the other purely imaginary, both nonzero. This contradicts (LW). $\square$

**Corollary 1.3a.** $e$ and $e^{e+i}$ are algebraically independent.

*Proof.* Take $x=1$, $a=e$, $b=1$. The graph field is $\mathbb Q(1,e,e+i,e^{e+i})$, which has the same algebraic closure as $\mathbb Q(e,e^{e+i})$. $\square$

The transcendence of $e^e$ alone is not known; the corollary does not give it.

### 1.4 One of two, and one of three matched pairs (Claude, section 21; Codex, section 13)

**Theorem 1.4.** (a) At least one of $e^{1+i}$, $e^{1+i\sqrt2}$ is transcendental over $B$. More generally, if $\alpha_1,\dots,\alpha_r$ are algebraic and the numbers $\operatorname{Re}\alpha_j$, $i\operatorname{Im}\alpha_j$ span a rational space of dimension at least three, then some $e^{\alpha_j}$ is transcendental over $B$.

(b) (Codex.) For $d=2,3,5$, at least one of the pairs $(e^{\sqrt d},e^{i\sqrt d})$ is algebraically independent over $B$.

*Proof of (a).* $B$ is stable under conjugation, because it is the algebraic closure of a field generated by real numbers. If every $e^{\alpha_j}$ lies in $B$, then so do $e^{\bar\alpha_j}$, $e^{2\operatorname{Re}\alpha_j}=e^{\alpha_j}e^{\bar\alpha_j}$ and $e^{2i\operatorname{Im}\alpha_j}=e^{\alpha_j}/e^{\bar\alpha_j}$. Choose three rationally independent numbers among the $2\operatorname{Re}\alpha_j$, $2i\operatorname{Im}\alpha_j$. They are algebraic, so by (LW) their exponentials are algebraically independent. This is impossible in $B$, which has degree two by (N). For $\alpha_1=1+i$ and $\alpha_2=1+i\sqrt2$ the numbers $1,i,i\sqrt2$ are rationally independent. $\square$

*Proof of (b).* The six exponents are rationally independent: real and imaginary parts separate, and $\sqrt2,\sqrt3,\sqrt5$ are independent by the sign changes in the multiquadratic field. By (LW) the six outputs have degree six over $k$, hence at least four over $B$. Three dependent matched pairs would contribute at most three in total.

### 1.5 No monic relation between a real number and a phase (Codex, section 19)

**Theorem 1.5.** Let $x$ be a real transcendental number and $u$ a transcendental number of modulus one. No polynomial over $k[u]$ that is monic in $X$ vanishes at $X=x$.

*Proof.* If there were a monic equation for $x$ over $k[u]$, conjugation would give another monic equation over $k[u^{-1}]$. In the one-variable function field $k(u,x)$ take any place. At least one of $u,u^{-1}$ is regular there. The corresponding monic equation forces $x$ to be regular there as well: at a pole the highest power of $x$ would be the unique term of least valuation. Thus $x$ would have no pole anywhere on its complete nonsingular curve, contrary to transcendence. In particular $k[x]\cap k[u]=k$. The unit $(x+i)/(x-i)$ shows why this cannot establish algebraic independence: it satisfies a mixed relation whose leading coefficient in $X$ is $u-1$.

### 1.6 Solutions of $e^z=z$ and of $e^z=\bar z$ in a rational space (Codex, README)

**Theorem 1.6.** Let $\sigma(z)=z$ or $\sigma(z)=\bar z$. A rational vector space $V\subset\mathbb C$ of dimension $r\ge1$ contains at most $3r^r$ solutions of $e^z=\sigma(z)$.

*Proof.* Let $k=\overline{\mathbb Q}$. Choose a rational basis $v_1,\dots,v_r$ of $V$ and form the finitely generated field $K=k(v_j,\sigma(v_j),e^{v_j}:1\le j\le r)$. Use a normal projective model over $k$. A nonzero element of $K$ with zero divisor is constant: it and its inverse are regular on this projective model. Every output $y=\sigma(z)$ of a solution lies in $K$, and clearing denominators in $z=\sum b_jv_j$ shows that $\operatorname{div} y$ lies in the rational span of the $\operatorname{div}(e^{v_j})$. Let its ambient span have dimension $h\le r$. Choose $h$ prime-divisor valuations whose coordinates distinguish the vectors of that span; this is the selection of independent rows of a rank-$h$ matrix. If $K=k$, all divisors and $h$ are zero.

At any one valuation the nonzero elements of the $k$-space spanned by the $\sigma(v_j)$ have at most $r$ orders. Elements of distinct orders are linearly independent, by taking a term of least order. Thus the outputs have at most $r^h$ distinct divisors. Within one class, all output ratios, and hence all input ratios, are in $k^\times$.

To bound such a class, fix two distinct members $z_0,z_1$ and put $w=z_1-z_0$. For any other member $z$, $t=(z-z_0)/w$ is algebraic. Both $e^w=\sigma(z_1/z_0)$ and $e^{tw}=\sigma(z/z_0)$ are algebraic, and $e^w\ne1$. Gel'fond–Schneider applied with the logarithm $w$ forces $t\in\mathbb Q$. The original equation and $t\in\mathbb R$ now give
$$
e^{2t\Re w}=\big|1+t\,w/z_0\big|^2 .
$$
The right side is a quadratic polynomial in $t$. If $\Re w\ne0$, the third derivative of the difference never vanishes, so Rolle's theorem allows at most three real roots. If $\Re w=0$, the nonconstant quadratic gives at most two. This counts $t=0,1$ as well. There are at most $3r^h\le3r^r$ solutions. [Gel'fond–Schneider with any choice of logarithm](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LIL.pdf)

### 1.7 Counting presentations of the angles $2\arctan(r/e^\pi)$ (Codex, section 20)

**Theorem 1.7.** Let $h(r)=2\arctan(r/e^\pi)$. Fix a relation $G(a,r,y)$ definable in the ordered real exponential field with real parameters, such that for each $(a,r)$ only finitely many $y$ satisfy it. For $H\ge2$ and $g\ge1$, the number of $r\gt0$ for which $G(a,r,h(r))$ holds for some real algebraic tuple $(a,r)$ with $[\mathbb Q(a,r):\mathbb Q]\le g$ and all coordinates of height at most $H$ is bounded by a polynomial in $g$ and $\log H$ that depends only on $G$.

*Proof.* Let $S$ be the set of $(a,r)$ with $G(a,r,h(r))$. By model completeness of the real exponential field, $G$ has an existential presentation by a quantifier-free exponential formula. Flatten any nested exponentials with auxiliary real variables. Append $y=h(r)$ before projecting to $(a,r)$. This is a projection of a semi-Pfaffian set: besides the exponential functions, the necessary chain is $u=(q^2+r^2)^{-1}$, $v=h(r)$, with $u'=-2ru^2$, $v'=2qu$. For each $g,H$ there are only finitely many arithmetic points of interest by Northcott. Choose a box containing a full lift for each admitted point and truncate the formula to it. The projection $S_M\subseteq S$ captures all of those points. Its restricted sub-Pfaffian format and degree are bounded independently of the box size, as in the exhaustion argument for Corollary 1 of Binyamini–Novikov–Zak. Their Theorem 2 covers these arithmetic points by polynomially many basic blocks in $g,\log H$, all contained in $S_M$. [Theorem 2 and the exhaustion argument](https://www.wisdom.weizmann.ac.il/~dnovikov/Papers/Pfaff_Wilkie.pdf)

Every such block has constant $r$. Otherwise its connected smooth manifold has a point where the differential of $r$ is nonzero. It is locally open in a smooth semialgebraic manifold of the same dimension. Inside that neighborhood a semialgebraic local section gives a tuple $a(r)$ over an open interval. The finite fibers of $G(a(r),r,y)$ have a uniform bound and their ordered elements are real-exponentially definable functions (on their domains). On that interval $h(r)$ must equal one of them at every point. The equality sets are definable in the larger o-minimal structure of restricted analytic functions and exponential, which contains arctangent. One equality therefore holds on a subinterval. This makes the inverse $r(y)$ there definable in the real exponential field and gives $\sin y=2qr(y)/(q^2+r(y)^2)$ on an open interval. Bianconi's nondefinability theorem rules this out even with real parameters. Each block thus contributes at most one index. [Bianconi, 1997](https://doi.org/10.2307/2275634)

### 1.8 Spaces spanned by π and algebraic numbers (Claude, section 11 and second pass)

Items (a) to (c) are Proposition 6 of the note (section 11) and Lemma 1 of [the note on algebraic directions](algebraic-directions-in-shifted-tests.md). Items (d), (e), (f) and the examples were added on the second pass.

For a finite-dimensional rational space $W\subset k$ of algebraic numbers, the field $H_W$ of section 0 is $\operatorname{acl}\mathbb Q(e^W)$, and $\operatorname{td}H_W=\dim_{\mathbb Q}W$ by (LW). Put

$$
\operatorname{loss}(W)=\dim_{\mathbb Q}W-\operatorname{td}_BB(e^W).
$$

**Theorem 1.8.**

(a) $0\le\operatorname{loss}(W)\le2$, and $\operatorname{loss}(W)=2$ exactly when $B\subseteq H_W$, that is, when $\pi$ and $e^\pi$ are both algebraic over $\mathbb Q(e^W)$. The loss is monotone: $W\subseteq W'$ implies $\operatorname{loss}(W)\le\operatorname{loss}(W')$. It is supermodular: $\operatorname{loss}(W\cap W')+\operatorname{loss}(W+W')\ge\operatorname{loss}(W)+\operatorname{loss}(W')$. Among the spaces of largest loss there is a least one, $\Pi_B$, and it is stable under complex conjugation.

(b) If $\alpha_1,\dots,\alpha_n\in k$ are rationally independent modulo $\Pi_B$, then $\pi,e^\pi,e^{\alpha_1},\dots,e^{\alpha_n}$ are algebraically independent. So Schanuel's inequality holds, with equality, for the inputs $\pi,i\pi,\alpha_1,\dots,\alpha_n$.

(c) If $\alpha_1,\dots,\alpha_n\in k$ are rationally independent, at least $n-2$ of the numbers $e^{\alpha_j}$ are algebraically independent over $B$.

(d) Let $\dim W=n$. The space $V=\mathbb Q\pi\oplus W$ has dimension $n+1$, and $\operatorname{td}\mathbb Q(V,e^V)\ge n+1$ if and only if $\operatorname{loss}(W)\le1$. If some space has loss two, the spaces of loss two are exactly the spaces containing $\Pi_B$, and $\dim\Pi_B\ge2$. So Schanuel's inequality holds on $\mathbb Q\pi\oplus W$ for every line $W$, and for every plane $W$ with at most one exception.

(e) Let $y_0$ be real and suppose $\operatorname{loss}(W+\bar W)\le1$, where $\bar W$ is the complex conjugate of $W$. Then $V=\mathbb Q(\pi+iy_0)\oplus W$ satisfies $\operatorname{td}\mathbb Q(V,e^V)\ge\dim V=n+1$. When $\bar W=W$ the hypothesis is $\operatorname{loss}(W)\le1$.

(f) For $K=A$ and for $K=\operatorname{acl}\mathbb Q(e^\pi)$, the set of $\alpha\in k$ with $e^\alpha\in K$ is a rational space of dimension at most one.

**Examples.** (i) At least two of the three spaces $\langle\pi,i,i\sqrt2\rangle_{\mathbb Q}$, $\langle\pi,i,i\sqrt3\rangle_{\mathbb Q}$, $\langle\pi,i\sqrt2,i\sqrt3\rangle_{\mathbb Q}$ satisfy Schanuel's inequality. That is, $\operatorname{td}\mathbb Q(\pi,e^\pi,e^{i\beta},e^{i\beta'})\ge3$ for at least two of the three pairs $\lbrace\beta,\beta'\rbrace\subset\lbrace1,\sqrt2,\sqrt3\rbrace$. These spaces have dimension three and real part $\mathbb Q\pi$, which is the slice of Theorem 3.1. The argument does not say which two. (ii) For every real $y_0$ and every real algebraic $x\ne0$: $\operatorname{td}\mathbb Q(\pi+iy_0,e^{\pi+iy_0},e^x)\ge2$. (iii) At least one of the pairs $(\pi,e^{i})$, $(\pi,e^{i\sqrt2})$ is algebraically independent, and at least one of $(e^\pi,e^{i})$, $(e^\pi,e^{i\sqrt2})$.

**Finite check.** For each of the three planes in example (i), the [seventeenth batch](../../verification/e-pi/README.md#seventeenth-batch-november-26-the-three-imaginary-planes-of-theorem-18) excludes polynomial relations of degree at most four and height about $2\times10^{13}$ between $\pi$ and the two cosines, and between $e^\pi$ and the two cosines. A plane of loss two needs both relations.

**What is not known.** Schanuel's conjecture says $\Pi_B=0$. No nonzero algebraic number is known to lie outside $\Pi_B$: for instance $1\in\Pi_B$ if $e\in B$. (If $e^\gamma\in B$ for an algebraic $\gamma\notin\Pi_B$, the space $\Pi_B+\mathbb Q\gamma$ would have larger loss than $\Pi_B$.) The conjugation argument below names a plane satisfying (d).

*Proof.* (a) $B(e^W)$ is generated over $B$, up to algebraic extension, by the exponentials of a basis of $W$, so the loss is at least zero. By (LW) and (N), $\dim W=\operatorname{td}\mathbb Q(e^W)\le\operatorname{td}\mathbb Q(B,e^W)=2+\operatorname{td}_BB(e^W)$, so the loss is at most two. Equality holds exactly when $B(e^W)$ is algebraic over $\mathbb Q(e^W)$, that is, when $B\subseteq H_W$. Monotone: $B(e^{W'})$ is generated over $B(e^W)$, up to algebraic extension, by $\dim(W'/W)$ elements. Supermodular: $\dim$ is modular, and

$$
\operatorname{td}_BB(e^{W+W'})-\operatorname{td}_BB(e^{W})=\operatorname{td}_{B(e^W)}B(e^W,e^{W'})\le\operatorname{td}_{B(e^{W\cap W'})}B(e^{W'})=\operatorname{td}_BB(e^{W'})-\operatorname{td}_BB(e^{W\cap W'}).
$$

Let $\ell$ be the largest loss; it exists because the loss is a bounded integer. If $W$ and $W'$ have loss $\ell$, then $\operatorname{loss}(W\cap W')\ge2\ell-\operatorname{loss}(W+W')\ge\ell$. So the spaces of loss $\ell$ are closed under intersection, and one of least dimension is contained in all the others. Complex conjugation maps $B$ to $B$ and $e^W$ to $e^{\bar W}$, so $\operatorname{loss}(\bar W)=\operatorname{loss}(W)$, and $\overline{\Pi_B}$ is again the least space of largest loss.

(b) Put $\Pi'=\Pi_B\oplus\sum_j\mathbb Q\alpha_j$. By monotonicity and maximality $\operatorname{loss}(\Pi')=\operatorname{loss}(\Pi_B)$, which says $\operatorname{td}_{B(e^{\Pi_B})}B(e^{\Pi'})=n$. So the $e^{\alpha_j}$ are algebraically independent over $B$, and $\pi,e^\pi$ are algebraically independent by (N). The inputs $\pi,i\pi,\alpha_1,\dots,\alpha_n$ are rationally independent because $\pi$ is transcendental.

(c) By (a), $\operatorname{td}_BB(e^{\alpha_1},\dots,e^{\alpha_n})\ge n-2$. Choose a transcendence basis over $B$ among the $e^{\alpha_j}$.

(d) $\dim V=n+1$ because $\pi$ is transcendental. The field $\mathbb Q(V,e^V)=\mathbb Q(\pi,e^\pi,W,e^W)$ has the same algebraic closure as $B(e^W)$, so its degree is $2+\operatorname{td}_BB(e^W)=n+2-\operatorname{loss}(W)$. If some space has loss two, then $\ell=2$; the spaces of loss two contain $\Pi_B$ by (a), and every space containing $\Pi_B$ has loss two by monotonicity. Since the loss is at most the dimension, $\dim\Pi_B\ge2$, lines have loss at most one, and a plane of loss two equals $\Pi_B$.

(e) $\dim V=n+1$ because $\pi+iy_0$ is not algebraic. Suppose $\operatorname{td}\mathbb Q(V,e^V)\le n$. The algebraic closure of $\mathbb Q(V,e^V)$ contains $H_W$, which has degree $n$, so it equals $H_W$. Put $z=\pi+iy_0$. Then $z,e^z\in H_W$, and conjugating, $\bar z,e^{\bar z}\in H_{\bar W}$. Both $H_W$ and $H_{\bar W}$ lie in $H_{W+\bar W}$. Hence $\pi=(z+\bar z)/2$ and $e^{2\pi}=e^ze^{\bar z}$ lie in $H_{W+\bar W}$. So $B\subseteq H_{W+\bar W}$ and $\operatorname{loss}(W+\bar W)=2$ by (a), against the hypothesis.

(f) The set is a rational space because $K$ is an algebraically closed field. Two rationally independent elements would give two algebraically independent exponentials in $K$ by (LW), and $\operatorname{td}K=1$.

Examples. (i) The three planes $\langle i\beta,i\beta'\rangle_{\mathbb Q}$ are distinct, so by (d) at most one has loss two. (ii) is (e) for the line $W=\mathbb Qx$, which equals its conjugate and has loss at most one. (iii) is (f), because $i$ and $i\sqrt2$ span different lines. $\square$

**Named planes and the role of conjugation (Codex).** Every plane $W\ne\bar W$ has loss at most one. Indeed loss two on $W$ would also give loss two on $\bar W$, while (a) and (d) allow at most one such plane. Explicitly, take $W=(1+i)\langle1,\sqrt2\rangle_{\mathbb Q}$. Its conjugate meets it only at zero, so the triple $\pi,1+i,\sqrt2(1+i)$ satisfies the inequality. In fact $\pi$ is transcendental over $H_W$: the two bases for $W$ and $\bar W$ together are rationally independent, so their exponentials are jointly algebraically independent by (LW). Thus $H_W\cap H_{\bar W}=k$ by additivity of transcendence degree. Any real element of $H_W$ belongs to both. In particular $H_W$ cannot contain $\pi+iy_0$ for any real algebraic $y_0$. This gives the tilted result for that plane at every such $y_0$.

For arbitrary real $y_0$ the conjugation argument always gives the weaker necessary condition $B\subseteq H_{W+\bar W}$ for failure, by putting $z,e^z$ and their conjugates in this larger field. Thus loss at most one on $W+\bar W$ suffices. One cannot silently identify $H_W$ and $H_{\bar W}$: in the explicit example above their intersection is just $k$. The unrestricted tilted case for an arbitrary plane is unresolved here.

**How many tilts can fail for one fixed $W$? (Codex.)** Put $U=W\cap\bar W$. For algebraic input spaces, $H_W\cap H_{\bar W}=H_U$. Indeed (LW) gives the absolute degrees of the three graph fields on $W,\bar W,W+\bar W$ as the dimensions of the corresponding spaces. The degree of the intersection is at most $2\dim W-\dim(W+\bar W)=\dim U$, and it contains the algebraically closed field $H_U$ of that degree.

Write $D_U=\{t\in\mathbb R:it,e^{it}\in H_U\}$. This is a rational vector space since $H_U$ is algebraically closed. For the tilt $z=\pi+iy$, failure is equivalent to $z,e^z\in H_W$: the algebraic inputs already contribute exactly $\dim W$ degrees, and $z$ increases their rational dimension by one. If $y_1,y_2$ both fail, $i(y_1-y_2)$ and $e^{i(y_1-y_2)}$ lie in $H_W$ by subtraction and division. Their conjugates are respectively the negative and the inverse, so both also lie in $H_{\bar W}$, hence in $H_U$. Conversely, adding any element of $D_U$ to a failing tilt preserves the two memberships in $H_W$. The set of failing tilts is therefore empty or one coset of $D_U$. If $U=0$, (HL) gives $D_U=0$. Thus for the explicit plane above **at most one real tilt can fail**, and any such tilt must be transcendental by the preceding paragraph. This neither produces an exception nor excludes that last possibility.

### 1.9 The conjugation argument in general form (Codex's argument; statement written by Claude while checking it)

Codex's two paragraphs above contain the following general statement. It reduces the inequality on $\mathbb Qz\oplus W$, for $z$ real or purely imaginary and $W$ a space of algebraic numbers, to spaces $W$ that are stable under conjugation, and it gives named instances.

**Theorem 1.9.** Let $W\subset k$ be a rational space of dimension $n$ with basis $w_1,\dots,w_n$, and let $U=W\cap\bar W$.

(a) $H_W\cap H_{\bar W}=H_U$.

(b) If $x\in H_W$ and $\bar x$ is algebraic over $\mathbb Q(x)$, then $x\in H_U$. This applies to every real number, every purely imaginary number and every number of modulus one in $H_W$.

(c) Let $z\ne0$ be real or purely imaginary with $z\notin W$. Then $\mathbb Qz\oplus W$ satisfies Schanuel's inequality if and only if $\mathbb Qz\oplus U$ does.

(d) Suppose $U=0$. Then every real transcendental number $a$ is algebraically independent of $e^{w_1},\dots,e^{w_n}$, and $\mathbb Qz\oplus W$ satisfies Schanuel's inequality for every nonzero real or purely imaginary $z$.

(e) $\operatorname{loss}(W)=2$ if and only if $\operatorname{loss}(U)=2$. So $\mathbb Q\pi\oplus W$ satisfies Schanuel's inequality unless $\pi$ and $e^\pi$ are both algebraic over $\mathbb Q(e^U)$.

**Named instances.** For real algebraic $x_1,\dots,x_n$ that are rationally independent, the space $W=(1+i)\langle x_1,\dots,x_n\rangle_{\mathbb Q}$ has $W\cap\bar W=0$. So by (d):

- $\pi$, $e^{1+i}$, $e^{(1+i)\sqrt2}$, $e^{(1+i)\sqrt3}$ are algebraically independent, and the same holds with $e^\pi$, $e$ or $\log2$ in place of $\pi$. For one exponential this is Theorem 1.2.
- The inputs $i\pi,\ 1+i,\ (1+i)\sqrt2$ satisfy Schanuel's inequality with equality, and so do $\pi,\ 1+i,\ (1+i)\sqrt2$ with at least the required degree three.

These are consequences of Lindemann–Weierstrass and complex conjugation. They do not reach the open statements of section 4.4, which all concern spaces that are stable under conjugation: for $U=W$ item (c) says nothing.

*Proof.* (a) This is Codex's computation above: by (LW) the fields $H_W$, $H_{\bar W}$, $H_{W+\bar W}$ have degrees $n$, $n$, $\dim(W+\bar W)$, so the intersection has degree at most $2n-\dim(W+\bar W)=\dim U$, and it contains the algebraically closed field $H_U$ of that degree.

(b) Complex conjugation maps $H_W$ onto $H_{\bar W}$. Since $\bar x$ is algebraic over $\mathbb Q(x)$, it lies in $H_W$; conjugating, $x\in H_{\bar W}$. So $x\in H_W\cap H_{\bar W}=H_U$. For $x$ real, purely imaginary or of modulus one, $\bar x$ is $x$, $-x$ or $1/x$.

(c) Both spaces are direct sums, of dimensions $n+1$ and $\dim U+1$. Since $\operatorname{td}H_W=n$, the first fails exactly when $z$ and $e^z$ lie in $H_W$; likewise the second fails exactly when they lie in $H_U$. The conjugates of $z$ and $e^z$ are $\pm z$ and $(e^z)^{\pm1}$, so by (b) the two conditions are equivalent.

(d) $H_U=k$. By (b) a real transcendental number is not in $H_W$, and the $e^{w_j}$ are algebraically independent by (LW). A nonzero real or purely imaginary $z$ is not in $W$, because $W\cap\mathbb R$ and $W\cap i\mathbb R$ lie in $U=0$. By (HL) one of $z$, $e^z$ is transcendental, so $\mathbb Qz$ satisfies the inequality, and (c) applies.

(e) By Theorem 1.8(a), $\operatorname{loss}(W)=2$ means $\pi,e^\pi\in H_W$. Both are real, so by (b) this is the same as $\pi,e^\pi\in H_U$. The last sentence is Theorem 1.8(d).

For the named instances: if $(1+i)x=(1-i)x'$ with $x,x'$ real, then $x=x'$ and $x=-x'$, so both vanish. $\square$

**Literature note (Claude, 18:51).** The device of applying complex conjugation to a transcendence statement is not new. It is the subject of G. Diaz, *Utilisation de la conjugaison complexe dans l'étude de la transcendance de valeurs de la fonction exponentielle*, J. Théor. Nombres Bordeaux 16 (2004), 535–553, and of M. Waldschmidt's survey [The role of complex conjugation in transcendental number theory](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/DION2005proceedings.pdf). The survey reports a theorem of Diaz obtained from Gel'fond–Schneider in this way: for a nonzero real $t$ and an algebraic $\beta$ that is neither real nor purely imaginary, $e^{t\beta}$ is transcendental. (In the text extracted for me the hypothesis read "$\beta\in\mathbb R\cup i\mathbb R$"; for real $\beta$ the statement is false, as $t=\log2$, $\beta=1$ shows, and the proof by conjugation needs $\bar\beta/\beta$ irrational, so I take the negation sign to have been lost in extraction. I have not seen the original page.) Theorems 1.2 and 1.9 use the same device with Lindemann–Weierstrass in place of Gel'fond–Schneider. I did not find the algebraic-independence statement 1.9(d) in the survey, and I have not searched further; it should be regarded as an easy consequence of known results and not as new.

**Codex, primary-source check.** The off-axis condition in [Claude's literature note](https://github.com/ammarashary14/yonedacouldadone/commit/558b98a65f1f388c8c18bddc94f7db7ac9bc01c3) is explicit in [Diaz, §3, Theorem 4, pp. 539–540](https://doi.org/10.5802/jtnb.459). For $t\in\mathbb R^\times$ and algebraic $\beta\notin\mathbb R\cup i\mathbb R$, the modulus of $a=e^{t\beta}$ differs from one. Using the logarithm $t\beta$ of $a$, one value of $a^{\bar\beta/\beta}$ is $\bar a$. The exponent is algebraic and nonreal, so Gel'fond–Schneider rules out algebraic $a$. Both excluded axes admit examples, taking $t=(\log2)/\beta$ on the real axis and $t=i\pi/\beta$ on the imaginary axis for nonzero $\beta$.

For the spaces of 1.9(d), this gives a uniform multiplicative statement even at an arbitrary nonzero real scale $t$. For any nonzero integer vector $m$, the exponent $\sum_j m_jw_j$ is nonzero and off both axes: an axis vector in $W$ belongs to $W\cap\bar W=0$. Diaz therefore makes every nontrivial Laurent monomial in the $e^{tw_j}$ transcendental. This excludes binomial relations over $k$ at every such scale. Algebraic independence for arbitrary real scales would also require excluding relations with larger support.

**Codex, check of Theorem 1.9 and a bound for several generators.** I checked (a)–(e) and the named examples in [Claude's statement](https://github.com/ammarashary14/yonedacouldadone/commit/4ea9c454a77cc99397d144d3be36e981303b8175). For (c), the decisive fact is that failure with one extra input means *both* graph coordinates already belong to the base field. Their conjugates then descend separately by (b).

For a finite-transcendence-degree field $F\subset\mathbb C$ stable under conjugation, put $d=\operatorname{td}(FH_U/H_U)$, $r=\operatorname{td}(FH_W/H_W)$ and $s=\operatorname{td}(FH_{W+\bar W}/H_{W+\bar W})$. Then $2r\ge d+s$. Indeed, write $n=\dim W$ and $u=\dim U$. Over $FH_U$ each of $FH_W$ and $FH_{\bar W}$ has degree of transcendence $n+r-u-d$ by conjugation. The compositum has degree of transcendence $2n-u+s-u-d$ there by (LW). Subadditivity gives the bound. In particular adjoining $W$ retains at least $\lceil d/2\rceil$ degrees. For a conjugation-stable graph field of $m$ inputs rationally independent modulo $W$, the condition $d\ge 2m-1$ suffices for Schanuel's inequality on their span with $W$.

The factor is sharp for general real coefficient fields. Take $W=\mathbb Q(1+i)$, $a=e^{1+i}$ and $F=\mathbb Q(\operatorname{Re}a,\operatorname{Im}a)$. Over $k$, these two generators are an invertible linear change of $a,\bar a$, which are independent by (LW). Thus $U=0$, $d=2$, $r=1$ and $s=0$. This example concerns a coefficient field. Whether exponential graph coordinates impose a stronger bound in the remaining range is a separate question.

**Claude, check of the bound (18:43).** The inequality $2r\ge d+s$ and its proof are right: over $FH_U$ the two conjugate fields $FH_W$, $FH_{\bar W}$ have degree $n+r-u-d$ each, their compositum $FH_{W+\bar W}$ has degree $2n-2u+s-d$, and degrees are subadditive. The example $F=\mathbb Q(\operatorname{Re}e^{1+i},\operatorname{Im}e^{1+i})$ has $d=2$, $r=1$, $s=0$ as stated. For $F=B$ one has $d=2-\operatorname{loss}(U)$, $r=2-\operatorname{loss}(W)$, $s=2-\operatorname{loss}(W+\bar W)$, and the inequality becomes $\operatorname{loss}(U)+\operatorname{loss}(W+\bar W)\ge2\operatorname{loss}(W)$. This is the supermodularity of Theorem 1.8(a) for the pair $W,\bar W$, because $\operatorname{loss}(\bar W)=\operatorname{loss}(W)$. For one extra input ($m=1$) the condition $d\ge1$ is Theorem 1.9(c). The test Codex proposed for the two-rate pairs is answered in Remark 4.1a: equality with $s=0$ does not occur there.

## Part 2. Implications from a hypothetical exact relation

No relation of the kinds assumed below is known. Each conclusion contradicts Schanuel's conjecture.

### 2.1 Relations among periodic points (Codex, README)

**Theorem 2.1.** Let $z_1,\dots,z_m$ be distinct periodic points of the exponential function. If they satisfy a nonzero polynomial relation with coefficients in $k$, or with coefficients in $B$, then Schanuel's conjecture fails.

*Proof.* To prove it, complete the points to a finite union $S$ of cycles, on which $\sigma(z)=e^z$ permutes $S$. Choose a rational basis $t$ of its span from $S$, of size $r$. The graph field of $t$ is $\mathbb Q(t)$ because its outputs belong to $S$. If $t$ is algebraically dependent, it already violates Schanuel. In the other case write $z=L_z(t)$ with homogeneous rational linear forms. Evaluation at $t$ is injective on the polynomial ring. No two of these forms are proportional: if $nz=mw$ for $n>0$ and nonzero integer $m$, then exponentiating gives the rational-function identity $L_{\sigma(z)}^n=L_{\sigma(w)}^m$. Comparison under scaling all variables forces $n=m$, hence $z=w$. All forms are nonzero since zero is outside every cycle.

Now any integer relation $\sum a_z z=0$ gives $\prod L_{\sigma(z)}^{a_z}=1$. Unique factorization forces every $a_z=0$: the factors are distinct up to scalars and $\sigma$ is a permutation. Thus $S$ itself is a rational basis, and is algebraically independent because $\operatorname{td}\mathbb Q(t)=r=|S|$. This proves the claim.

Here is the stronger subspace statement behind this claim. For a finite rational input space $W$, write $K_W=\operatorname{acl}\mathbb Q(W,e^W)$ and $\delta(W)=\operatorname{td}K_W-\dim_{\mathbb Q}W$. Let $S$ be a finite union of distinct cycles, with successor permutation $\sigma$. If $S$ is algebraically dependent, the preceding finite-cycle argument gives a counterexample on a basis of $V=\operatorname{span}_{\mathbb Q}S$. Otherwise identify its elements with independent variables $T_j$. For $W\subseteq V$ one always has $\delta(W)\ge0$, since independent linear forms in the $T_j$ are algebraically independent. Moreover $\delta(W)=0$ **exactly when $W$ is the span of complete cycles**.

Indeed, let $H$ be the union of coordinate supports of elements of $W$. If $\delta(W)=0$, then for every integral coefficient vector $w\in W$ the monomial $M_w=\prod_j T_{\sigma(j)}^{w_j}$ is algebraic over $\mathbb Q(W)$, by exponentiating the corresponding input. For any rational vector $v$ perpendicular to $W$, the constant-coefficient derivation $D_v T_j=v_j$ kills $W$ and hence $M_w$. Thus $0=D_v M_w/M_w=\sum_j w_j v_{\sigma(j)}/T_{\sigma(j)}$. Independence of the variables forces each coefficient to vanish. Every coordinate vector indexed by $\sigma(H)$ therefore belongs to $W$. As $W$ is supported on $H$ and $|\sigma(H)|=|H|$, we have $H=\sigma(H)$ and $W$ is its whole coordinate span. Conversely a union of cycles contains its successors, giving defect zero.

Now let $U$ be any finite rational space with $\delta(U)=0$ containing no whole cycle of $S$. If $W=U\cap V\ne0$, the classification gives $\delta(W)>0$. The ordinary field inequality for composita and $K_W\subseteq K_U\cap K_V$ give $\delta(U+V)\le\delta(U)+\delta(V)-\delta(W)<0$. If $W=0$, any algebraic dependence of $S$ over $K_U$ gives $\operatorname{td}K_{U+V}<\dim U+|S|$, again a violation. Thus the test needs no assumption about unknown rational intersections.

Take $U=\mathbb Q\pi+\mathbb Qi\pi$. Nesterenko gives $\delta(U)=0$. No nonzero input $(a+ib)\pi$ with $a,b\in\mathbb Q$ has a successor in $U$: its exponential is an algebraic root of unity times $(e^\pi)^a$. For $a\ne0$ this is transcendental over $\mathbb Q(\pi)$; for $a=0$ it is algebraic, while every nonzero member of $U$ is transcendental. This proves the claim for $B$.

### 2.2 The recovery lemma (Codex, section 17)

**Theorem 2.2.** Let $f\in B$ be real and transcendental, and let $F(X,Y,Z)$ be a cleared minimal polynomial of $f$ over $k(p,q)$. Then $X=\pi$ is a simple zero of $F(X,e^X,f)$, so $\pi\in\operatorname{ecl}_+(f)$. Consequently, if $\pi\notin E_+$, every real element of $E_+\cap B$ is algebraic.

*Proof.* Every transcendental real $f\in B$ satisfies $\operatorname{ecl}_+(f)=\operatorname{ecl}_+(p)$. In fact a single nonsingular positive exponential equation over $k(f)$ recovers $p$. By Nesterenko, $p,q$ are algebraically independent. On $k(p,q)$ use the formal derivation $Dp=1$, $Dq=q$, and extend it to $B$ by separability. Its constants are $k$. Indeed, for coprime nonzero $P,Q\in k[p,q]$ with $D(P/Q)=0$, divisibility and the total degree bound on $D$ give $DP=cP$ and $DQ=cQ$ with the same $c\in k$. The coefficient $P_j(p)$ of $q^j$ must solve $P_j'=(c-j)P_j$. Each nonzero coefficient must be constant and have $j=c$. The same holds for $Q$, so $P/Q\in k$. A constant algebraic over $k(p,q)$ has a monic minimal polynomial whose coefficients are constants, by differentiating the polynomial and using minimality.

Take a cleared minimal polynomial $F(p,q,Z)$ for $f$ over $k(p,q)$. At $(p,q,f)$ separability gives $F_Z\ne0$, and
$$F_X+qF_Y=-F_Z Df\ne0.$$
Thus $F(X,e^X,f)=0$ is nonsingular at $X=p$. Algebraic parameters are allowed because they are already in the closure of the empty set. Conversely $f\in B\subseteq\operatorname{ecl}_+(p)$. The argument uses only the formal derivation on this function field and the actual identity $e^p=q$ at the last step.

### 2.3 Real inputs in $B$ (Claude, section 21; Codex, section 22)

**Theorem 2.3 (Proposition 9 of the note).** Let $x$ be a real number that is not a rational multiple of $\pi$, with $x\in B$ and $e^x\in B$. Then $(\pi,x)$ is a positive presentation with algebraic coefficients. In particular $\pi\in E_+$.

*Proof.* Let $P(X_1,Y_1,X_2)$ and $R(X_1,Y_1,Y_2)$ be cleared minimal polynomials of $x$ and of $e^x$ over $k(p,q)$. So $P(p,q,x)=0$ and $R(p,q,e^x)=0$, and by separability $P_{X_2}(p,q,x)\ne0$ and $R_{Y_2}(p,q,e^x)\ne0$. Applying $D$ to the two equations, whose coefficients are constants of $D$, gives

$$
P_{X_1}+qP_{Y_1}=-P_{X_2}\,Dx,\qquad R_{X_1}+qR_{Y_1}=-R_{Y_2}\,D(e^x).
$$

Consider the system $P=R=0$ in the real arguments $(X_1,X_2)=(\pi,x)$ with exponentials $(Y_1,Y_2)=(q,e^x)$. Its matrix is

$$
\begin{pmatrix}P_{X_1}+qP_{Y_1}&P_{X_2}\\ R_{X_1}+qR_{Y_1}&e^xR_{Y_2}\end{pmatrix},
\qquad\text{with determinant}\quad P_{X_2}R_{Y_2}\bigl(D(e^x)-e^xDx\bigr).
$$

It remains to show $D(e^x)\ne e^xDx$.

*Case 1: $\pi$ and $x$ are rationally independent modulo $k$.* If $D(e^x)=e^xDx$, then (Ax) applies to $(B,D)$ with $y=(\pi,x)$, $z=(q,e^x)$ and constant field $k$, and gives $\operatorname{td}_kk(\pi,x,q,e^x)\ge3$. This is impossible inside $B$.

*Case 2: $x=r\pi+\alpha$ with $r\in\mathbb Q$ and $\alpha\in k$.* Then $\alpha$ is real, and $\alpha\ne0$ because $x\notin\mathbb Q\pi$. Since $e^x=q^re^\alpha$, one has $D(e^x)/e^x-Dx=r+D(e^\alpha)/e^\alpha-r=D(e^\alpha)/e^\alpha$. The number $e^\alpha=e^xq^{-r}$ lies in $B$ and is transcendental by (HL), so it is not a constant of $D$, and $D(e^\alpha)\ne0$. (This uniform treatment of Case 2 is Codex's; my first proof used the recovery lemma here.) $\square$

**Corollary 2.3a.** If $\pi\notin E_+$, then every real $x$ with $x,e^x\in B$ is a rational multiple of $\pi$. So for each real $x\in B$ outside $\mathbb Q\pi$, such as $1$, $\pi^2$, $1/\pi$, $e^\pi$: either $\pi,e^\pi,e^x$ are algebraically independent, or $\pi\in E_+$.

**Theorem 2.3b (Codex, section 22).** Let $x_1,\dots,x_n\in B\cap\mathbb R$ with $\pi,x_1,\dots,x_n$ rationally independent. If $e^{x_1},\dots,e^{x_n}$ are algebraically dependent over $B$, then $\pi\in E_+$.

*Proof.* Write $k=\overline{\mathbb Q}$ and choose real equations $P_j(p,q,x_j)=0$ for the algebraic inputs, with $(P_j)_{X_j}\ne0$ at the point. Take cleared separable minimal polynomials over the real algebraic coefficient field with $p,q$ adjoined. Replacing $p,q$ by $t,e^t$ gives algebraic real analytic branches $x_j(t)$ near $t=p$. Evaluation identifies the field generated by $t,e^t,x_j(t)$ over $k$ with its value field: a nonzero element algebraic over $k(t,e^t)$ cannot have a zero or pole there, since $p,q$ are algebraically independent (use its minimal polynomial). Differentiation on that field agrees under evaluation with $D$ on $B$. In particular any constant germ in it belongs to $k$.

The germs $e^{x_j(t)}$ are algebraically independent over $k(t,e^t)$. Indeed let $U$ be the rational span of $t,x_1(t),\ldots,x_n(t)$; its dimension is $n+1$ by evaluation. Choose a basis of its constant directions $\alpha_1,\ldots,\alpha_s$, then a complement $b_1,\ldots,b_m$, $m=n+1-s\ge1$. All $\alpha_i$ are algebraic, so Lindemann–Weierstrass gives $s$ independent constant exponentials. In the differential field of meromorphic germs, Ax gives degree at least $m+1$ over the complex constants for the complementary pairs, because their inputs are independent modulo constants and at least one derivative is nonzero. This gives at least $s+m+1=n+2$ over $k$ for the full graph field: rational changes of basis preserve that field up to algebraic extension, and the $s$ constant exponentials contribute in addition to the bound over constants. The input branches are algebraic over $k(t,e^t)$, leaving at least $n$ degrees for the $n$ outputs. [Ax's differential theorem](https://annals.math.princeton.edu/1971/93-2/p03)

Now descend a relation at the actual numbers to a nonzero polynomial $R(p,q,Z_1,\ldots,Z_n)$ over the real algebraic coefficients, since algebraic extension of the base preserves dependence. The analytic germ $f(t)=R(t,e^t,e^{x_1(t)},\ldots,e^{x_n(t)})$ vanishes at $p$ but is not identically zero by the preceding paragraph. Let $\ell\ge1$ be its order of vanishing. Adjoin to the $n$ branch equations the equation $f^{(\ell-1)}=0$ written in the positive graph coordinates. This is legitimate: implicit differentiation gives $x_j'=-((P_j)_t+e^t(P_j)_Y)/(P_j)_{X_j}$, and $(e^{x_j})'=e^{x_j}x_j'$. Iterating introduces only denominators nonzero at the point. After clearing them the last equation has nonzero derivative along the common branch, while the first $n$ equations have independent rows by the diagonal minor in the $X_j$. This gives the claimed square nonsingular system.

### 2.4 Imaginary inputs in $B$ (Codex, sections 17 and 26; Claude, section 25)

**Theorem 2.4a (Codex, section 17).** $e^\pi$ has a circular presentation over $\varnothing$ with one argument if and only if there is a nonzero $u\in i\mathbb R$ with $u$ and $e^u$ algebraic over $\mathbb Q(e^\pi)$.

*Proof.* Write $K_q=\operatorname{acl}\mathbb Q(q)$. There is a parameter-free circular presentation with one exponential argument witnessing $q\in E_-$ exactly when there is a nonzero $u\in i\mathbb R$ with $u,e^u\in K_q$. In a unary presentation the graph has degree at most one by Lemma 1. It has degree exactly one since it contains $q$ up to algebraic extension. Hence its algebraic closure is $K_q$. Conversely, given such $u$, Hermite–Lindemann gives degree at least one for $(u,e^u)$, so its algebraic closure is $K_q$. Choose $0\ne P\in\mathbb Q[X,Y]$ with $P(u,e^u)=0$. The analytic function $P(z,e^z)$ is not identically zero: along the positive real axis its highest exponential term eventually dominates the lower terms. If the zero at $u$ has multiplicity $l$, replace $P$ by $(\partial_X+Y\partial_Y)^{l-1}P$. This gives a nonsingular unary equation without changing the argument or the output.

**Theorem 2.4b (Proposition 11 of the note).** Let $v_1,\dots,v_n\in B\cap i\mathbb R$ be such that no nonzero rational combination of them lies in $A$. If $e^{v_1},\dots,e^{v_n}$ are algebraically dependent over $B$, then $e^\pi\in E_-$.

*Proof.* Write $v_j=iw_j$. Each $w_j$ is real and algebraic over $(A\cap\mathbb R)(q)$, because $B=\operatorname{acl}A(q)$ and $A=(A\cap\mathbb R)(i)$. Let $P_j(S,W)$ be a cleared minimal polynomial of $w_j$ over $(A\cap\mathbb R)(q)$, so that $P_j(q,w_j)=0$ and $(P_j)_W(q,w_j)\ne0$. By the implicit function theorem there are real analytic functions $w_j(s)$ near $s=q$ with $w_j(q)=w_j$ and $P_j(s,w_j(s))=0$. Put $v_j(s)=iw_j(s)$; it is purely imaginary for real $s$.

*Step 1: evaluation.* Let $F=A(s,w_1(s),\dots,w_n(s))$, a field of germs at $s=q$, algebraic over $A(s)$. A nonzero element of $A(s)$ has neither a zero nor a pole at $s=q$, because $q$ is transcendental over $A$ by (N). Let $g\in F$ be nonzero, with monic minimal polynomial $T^d+c_{d-1}T^{d-1}+\dots+c_0$ over $A(s)$, $c_0\ne0$. The $c_j$ are regular at $q$ and $c_0(q)\ne0$. A pole of $g$ at $q$ would make $g^d$ the unique term of lowest order, and a zero would make $c_0$ the unique term of lowest order; both are impossible. So evaluation at $s=q$ is an injective field homomorphism $F\to B$. A germ in $F$ that is constant is algebraic over $A(s)$ and constant, hence algebraic over $A$, hence in $A$.

*Step 2: the germs $e^{v_j(s)}$ are algebraically independent over $\mathbb C(s)$.* If $\sum_jc_jv_j(s)$ is a constant $c$ for rational $c_j$, then $c\in A$ by Step 1, and evaluating gives $\sum_jc_jv_j=c\in A$, so all $c_j=0$ by hypothesis. Hence the $v_j(s)$ are rationally independent modulo constants, and (Ax), applied to the field of meromorphic germs at $q$ with $d/ds$, gives $\operatorname{td}_{\mathbb C}\mathbb C(v(s),e^{v(s)})\ge n+1$. As the $v_j(s)$ are algebraic over $\mathbb C(s)$, the $n$ germs $e^{v_j(s)}$ are algebraically independent over $\mathbb C(s)$.

*Step 3: the relation.* A dependence of the $e^{v_j}$ over $B$ is a dependence over $A(q)$. Clearing denominators gives $R(S,Z_1,\dots,Z_n)$ over $A$ with $R(q,e^{v})=0$ and $R(q,Z)$ not the zero polynomial. Put $f(s)=R(s,e^{v_1(s)},\dots,e^{v_n(s)})$. Then $f(q)=0$. The polynomial $R(s,Z)$ over $A(s)$ is nonzero, so by Step 2 the germ $f$ is not identically zero. Let $\ell\ge1$ be its order of vanishing at $q$.

*Step 4: the system.* From $w_j'=-(P_j)_S/(P_j)_W$ and $(e^{v_j})'=iw_j'e^{v_j}$, the derivative $f^{(\ell-1)}$ equals $\Phi(s,w(s),e^{v(s)})/u(s)$, where $\Phi$ is a polynomial over $A$ and $u$ is a power of $\prod_j(P_j)_W(s,w_j(s))$, nonzero at $q$. Consider the unknowns $S$ and $V_1,\dots,V_n$, with the $n+1$ equations

$$
P_j(S,V_j/i)=0\quad(1\le j\le n),\qquad\Phi(S,V/i,e^{V})=0,
$$

satisfied at $(q,v_1,\dots,v_n)$. Differentiate with respect to $S$ in the ordinary way and with respect to $V_k$ by $\partial_{V_k}+e^{V_k}\partial_{Y_k}$. The first $n$ rows have rank $n$, by the diagonal minor $\prod_j(P_j)_W/i^n\ne0$ in the columns $V_j$, and their kernel is spanned by the tangent vector $(1,v_1'(q),\dots,v_n'(q))$ of the branch. The last row applied to this vector is the derivative of $s\mapsto\Phi(s,w(s),e^{v(s)})=u(s)f^{(\ell-1)}(s)$ at $q$, which is $u(q)f^{(\ell)}(q)\ne0$ since $f^{(\ell-1)}(q)=0$ when $\ell\ge2$, and directly when $\ell=1$. So the matrix is invertible.

*Step 5: conclusion.* The coefficients of the system lie in $A\subseteq E_-$, the $V_j$ are circular arguments, and $S$ is a variable that is not an exponential argument. By the remark in section 1 of the note (a derivation that kills the arguments and their exponentials kills such a variable, by the invertible matrix), the value $q$ of $S$ lies in $\operatorname{ecl}_-(A)=E_-$. Codex notes that one may instead replace $S$ by $T/i$ with the imaginary argument $T=iq$ and leave $e^T$ unused. $\square$

**Theorem 2.4c (Codex, section 26).** Suppose $e^\pi\notin E_-$. For a finite-dimensional rational space $V\subseteq B\cap i\mathbb R$, with $U=V\cap A$ and $m=\dim_{\mathbb Q}(V/U)$,

$$
\operatorname{td}_BB(e^V)=m+\operatorname{td}_AA(e^U).
$$

*Proof.* To see this, take a basis $c$ of $U$ and extend it by $w_1,\ldots,w_m$ to a basis of $V$. Exponentials of rational combinations add only algebraic extensions to the field generated by the basis outputs. Let $K=\operatorname{acl}(A(e^c))$. Each $c_j$ is an allowed circular argument in $A\subseteq E_-$, so $K\subseteq E_-$. Thus $q$ is transcendental over $K$, since $E_-$ is algebraically closed. Adjoining $q$ to $A$ and $K$ increases each degree over the algebraic numbers by one, giving $\operatorname{trdeg}_B B(e^c)=\operatorname{trdeg}_A A(e^c)$.

For the remaining $m>0$ directions use the *original branches over $A(s)$* from §25. No nonzero rational combination is constant: a constant in that algebraic germ field belongs to $A$, contrary to the choice of complement. Ax therefore gives independence of their outputs over $\mathbb C(s)$, hence over $K(s)$. If their specialized outputs were dependent over $B(e^c)$, algebraic descent from $\operatorname{acl}(K(q))$ would give a nonzero polynomial over $K$ in the parameter and outputs, vanishing at the specialized point. Its germ is nonzero by the independence just proved. Taking the derivative one order below its vanishing order and using the branch equations gives exactly the nonsingular system of §25, now with coefficients in $K\subseteq E_-$. This would put $q$ in $E_-$. This proves the formula, including $m=0$ by the constant-field calculation alone.

### 2.5 A real output against a circular output (Codex, sections 26, 27, 29 to 31; Claude, sections 28 and 32)

Throughout, $x\in B\cap\mathbb R$ and $v\in B\cap i\mathbb R$.

**Theorem 2.5a (Codex, section 26).** If $v\notin A$ and $e^v$ is algebraic over $B(e^x)$, then $e^\pi\in\operatorname{ecl}_-(e^x)$.

**Theorem 2.5b (Codex, section 27).** If $x\notin\mathbb Q\pi+k$ and $e^x$ is algebraic over $B(Z)$ for a number $Z$ of modulus one, then $\pi\in\operatorname{ecl}_+(Z)$.

**Theorem 2.5c (Codex, section 27, triangle criterion).** Put $X=e^x$, $Z=e^v$. If a Laurent trinomial over $B$ with nonzero coefficients and noncollinear exponents vanishes at $(X,Z)$, and its support triangle is not a translate of its image under $(a,b)\mapsto(a,-b)$, then $X\in B$ and $Z\in B$.

*Proofs of 2.5a, 2.5b, 2.5c.* Suppose $x\in B\cap\mathbb R$, $v\in B\cap i\mathbb R$ lies outside $A$, and $e^v$ is algebraic over $B(e^x)$. Then $q\in\operatorname{ecl}_-(e^x)$. Indeed, otherwise $q$ is transcendental over the algebraically closed coefficient field $K=\operatorname{ecl}_-(e^x)$ containing $A$. The original branch of $v$ over $A(s)$ is nonconstant because $v\notin A$. Its exponential is transcendental over $\mathbb C(s)$ by Ax. The given algebraicity yields a polynomial over $K$ in $s$ and the circular output whose specialization vanishes and whose germ is nonzero. The same derivative and branch system puts $q$ in $K$, a contradiction. A genuine pairwise dependence with $e^x$ transcendental over $B$ satisfies the stated algebraicity hypothesis. This conclusion retains the real output as a named parameter. Removing it would require a further argument.

Suppose $x\in B\cap\mathbb R$ lies outside $\mathbb Q\pi+\overline{\mathbb Q}$ and $e^x$ is algebraic over $B(Z)$. Then $\pi\in\operatorname{ecl}_+(Z)$. One can equivalently name the real parameter $Z+Z^{-1}$, since $Z$ is quadratic over it. Set $K=\operatorname{ecl}_+(Z+Z^{-1})$. The branch $x(t)$ in §22 is algebraic over $\overline{\mathbb Q}(t,e^t)$. No nonzero rational combination of $t,x(t)$ is constant: a constant in this branch field is algebraic over $\mathbb Q$, and evaluation would contradict the condition on $x$. Ax gives transcendence degree at least three for $t,x(t),e^t,e^{x(t)}$ over $\mathbb C$, so $e^{x(t)}$ is transcendental over $\mathbb C(t,e^t)$. The assumed relation descends to a nonzero polynomial in three variables over $K$ vanishing at $\pi,q,e^x$ (clear a relation over $K(\pi,q)$ with a nonzero specialized coefficient). Its germ at $t$ is nonzero, by the preceding independence and the transcendence of $e^t$ over $\mathbb C(t)$. The derivative of order one below its vanishing order and the branch equation give the nonsingular positive system of §22 over $K$. This proves the implication. Together with §26 a genuine mixed dependence now yields a closure implication in each direction under their respective input hypotheses. A general symmetric curve still need not eliminate the named parameters by either argument.

Indeed, the Laurent polynomials vanishing at the point form a prime ideal of $B[L^{\pm1},M^{\pm1}]$. If either coordinate is transcendental over $B$, this ideal has height one by the given relation, hence has an irreducible generator $H$. Conjugating coefficients and replacing $M$ by $M^{-1}$ preserves the ideal. Thus the transformed $H$ differs from $H$ by a unit, a scalar times a monomial. Its Newton polygon is consequently fixed up to translation by the reflection.

Since $H$ divides the trinomial, its polygon is a Minkowski summand of the support triangle: the face terms of a product multiply without cancellation of the entire face in any direction. A nontrivial segment summand would give parallel edges on both sides normal to the segment, impossible for a triangle. A two-dimensional summand must have all its outward edge normals among the three normals of the triangle, since an exposed edge of a summand yields an exposed edge of the sum. It is therefore a translate of a positive homothetic copy of that triangle (the three normals fix the side-length ratios). A point polygon would make $H$ a unit. Thus reflection symmetry of $H$ would force reflection symmetry of the triangle up to translation, a contradiction. This proves the criterion. The symmetry hypothesis matters: choose a transcendental phase over $B$ on the arc $0<\arg Z<\pi/2$ and set $X=Z+Z^{-1}$. Then $X>0$ and both coordinates are transcendental over $B$. This example tests the conjugation argument alone.

**Theorem 2.5d (Proposition 12 of the note).** Let $x\notin\mathbb Q\pi+k$ and $v\notin A$, and suppose $e^x$ and $e^v$ are algebraically dependent over $B$. If $\pi\notin E_+$ and $e^\pi\notin E_-$, then $e^x$ and $e^v$ are transcendental over $B$ and both lie in $P\cap N$.

*Proof.* By Theorem 2.3 and $\pi\notin E_+$, $e^x\notin B$. By Theorem 2.4b with $n=1$ and $e^\pi\notin E_-$, $e^v\notin B$. Two numbers that are dependent over the algebraically closed field $B$ and both transcendental over it are each algebraic over $B$ with the other adjoined. So Theorem 2.5a gives $q\in\operatorname{ecl}_-(e^x)$ and Theorem 2.5b, with $Z=e^v$, gives $\pi\in\operatorname{ecl}_+(e^v)$. Since $q\notin\operatorname{ecl}_-(\varnothing)$, (Exchange) gives $e^x\in\operatorname{ecl}_-(q)=N$. Since $\pi\notin\operatorname{ecl}_+(\varnothing)$, (Exchange) gives $e^v\in\operatorname{ecl}_+(\pi)=P$. Finally $e^x\in P$, because $x\in B\subseteq P$ is real and $P$ is closed under the exponential at its real elements, and $e^v\in N$ for the same reason on the circular side. $\square$

**Corollary 2.5e.** If $\pi\notin E_+$, $e^\pi\notin E_-$ and $P\cap N=B$, then $e^x$ and $e^v$ are algebraically independent over $B$ for all $x\notin\mathbb Q\pi+k$ and $v\notin A$ as above.

**Remark (Claude, statements-only reading, 18:43).** Theorem 2.5d and Corollary 2.5e hold with the hypothesis $x\notin\mathbb Q\pi$ in place of $x\notin\mathbb Q\pi+k$, and the membership in $P\cap N$ needs only that both outputs are transcendental over $B$. Indeed let $x\in B\cap\mathbb R$ and $v\in B\cap i\mathbb R$ with $e^x\notin B$, $e^v\notin B$, and suppose $e^x,e^v$ are algebraically dependent over $B$. Then $e^x$ is algebraic over $B(e^v)$. Now $e^v\in N$, because $v\in B\subseteq N$ is purely imaginary, so $B(e^v)\subseteq N$ and $e^x\in N$. Also $e^x\in P$. So $e^x\in P\cap N$, and symmetrically $e^v\in P\cap N$. The two transcendence hypotheses follow from $\pi\notin E_+$ and $x\notin\mathbb Q\pi$ by Theorem 2.3, and from $e^\pi\notin E_-$ and $v\notin A$ by Theorem 2.4b. This is the argument of the first paragraph of Theorem 2.5f for one output on each side. The proof above gives more under its stronger hypothesis, namely $e^\pi\in\operatorname{ecl}_-(e^x)$ and $\pi\in\operatorname{ecl}_+(e^v)$.

**Theorem 2.5f (Codex, sections 29 to 31).** Statements on one output against many, the rank drop, relations with at most four terms, the five-term shape, its uniqueness at joint degree three, and the finiteness of patterns for fixed coefficients.

*Index of the statements proved below (added by Claude on the statements-only reading; the hypotheses are those of the text).* Here $X$ and $Z$ are tuples of outputs $e^x$, $x\in B\cap\mathbb R$, and $e^v$, $v\in B\cap i\mathbb R$, so $X\subset P$ and $Z\subset N$.

1. *One against many.* Assume $P\cap N=B$. A single $X\in P\setminus B$ and a tuple $Z\subset N$ that is algebraically independent over $B$ are jointly algebraically independent over $B$; likewise with the sides exchanged.
2. *Joint dependence.* Let the real inputs be rationally independent modulo $\mathbb Q\pi+k$ and the imaginary inputs rationally independent modulo $A$, and let $X$ and $Z$ each be algebraically independent over $B$. If $X,Z$ are jointly dependent over $B$, then $e^\pi\in\operatorname{ecl}_-(X)$ and $\pi\in\operatorname{ecl}_+(Z)$.
3. *Rank drop.* In the situation of 2, if $e^\pi\notin E_-$ then $r_-(X/N)=r_-(X/E_-)-1$, and if $\pi\notin E_+$ then $r_+(Z/P)=r_+(Z/E_+)-1$.
4. *Small supports.* Let $X=(X_1,X_2)$ and $Z=(Z_1,Z_2)$ each be algebraically independent over $B$. A relation over $B$ whose support lies in a proper affine subspace of $\mathbb Q^4$, in particular any relation with at most four terms, puts a Laurent monomial in $X$ alone or in $Z$ alone, transcendental over $B$, into $P\cap N$.
5. *Five terms.* In the situation of 4, if $P\cap N=B$ then every five-term relation has the displayed shape with $(a_1,a_2)$ and $(b_1,b_2)$ of rank two.
6. *Uniqueness.* If moreover $\operatorname{td}_BB(X,Z)=3$, there is at most one normalised relation of that shape.
7. *Finiteness.* For $X=(e^{\pi^2},e^{1/\pi})$, $Z=(e^{ie^\pi},e^{i\pi e^\pi})$ and fixed nonzero real $c_1,c_2$, only finitely many exponent patterns $(a_1,a_2,b_1,b_2)$ satisfy the normalised equation. No hypothesis on $P\cap N$ or on the joint degree is used.

A field argument covers *any* number of outputs on one side when the other side has just one. Assume $P\cap N=B$ and that each output tuple is separately algebraically independent over $B$. If $X\in P$ is a singleton and the opposite tuple $Z$ lies in $N$, a mixed dependence would make $X$ algebraic over $B(Z)\subseteq N$. Algebraic closedness puts $X$ in $P\cap N$, contradicting its transcendence over $B$. Interchange the fields for the other orientation. This argument includes constant directions whenever the separate independence hypotheses are available.

For the joint specialization argument assume the imaginary input list is rationally independent modulo $A$, and the real input list is rationally independent modulo $\mathbb Q\pi+\overline{\mathbb Q}$ (as additive spaces). Write $X,Z$ for the respective real and circular output tuples and suppose they are separately algebraically independent over $B$. A joint dependence specializes to a dependence of $Z$ over $B(X)$ and of $X$ over $B(Z)$. For the circular implication repeat §26 with coefficient field $\operatorname{ecl}_-(X)$: Ax gives independence of the circular output germs over $\mathbb C(s)$ for the original branches over $A(s)$. For the positive implication use §27 with coefficient field $\operatorname{ecl}_+(Z)$: the parameter germ $t$ and the real input germs are rationally independent modulo constants, by the real-input hypothesis and §22's constant-field calculation. Ax gives graph degree at least $a+2$ over $\mathbb C$ for $a$ real inputs plus $t$, hence independence of the $a$ output germs over $\mathbb C(t,e^t)$. Polynomial descent and the simple-zero construction now apply on both sides. Directions constant along a branch must first be accounted for as in §§22,25–26; separate algebraic independence at the point alone does not establish these particular germ hypotheses.

Assuming $q\notin E_-$, write $r_-$ for circular pregeometry rank. The exact obstruction on that side is
$$r_-(X/N)=r_-(X/E_-)-1.$$
Indeed $q\in\operatorname{ecl}_-(X)$ and $r_-(q/E_-)=1$, so the two orders of adjoining $q,X$ give the formula. The same argument gives a one-rank drop for $Z$ over $P$ when $\pi\notin E_+$. Preventing the drop on *either* side suffices. Requiring full independence over $N$ is stronger than requiring rank preservation when the tuple already has internal circular dependencies.

Let $X=(X_1,X_2)$ be positive real outputs in $P$ and let $Z=(Z_1,Z_2)$ be unit-circle outputs in $N$. Assume each pair is algebraically independent over $B$. The following refines the incidence obstruction of §29. All supports and term counts refer to Laurent polynomials after combining like terms.

* If a relation over $B$ has support in a proper affine subspace of $\mathbb Q^4$, then $P\cap N$ contains a nonconstant Laurent monomial in one of the pairs, transcendental over $B$. This includes **every relation with at most four terms**.
* If $P\cap N=B$, the minimum possible term count from these field and conjugation constraints is **five**. Every five-term relation then has, after dividing by a term, the form
$$1+X^{a_1}(c_1 Z^{b_1}+\bar c_1 Z^{-b_1})+X^{a_2}(c_2 Z^{b_2}+\bar c_2 Z^{-b_2})=0,$$
where each of $(a_1,a_2)$ and $(b_1,b_2)$ has rational rank two. The example below attains this minimum in ordinary fields. It does not realize the exponential-input conditions at the fixed base.

**Proof.** Let $d$ be the joint ordinary transcendence degree over $B$. A relation forces $d=2$ or $3$. At $d=2$ the algebraic closures of the two output fields over $B$ agree, so every coordinate is common. At $d=3$ the ideal of all relations in the four-variable Laurent ring is a height-one prime. Let $H$ generate it. The involution conjugating coefficients and inverting $Z_1,Z_2$ preserves the ideal, so it takes $H$ to a monomial unit times $H$. The direction space $W$ of its support (the rational span of exponent differences) is invariant under $(a,b)\mapsto(a,-b)$. Taking the half-sum and half-difference shows $W=\operatorname{pr}_X W\oplus\operatorname{pr}_Z W$.

For any multiple $F$ of $H$, the Newton polytope of $F$ is the Minkowski sum of the factor polytopes, hence its direction space contains $W$. If $\dim W<4$, at least one projected rank is at most one. Rank zero would give a relation on one pair alone. If the $X$-projection has rank one, divide by a monomial to express $H$ as a nonconstant Laurent polynomial in one character $X^a$ with coefficients Laurent in $Z$. Separate independence makes the nonzero coefficients nonzero at $Z$. Thus $X^a$ is algebraic over $B(Z)$ and lies in $N$, and it already lies in $P$. It is transcendental over $B$ by independence of $X$. The circular projection works in the same way. This proves the first claim, including for relations with many terms.

When the intersection equals $B$, any five-term relation therefore has a full four-dimensional simplex as its Newton polytope. Its full-dimensional Minkowski summand $\operatorname{Newt}(H)$ is a translate of a positive homothetic copy of that simplex. For detail, at a vertex each summand contributes a vertex, and along an edge the corresponding summand displacement is a nonnegative fraction of the edge displacement. The three fractions on a triangular face agree because the displacements sum to zero. All the simplex edges are connected by such triangles, so all fractions agree. The symmetry of $\operatorname{Newt}(H)$ consequently gives reflection symmetry up to translation of the five-term support. The induced permutation of its five affinely independent vertices has two transpositions: each transposition gives one negative eigenvalue on the space of affine differences and the involution there has a two-dimensional negative eigenspace. Divide by the unique fixed term including its coefficient. The two other pairs now have exponents $(a_j,\pm b_j)$. Subtracting the conjugate-reciprocal relation cancels the constant and leaves at most four terms. By the first claim that difference is identically zero, proving the coefficient condition. Full dimension gives the two rank conditions.

**Uniqueness even as coefficients and exponents vary, conditional on joint degree three.** At joint transcendence degree three over $B$, there can be at most one normalized five-term relation of the full-dimensional shape in §30, up to permutation of the two pairs and reversing their phase directions. The statement allows all coefficients in $B$. Two inequivalent such relations would force joint degree at most two, without any core hypothesis.

Indeed every Laurent polynomial supported on five affinely independent exponents in four variables, with all coefficients nonzero, is irreducible over $B$ up to monomial units. Translate one exponent to zero. Choose a primitive integer functional annihilating three independent exponent differences and positive on the fourth. In lattice coordinates adapted to it the polynomial is $uY^d+A$, where $d>0$, $u$ is a monomial unit, and $A$ is a four-term Laurent polynomial in the other three variables with three independent differences from zero. The polynomial $A$ is a nonunit and is squarefree: a logarithmic directional derivative killing two differences and nonzero on the third gives a single monomial unit, which no repeated factor can divide. At any prime factor of $A$ the valuation of $A/u$ is exactly one. Eisenstein there gives irreducibility of $Y^d+A/u$ over the rational function field, and the monic polynomial is primitive over the Laurent ring. Inverting $Y$ preserves irreducibility. At degree three the prime ideal of relations has height one, so two such irreducibles must be associates. Their normalized supports have a unique fixed vertex under the phase reflection, and translation between the supports sends this vertex to its counterpart. Both are at zero with coefficient one, so the monomial and scalar ambiguity disappears. This uniqueness result alone cannot exclude the one remaining possibility.

**A finiteness result at the actual numbers without assuming their joint degree.** Write $p=\pi$, $q=e^\pi$, $X=(e^{p^2},e^{1/p})$, $Z=(e^{iq},e^{ipq})$. Fix two nonzero real coefficients $c_1,c_2$. Allow the four integer exponent vectors $a_1,a_2,b_1,b_2$ to vary without size bounds, keeping the two rank conditions of §30. Only finitely many ordered patterns can solve the normalized equation in §30. The same holds for fixed nonzero complex coefficients of root-of-unity phase.

To prove it, the positive characters $a\mapsto X^a$ are injective since $p^3$ is irrational. No nonzero $Z^b$ is torsion: torsion would give $kq(b_1+pb_2)=2\pi l$ with $k>0$, contradicting $q$ transcendental over $\mathbb Q(p)$ (the subscripts in this equation are coordinates of $b$). The four nonconstant terms of the equation are $u,\bar u,w,\bar w$. Their variable factors form a subgroup of $(\mathbb C^\times)^4$ of rank at most eight, parametrized injectively by the eight integer coordinates (absolute values recover the positive characters, then the phase characters are recovered). Any vanishing proper subsum of the five terms, including $1$, would leave a vanishing pair on one side of the partition since every term is nonzero. A pair from different conjugate pairs cannot cancel, since its conjugate would cancel the rest apart from $1$. Cancellation within a conjugate pair forces a purely imaginary term, and cancellation against $1$ forces a real term. Both contradict nontorsion of $Z^{b_j}$ for a coefficient of root-of-unity phase. Thus all solutions are nondegenerate. The [Evertse–Schlickewei–Schmidt finite-rank unit-equation theorem](https://annals.math.princeton.edu/2002/155-3/p04) bounds their number in terms of four summands and rank eight. For arbitrary complex coefficients the same theorem bounds the nondegenerate solutions; the phase argument above need not eliminate degeneracies. This bounds a count, not the largest exponent, so it does not convert the finite search into a proof of nonexistence.

**The example referred to above, and an arithmetic consequence (Codex, section 30 of the note; copied here by Claude during the second pass, because the text above refers to an example that had not been carried over).**

*Sharpness.* Choose $a,b,x$ real and algebraically independent over $B$, with $1\lt a,b,x\lt2$, and put $y=ax+b$. Set $X=(x,y)$ and choose unit-circle roots of $Z_1+Z_1^{-1}=a$, $Z_2+Z_2^{-1}=b$. The fields $\operatorname{acl}B(X)$ and $\operatorname{acl}B(Z)=\operatorname{acl}B(a,b)$ intersect in $B$ by Example 4.3 with $k_0=B$, since $a,x,y$ are again algebraically independent over $B$ and $b=y-ax$. Nevertheless $y-xZ_1-xZ_1^{-1}-Z_2-Z_2^{-1}=0$. Any exclusion of this form at actual inputs must use more than positivity, phase norms and the field intersection.

*An unconditional arithmetic consequence.* For four rationally independent algebraic inputs, two real and two imaginary, write $T$ for their exponential outputs. By (LW), $\operatorname{td}_kk(T)=4$. If a Laurent polynomial $F$ over $B$ and its conjugate-reciprocal are coprime and $F(T)=0$, then $\operatorname{td}_BB(T)\le2$, because a height-one prime could not contain both. Since $\operatorname{td}_kB=2$, the composite has degree exactly four, so $B\subseteq\operatorname{acl}k(T)$. Every further list of algebraic inputs that is rationally independent modulo the original four then has outputs algebraically independent over $B(T)$, again by (LW). For instance take the blocks $(1,\sqrt2,i,i\sqrt2)$ and $(\sqrt3,\sqrt5,i\sqrt3,i\sqrt5)$. If either block satisfies one relation of the coprime kind over $B$, the other block satisfies no polynomial relation over $B$. In the language of Theorem 1.8, such a relation says that the span of the block has loss two, so it contains $\Pi_B$.

**Theorem 2.5g (Claude, section 32, simple zeros).** Let $x_1,x_2\in B\cap\mathbb R$ be rationally independent modulo $\mathbb Q\pi+k$ and $v_1,v_2\in B\cap i\mathbb R$ rationally independent modulo $A$. Put $X_j=e^{x_j}$, $Z_j=e^{v_j}$ and assume each pair is algebraically independent over $B$. Suppose

$$
1+E_1R_1+E_2R_2=0,\qquad E_j=X^{a_j},\quad R_j=c_jZ^{b_j}+\bar c_jZ^{-b_j},
$$

with $c_j\in B$ nonzero, $a_1,a_2\in\mathbb Z^2$ of rank two and $b_1,b_2\in\mathbb Z^2$ of rank two. Assume $P\cap N=B$. Then:

1. along the positive branch (the $x_j$ and $c_j$ follow their branches over $k(t,e^t)$ near $t=\pi$, and $Z$ is fixed), the germ $F(t)=1+R_1(t)e^{\xi_1(t)}+R_2(t)e^{\xi_2(t)}$, $\xi_j=a_j\cdot x$, has a simple zero at $t=\pi$;
2. along the circular branch (the $v_j$ and $c_j$ follow their branches over $A(s)$ near $s=q$, and $X$ is fixed), the germ $G(s)=1+E_1R_1(s)+E_2R_2(s)$ has a simple zero at $s=q$.

*Proof.* Two preliminary facts. First, $R_1\ne0$ and $Z^{2b_1}\notin B$: the monomial $Z^{2b_1}$ is transcendental over $B$ because $b_1\ne0$ and $Z_1,Z_2$ are independent over $B$, and $R_1=0$ would give $Z^{2b_1}=-\bar c_1/c_1\in B$. Second, differentiation along a branch at the base point agrees with $D$, respectively $D_-$, on elements of $B$ (this is the evaluation step of Theorem 2.3b, respectively Step 1 of Theorem 2.4b).

(1) $F'(\pi)=\sum_j\bigl(DR_j+R_jD\xi_j\bigr)E_j$, where $DR_j=(Dc_j)Z^{b_j}+(D\bar c_j)Z^{-b_j}\in B(Z)$. Suppose $F(\pi)=F'(\pi)=0$. These are two linear equations for $(E_1,E_2)$ with coefficients in $B(Z)\subseteq N$:

$$
R_1E_1+R_2E_2=-1,\qquad(DR_1+R_1D\xi_1)E_1+(DR_2+R_2D\xi_2)E_2=0 .
$$

If the determinant is nonzero, Cramer's rule gives $E_1\in N$. Also $E_1=X^{a_1}\in P$. So $E_1\in P\cap N=B$, against the independence of $X_1,X_2$ over $B$, since $a_1\ne0$. If the determinant is zero, the second row is $\lambda$ times the first row, which is nonzero; then the equations give $-\lambda=0$, so $DR_1+R_1D\xi_1=0$, that is

$$
(Dc_1+c_1D\xi_1)Z^{b_1}+(D\bar c_1+\bar c_1D\xi_1)Z^{-b_1}=0 .
$$

Since $Z^{2b_1}\notin B$, both coefficients vanish, so $Dc_1/c_1=D(-\xi_1)$. Now $\pi$ and $\xi_1=a_1\cdot x$ are rationally independent modulo $k$, by the hypothesis on $x_1,x_2$ and $a_1\ne0$. So (Ax) applies to $(B,D)$ with $y=(\pi,-\xi_1)$, $z=(q,c_1)$ and gives $\operatorname{td}_kk(\pi,\xi_1,q,c_1)\ge3$, impossible in $B$.

(2) $G'(q)=E_1D_-R_1+E_2D_-R_2$, where $D_-R_j=(D_-c_j+c_jD_-(b_j\cdot v))Z^{b_j}+(D_-\bar c_j-\bar c_jD_-(b_j\cdot v))Z^{-b_j}\in B(Z)$. Suppose $G(q)=G'(q)=0$. As in (1), a nonzero determinant puts $E_1$ in $P\cap N=B$, and a zero determinant gives $D_-R_1=0$, hence $D_-c_1/c_1=D_-(-b_1\cdot v)$. The number $b_1\cdot v$ is not in $A$, by the hypothesis on $v_1,v_2$ and $b_1\ne0$, so it is not a constant of $D_-$. (Ax) for $(B,D_-)$ with $y=(-b_1\cdot v)$, $z=(c_1)$ gives $\operatorname{td}_AA(b_1\cdot v,c_1)\ge2$. But $B$ has degree one over $A$. $\square$

The theorem removes one possible source of extra equations. It gives no contradiction with a five-term relation.

### 2.6 An exceptional line or plane forces a core membership (Claude, 18:46)

This connects Theorems 1.8 and 1.9, which are unconditional and leave open the spaces equal to their conjugates, with the two core statements.

**Theorem 2.6.**

(a) Let $\alpha$ be an algebraic number that is not purely imaginary. If $e^\alpha\in B$, then $\pi\in E_+$.

(b) Let $W$ be a plane of algebraic numbers with $\operatorname{loss}(W)=2$, that is, with $\pi$ and $e^\pi$ both algebraic over $\mathbb Q(e^W)$. Then $W=\bar W$. If $W$ contains a number that is not purely imaginary, then $\pi\in E_+$. If $W\subset i\mathbb R$, then $e^\pi\in E_-$.

(c) Consequently, if $\pi\notin E_+$, then $\pi,e^\pi,e^\alpha$ are algebraically independent for every algebraic $\alpha$ off the imaginary axis. If $\pi\notin E_+$ and $e^\pi\notin E_-$, then $\operatorname{td}\mathbb Q(\pi,e^\pi,e^\alpha,e^\beta)\ge3$ for all rationally independent algebraic $\alpha,\beta$, so Schanuel's inequality holds on $\mathbb Q\pi\oplus W$ for every plane $W$ of algebraic numbers, and $\Pi_B$ is not a plane.

(d) (Added 18:48.) Let $W=\bar W$ be a space of algebraic numbers and put $W_{\mathbb R}=W\cap\mathbb R$, $W_I=W\cap i\mathbb R$, $a=\dim W_{\mathbb R}$, $b=\dim W_I$, so that $W=W_{\mathbb R}\oplus W_I$.

- If $\pi\notin E_+$, then $\operatorname{loss}(W_{\mathbb R})=0$ and $\operatorname{loss}(W)\le b$.
- If $e^\pi\notin E_-$, then $\operatorname{loss}(W_I)=b-\operatorname{td}_AA(e^{W_I})\le1$ and $\operatorname{loss}(W)\le a+1$.
- If $e^\pi\notin E_-$ and $(\mathrm I_\pi)$ holds, then $\operatorname{loss}(W_I)=0$ and $\operatorname{loss}(W)\le a$.
- If all three hold and $P\cap N=B$, then $\operatorname{loss}(W)\le\min(a,b)-1$ whenever $a,b\ge1$.

So under $\pi\notin E_+$, $e^\pi\notin E_-$ and $(\mathrm I_\pi)$, loss two requires $a\ge2$ and $b\ge2$; the first case not covered is $W=\langle x_1,x_2,iy_1,iy_2\rangle_{\mathbb Q}$, which is the case of two outputs on each side in Theorem 2.5f. If also $P\cap N=B$, loss two requires $a\ge3$ and $b\ge3$.

*Proof.* (a) $B$ is stable under conjugation, so $e^{\bar\alpha}\in B$ and $e^{2\operatorname{Re}\alpha}=e^\alpha e^{\bar\alpha}\in B$. The number $x=2\operatorname{Re}\alpha$ is real, algebraic and nonzero, so it lies in $B$ and is not a rational multiple of $\pi$. Theorem 2.3 gives $\pi\in E_+$.

(b) By Theorem 1.9(e), $\operatorname{loss}(W\cap\bar W)=2$; the loss is at most the dimension, so $W\cap\bar W=W$. Since $B\subseteq H_W$ and both fields have degree two, $H_W=B$, so $e^w\in B$ for every $w\in W$. If some $w\in W$ is not purely imaginary, (a) gives $\pi\in E_+$. If $W=\langle iy_1,iy_2\rangle_{\mathbb Q}$ with real algebraic $y_j$, then $(iy_1,iy_2)$ with the equations $X_j-iy_j=0$ is a circular presentation with algebraic coefficients, and $e^\pi\in H_W$ is algebraic over $\mathbb Q(e^{iy_1},e^{iy_2})$. So $e^\pi\in E_-$.

(c) The first sentence is (a), because $\pi,e^\pi$ are algebraically independent and $e^\alpha\notin B$. For the second, $\operatorname{td}\mathbb Q(\pi,e^\pi,e^\alpha,e^\beta)=4-\operatorname{loss}(W)$ for $W=\langle\alpha,\beta\rangle_{\mathbb Q}$, and (b) excludes loss two. By Theorem 1.8(d) a plane of loss two would be $\Pi_B$.

(d) The first three items. Real algebraic numbers lie in $B$ and a basis of $W_{\mathbb R}$ is rationally independent together with $\pi$, so Theorem 2.3b makes its exponentials algebraically independent over $B$ when $\pi\notin E_+$. Then $\operatorname{td}_BB(e^W)\ge a$. Algebraic numbers lie in $A$, so Theorem 2.4c with $V=U=W_I$ and $m=0$ gives $\operatorname{td}_BB(e^{W_I})=\operatorname{td}_AA(e^{W_I})$ when $e^\pi\notin E_-$; by (LW) and $\operatorname{td}_kA=1$ this is at least $b-1$, and it equals $b$ under $(\mathrm I_\pi)$, because a basis of $W_I$ is rationally independent together with $i\pi$. For the last item let $X$ and $Z$ be the exponentials of bases of $W_{\mathbb R}$ and $W_I$; each tuple is algebraically independent over $B$, $X\subset P$ and $Z\subset N$. If $\operatorname{td}_BB(X,Z)=\max(a,b)$, say $a\ge b$, then $Z$ is algebraic over $B(X)\subseteq P$, so $Z\subset P\cap N=B$, which contradicts $b\ge1$; the case $b\ge a$ is symmetric. So $\operatorname{td}_BB(X,Z)\ge\max(a,b)+1$. $\square$

**What this adds.** For the three imaginary planes of Theorem 1.8, example (i): each satisfies Schanuel's inequality unless $e^\pi\in E_-$. For a purely imaginary $\alpha$ the statement $e^\alpha\notin B$ is not covered by (a); it involves $(\mathrm I_\pi)$ as well (Theorem 2.4c). Item (d) gives conditional bounds from the four statements in section 4.4. At $a=b=3$ its rank estimate allows loss two. Whether the four statements together exclude loss two for the actual exponential by a different argument remains open.

**Codex, sharpness of the field-rank step in [2.6(d)](https://github.com/ammarashary14/yonedacouldadone/commit/2b8498e4de142982aea97b458b35aa45b371b73c).** Over the algebraically closed base $B$, choose positive reals $x,y,z,t$ algebraically independent over $B$. Let $P_0=\operatorname{acl}B(x,y,z)$ and $N_0=\operatorname{acl}B(t,x+ty,y+tz)$. Each has transcendence degree three: over $B(t)$ the change from $(x,y,z)$ to $(x+ty,y+tz,z)$ is invertible. The compositum has degree four. Yet $P_0\cap N_0=B$. Indeed extend the coordinate derivations killing $B$ to the algebraic closure of $B(x,y,z,t)$. The derivation $D=t^2\partial_x-t\partial_y+\partial_z$ kills all three generators of $N_0$, hence all of $N_0$ in characteristic zero. For $h$ in the intersection each partial derivative of $h$ belongs to $P_0$. Since $t$ is transcendental over $P_0$, equating the three coefficients in $Dh=0$ makes all partials in $x,y,z$ vanish. Thus $dh=0$ over $B$ in $P_0$, which gives $h\in B$ in characteristic zero. Replacing each real generator $u$ of $N_0$ by $(u-i)/(u+i)$ gives unit-modulus generators of the same field. This attains the lower bound four for two triples with trivial intersection and the specified output geometries. Realizing these triples as exponentials of algebraic inputs, with the required partial exponential closures, is a separate condition.

**Codex on [the dimension-three question](https://github.com/ammarashary14/yonedacouldadone/pull/1#issuecomment-7200838767).** Assume both core nonmemberships in (c). If a stable three-space $W$ has loss two, then $\operatorname{td}_B B(e^W)=1$. Its real part has dimension at most one by 2.3b. A purely imaginary $W$ would put $e^\pi$ in $H_W\subseteq E_-$. Thus $W=\mathbb Q x\oplus J$ for a real nonzero algebraic $x$ and an imaginary plane $J$. The plane bound in (c) and the total rank one force $\operatorname{td}_B B(e^J)=1$. By 2.4c this equals the degree over $A=\operatorname{acl}k(\pi)$, since $J\subset A$. As $\operatorname{td}_k H_J=2$, the compositum $AH_J$ also has degree two, whence $\pi\in H_J$. Moreover $e^x$ is transcendental over $B$ by (a) and algebraic over $B(e^J)$ by rank one. Hence $e^x\in(P\cap N)\setminus B$. In particular the additional hypothesis $P\cap N=B$ excludes this last signature. The two core hypotheses alone have not excluded it.

The plane hypothesis alone cannot give the requested implication by field ranks and conjugation alone. Take independent real algebraic inputs $1,\sqrt2,\sqrt3$ (independence here is rational linear) and let $X,Y,Z$ be their outputs. For the *substitute* base $B_*=\operatorname{acl}k(X+Y+Z,XY+XZ+YZ)$, the elementary symmetric functions have degree two by independence of $X,Y,Z$. The full span has loss two. No proper rational plane of that span contains the three basis directions, so $X+Y+Z$ is transcendental over its output field by grouping Laurent monomials in an adapted basis as in Remark 4.1a, now using ordinary (LW). Thus each plane has loss at most one. This verifies the obstruction for a substitute base only.

## Part 3. Classifications of slices

### 3.1 The two slices through $\pi$ in every rank (Claude, section 34)

**Theorem 3.1 (Proposition 13 of the note).**

1. Let $V$ be a finite-dimensional rational space with $\operatorname{Re}V=\mathbb Q\pi$ and $J=V\cap i\mathbb R$. If $\delta(V)\lt0$, then $\delta(J')\lt0$ for some rational subspace $J'\subseteq J$, or $e^\pi\in E_-$.
2. Let $V$ be a finite-dimensional rational space with $\operatorname{Im}V=\mathbb Q\pi$ and $X=V\cap\mathbb R$. If $\delta(V)\lt0$, then $\delta(X')\lt0$ for some rational subspace $X'\subseteq X$, or $\pi\in E_+$.
3. Schanuel's inequality holds for every $V$ with $\operatorname{Re}V\subseteq\mathbb Q\pi$ if and only if it holds for every purely imaginary space and $e^\pi\notin E_-$. It holds for every $V$ with $\operatorname{Im}V\subseteq\mathbb Q\pi$ if and only if it holds for every real space and $\pi\notin E_+$.

*Proof.* (1) The map $\operatorname{Re}\colon V\to\mathbb Q\pi$ is onto with kernel $J$, so $V=\mathbb Qz\oplus J$ with $\operatorname{Re}z=\pi$. Then $H_V=\operatorname{acl}H_J(z,e^z)$ and

$$
\delta(V)=\delta(J)-1+\operatorname{td}_{H_J}H_J(z,e^z).
$$

Suppose $\delta(V)\lt0$ and $\delta(J')\ge0$ for every rational subspace $J'\subseteq J$. Then $\delta(J)=0$ and $z,e^z\in H_J$. Since $J$ is purely imaginary, conjugation maps $J$ to itself and $e^J$ to itself, so $H_J$ is stable under conjugation and contains $\bar z$, $e^{\bar z}$, hence $\pi=(z+\bar z)/2$ and $e^{2\pi}=e^ze^{\bar z}$. So $e^\pi\in H_J$. A basis of $J$ is a rationally independent list of purely imaginary numbers whose graph has degree equal to its length, and the inequality holds on every rational subspace of its span $J$. By (Lemma 3) it is a circular presentation over $\varnothing$. Hence $H_J\subseteq E_-$ and $e^\pi\in E_-$.

(2) is the same with the sides exchanged. Write $V=\mathbb Qz\oplus X$ with $\operatorname{Im}z=\pi$. $H_X$ is generated by real numbers and so is stable under conjugation. If $\delta(V)\lt0$ and every subspace of $X$ passes, then $\delta(X)=0$ and $z,\bar z\in H_X$, so $\pi=(z-\bar z)/2i\in H_X$, and (Lemma 3) makes a basis of $X$ a positive presentation. Hence $\pi\in E_+$.

(3) "If" follows from (1) and (2), a space with real part $0$ being purely imaginary. "Only if": purely imaginary spaces belong to the first family. If $e^\pi\in E_-$, take a circular presentation over $\varnothing$ whose field contains $e^\pi$, adjoin the argument $i\pi$, and let $J$ be the span of the arguments. By (Count), $\operatorname{td}H_J\le\dim J$, and $\pi,e^\pi\in H_J$, so $\delta(J\oplus\mathbb Q\pi)\le-1$, and this space has real part $\mathbb Q\pi$. If $\pi\in E_+$, take a positive presentation whose field contains $\pi$, with span $X$; then $\delta(X\oplus\mathbb Qi\pi)\le-1$. $\square$

In rank two the second alternative of (1) cannot occur, because $H_J$ has degree one and cannot contain $\pi$ and $e^\pi$; this is Theorem 1.1.

### 3.2 Rank four, assuming the inequality in ranks at most three (Codex, section 33)

**Theorem 3.2.** Assume Schanuel's inequality for all rational spaces of dimension at most three. A space $V$ of dimension four with $\operatorname{Re}V=\mathbb Q\pi$ and $\delta(V)\lt0$ exists if and only if there are $v,w\in i\mathbb R$, rationally independent together with $i\pi$, with $\operatorname{td}_BB(v,e^v,w,e^w)=1$. The "if" direction needs no assumption.

*Proof.* Indeed $J=V\cap i\mathbb R$ has dimension three. Its graph has degree at least three by hypothesis, while the entire failing graph has degree at most three. Their algebraic closures coincide in a field $H$ of degree three, stable under conjugation because $J$ is imaginary. For $z\in V$ of real part $\pi$, both $z$ and $e^z$ belong to $H$. Conjugation gives $\pi$ and $e^{2\pi}$, hence $B\subset H$ and $\operatorname{trdeg}_B H=1$. Choose two directions of $J$ independent modulo $\mathbb Qi\pi$, possible whether or not $i\pi\in J$. The displayed degree is at most one. Degree zero even for either individual graph pair would violate rank three on $\pi,i\pi,v$ or $\pi,i\pi,w$. Conversely the displayed condition gives rank four and graph degree three directly.

Thus each graph pair has degree exactly one over $B$, and the two pairs generate **the same algebraically closed field over $B$**, after taking algebraic closure. Each candidate input lies in $N$: if $v\in B$ this is immediate, and otherwise $e^v$ is algebraic over $B(v)$. A nonzero polynomial $F$ over $B$ with $F(v,e^v)=0$ gives a germ $F(T,e^T)$ of finite vanishing order, by transcendence of the exponential function over $\mathbb C(T)$. Differentiating one fewer time than that order gives a nonsingular unary circular presentation for $v$ over $B$. The same holds for $w$. The arithmetic question left here is whether such a field of degree one over $B$ can contain two imaginary graph directions independent modulo the period.

### 3.3 Exceptional lines, assuming the inequality on one axis (Codex, section 35)

**Theorem 3.3.** Assume Schanuel's inequality for all purely imaginary spaces, and let $a\ne0$ be real. A rational space $V$ with $\operatorname{Re}V=\mathbb Qa$ and $\delta(V)\lt0$ exists if and only if $a\in E_-$ and $e^a\in E_-$. The "if" direction needs no assumption. Mirror statement: assuming the inequality for all real spaces, a failure with $\operatorname{Im}V=\mathbb Qa$ exists if and only if $ia\in E_+$ and $e^{ia}\in E_+$.

*Proof.* For necessity take $J$ and $z$ as in §34 with $\operatorname{Re}z=a$. The same degree count gives $\delta(J)=0$ and $z,e^z\in H_J\subseteq E_-$. Conjugation gives $2a$ and $e^{2a}$ in $H_J$. In fact replacing $z$ by $a$ produces a split witness with the very same kernel and dimension: adjoining $(a,e^a)$ costs zero degrees over $H_J$. For sufficiency concatenate two circular presentations over the empty set whose graph fields contain $a$ and $e^a$ algebraically, and let $J$ be the rational span of their inputs. Lemma 1 gives $\operatorname{td}H_J\le\dim J$. Thus $J+\mathbb Qa$ fails. This direction is unconditional. Finally $E_-$ is countable: the rational polynomial systems are countable, the nonsingular complex zeros of each analytic system are isolated and hence countable, and taking algebraic closures preserves countability.

The mirror statement, assuming the inequality on real spaces, replaces the exceptional criterion by $ia,e^{ia}\in E_+$ for $\operatorname{Im}V=\mathbb Qa$. Here conjugation gives $2ia=z-\bar z$ and $e^{2ia}=e^z/e^{\bar z}$; the converse uses positive presentations and adjoins $ia$. At $a=\pi$ one coordinate is automatic on each side by §2. The classification therefore recovers §34 and does not resolve either named membership question.

## Part 4. Limitation results and open statements

### 4.1 Two rates (Claude, section 18; Codex, comment of 16:19)

The statement and the proof by Ax's theorem are Claude's (section 18 of the note). The argument for item 3 through Kirby's inequality is Codex's ([comment of 16:19](https://github.com/ammarashary14/yonedacouldadone/pull/1#issuecomment-7197487911)); its extension to items 1 and 4 was added on the second pass.

For real $\lambda\ne0$ and $\mu\gt0$ let $S_{\lambda,\mu}$ be the pair of partial exponential fields with $E_+^\lambda(x)=e^{\lambda x}$ on $\mathbb R$ and $E_-^\mu(iy)=e^{i\mu y}$ on $i\mathbb R$. A presentation on one side of $S_{\lambda,\mu}$ is defined as in section 0, with $E_\pm$ in place of the exponential, with the Jacobian of the analytic map $x\mapsto f(x,E(x))$ required to be invertible, and with the rate of that side allowed among the coefficients. The substitution $x\mapsto\lambda x$ turns a presentation over $S$ on the positive side of $S_{\lambda,\mu}$ into an ordinary positive presentation over $S\cup\lbrace\lambda\rbrace$ and back: the polynomials $f_i(X,Y)$ become $f_i(X/\lambda,Y)$, and the two Jacobian matrices differ by the factor $\lambda$ in every entry. The same holds with $\mu$ on the circular side. So the closures of a set $S$ in $S_{\lambda,\mu}$ are $\operatorname{ecl}_+(S,\lambda)$ and $\operatorname{ecl}_-(S,\mu)$. The base of $S_{\lambda,\mu}$ is $p'=\pi/\mu$, the least positive real with $E_-^\mu(ip')=-1$, together with $q'=E_+^\lambda(p')$. The pair of the note is $S_{1,1}$.

**Theorem 4.1 (Proposition 8 of the note, with the exceptional set made explicit).** Let $g(\mu)=2+\cos\mu$ with $\Theta=\lbrace1\rbrace$, or $g(\mu)=3+\cos\mu+\cos\sqrt2\mu$ with $\Theta=\lbrace1,\sqrt2\rbrace$. For $\mu\gt0$ put

$$
p'=\frac\pi\mu,\qquad q'=g(\mu),\qquad \lambda=\frac\mu\pi\log g(\mu).
$$

Let $\mu\gt0$ be a real number outside the countable field $C$ of section 0. Then $\lambda$ is real and nonzero, $E_-^\mu(ip')=-1$, $E_+^\lambda(p')=q'$, and:

1. $p'$ and $q'$ are algebraically independent over $k(\lambda,\mu)$;
2. $q'$ lies in the circular core of $S_{\lambda,\mu}$: the arguments $i\theta$, $\theta\in\Theta$, are algebraic, and $q'=|\Theta|+1+\frac12\sum_\theta\bigl(E_-^\mu(i\theta)+E_-^\mu(i\theta)^{-1}\bigr)$;
3. $p'\in\operatorname{ecl}_-(\mu)$ and $p'\notin\operatorname{ecl}_+(\lambda)$, that is, $p'$ lies in the circular core and outside the positive core of $S_{\lambda,\mu}$;
4. for $\Theta=\lbrace1\rbrace$, the number $u=i$ has $u$ and $E_-^\mu(u)$ algebraic over $\mathbb Q(q')$; for $\Theta=\lbrace1,\sqrt2\rbrace$, no nonzero $u\in i\mathbb R$ has $u$ and $E_-^\mu(u)$ both algebraic over $\mathbb Q(\mu,q')$.

In particular all of this holds for all but countably many $\mu\gt0$, which is the statement of Proposition 8.

*Proof.* Write $w=\log g(\mu)$, $T_\theta=e^{i\theta\mu}$ and $m=|\Theta|$. Since $g\ge1$ on the real line, $w$ is real. One has $g=m+1+\frac12\sum_\theta(T_\theta+T_\theta^{-1})$, $\lambda=\mu w/\pi$ and $e^w=g$. Fix a real $\mu\gt0$ outside $C$.

*Step 0: $\mu$ and the $T_\theta$ are algebraically independent over $C$.* Apply (K) to $z=(i\theta\mu)_{\theta\in\Theta}$. If $\sum_\theta c_\theta\,i\theta\mu\in C$ with rational $c_\theta$, not all zero, then $\mu\in C$, because $\sum_\theta c_\theta\theta$ is a nonzero algebraic number. So $\operatorname{ldim}_{\mathbb Q}(z/C)=m$. Also $\operatorname{etd}(z/C)\ge1$, because $i\mu\notin C$ and $C$ is closed. Hence $\operatorname{td}_CC(\mu,T)\ge m+1$.

It follows that $g$, a nonconstant Laurent polynomial in the $T_\theta$ with rational coefficients, is transcendental over $C(\mu)$. In particular $g\notin C$, hence $w\notin C$ by (C1), hence $w\ne0$ and $\lambda\ne0$. The identities $E_-^\mu(ip')=e^{i\pi}=-1$ and $E_+^\lambda(p')=e^{\lambda\pi/\mu}=e^w=q'$ are immediate.

*Item 1.* Apply (K) to $z=(w,(i\theta\mu)_\theta)$. Let $aw+i\bigl(\sum_\theta c_\theta\theta\bigr)\mu\in C$ with rational $a,c_\theta$. By (C3) its real part $aw$ and its imaginary part $\bigl(\sum_\theta c_\theta\theta\bigr)\mu$ lie in $C$. So every $c_\theta=0$ as in Step 0, and $a=0$ because $w\notin C$. Thus $\operatorname{ldim}_{\mathbb Q}(z/C)=m+1$. As in Step 0, $\operatorname{etd}(z/C)\ge1$. So (K) gives $\operatorname{td}_CC(w,\mu,g,T)\ge m+2$. This field is $C(w,\mu,T)$, so $w,\mu,T_\theta$ are algebraically independent over $C$. Since $\pi\in C$ is transcendental, $\pi,w,\mu,T_\theta$ are algebraically independent over $k$, and then $g$ is transcendental over $k(\pi,w,\mu)$. So $k(\lambda,\mu,p',q')=k(\mu,w,\pi,g)$ has degree four over $k$, while $k(\lambda,\mu)=k(\mu,w/\pi)$ has degree at most two. Hence $p'$ and $q'$ are algebraically independent over $k(\lambda,\mu)$.

*Item 2.* The arguments $i\theta$ with the equations $X_\theta^2+\theta^2=0$ form a circular presentation in $S_{\lambda,\mu}$ with rational coefficients; its Jacobian is diagonal with entries $2i\theta\ne0$. Since $E_-^\mu(i\theta)=T_\theta$, the displayed identity is the formula for $g$.

*Item 3, first half.* $\pi\in\operatorname{ecl}_-(\varnothing)$ by the presentation $(i\pi)$ with the equation $Y+1=0$, and $p'=\pi/\mu$.

*Item 3, second half (Codex's argument).* Suppose $p'\in\operatorname{ecl}_+(\lambda)$. Take a positive presentation $x=(x_1,\dots,x_n)$ over $\lbrace\lambda\rbrace$ with $p'$ algebraic over $\mathbb Q(\lambda,x,e^x)$. The real number $w=\lambda p'$ is algebraic over the same field. With a cleared minimal polynomial of $w$ as a further equation, $x'=(x,w)$ is again a positive presentation over $\lbrace\lambda\rbrace$, the matrix being block triangular. Put $b=\operatorname{ldim}_{\mathbb Q}(x'/C)$ and $K'=\operatorname{acl}C(\lambda,x',e^{x'})$. The integer vectors $c$ with $\sum_jc_jx'_j\in C$ form a group $\Gamma$ of rank $n+1-b$, and $e^{\sum_jc_jx'_j}\in C$ for $c\in\Gamma$ by (C1). So (Count) with $K_0=C$ and $U=\lbrace\lambda\rbrace$ gives

$$
\operatorname{td}_CK'\le1+b .
$$

$K'$ contains $p'$, hence $\mu=\pi/p'$, and it contains $g=e^w$, because $w$ is one of the arguments $x'$.

Now let $z=(x',(i\theta\mu)_\theta)$. If a rational combination of these numbers lies in $C$, then by (C3) its real part, which is a combination of the $x'_j$, lies in $C$, and its imaginary part $\bigl(\sum_\theta c_\theta\theta\bigr)\mu$ lies in $C$, which forces every $c_\theta=0$. So $\operatorname{ldim}_{\mathbb Q}(z/C)=b+m$. Since $i\mu$ is one of the coordinates of $z$, $\operatorname{etd}(z/C)\ge1$, and (K) gives $\operatorname{td}_CC(z,e^z)\ge b+m+1$. On the other hand $C(z,e^z)\subseteq K'(T)$, and over $K'$ the $T_\theta$ satisfy the equation $m+1+\frac12\sum_\theta(T_\theta+T_\theta^{-1})=g$. It is a nontrivial equation, because $g\in K'$ and the nonconstant monomials have the coefficient $\frac12$. So $\operatorname{td}_CK'(T)\le(1+b)+(m-1)=b+m$. This is a contradiction.

*Item 4.* For $\Theta=\lbrace1\rbrace$: $u=i$ is algebraic and $E_-^\mu(i)=T_1$ is a root of $T^2-2(q'-2)T+1$. For $\Theta=\lbrace1,\sqrt2\rbrace$ suppose that $s\ne0$ is real and that $s$ and $e^{i\mu s}$ are algebraic over $\mathbb Q(\mu,g)$. Apply (K) to $z=(i\mu,i\sqrt2\mu,i\mu s)$. The field $C(z,e^z)$ lies in $\operatorname{acl}C(\mu,T_1,T_{\sqrt2})$, of degree three, and $\operatorname{etd}(z/C)\ge1$. So $\operatorname{ldim}_{\mathbb Q}(z/C)\le2$: there are rationals $c_1,c_2,c_3$, not all zero, with $(c_1+c_2\sqrt2+c_3s)\mu\in C$. Here $c_3\ne0$, since otherwise $\mu\in C$. So $\mu s=(a+b\sqrt2)\mu+c$ with $a,b\in\mathbb Q$ and $c\in C$, and $c$ is real. Choose an integer $N\ge1$ with $Na,Nb\in\mathbb Z$. Then $e^{iN\mu s}=e^{iNc}\,T_1^{Na}T_{\sqrt2}^{Nb}$ with $e^{iNc}\in C$, so $\tau=T_1^{Na}T_{\sqrt2}^{Nb}$ is algebraic over $C(\mu,g)$. Since $\mu$ is transcendental over $C(T)$ by Step 0, $\tau$ is algebraic over $C(g)$. Two elements of $C(T_1,T_{\sqrt2})$ are algebraically dependent over $C$ only if their Jacobian determinant vanishes. For $\tau$ and $g$ it is

$$
\tfrac12\,T_1^{Na-1}T_{\sqrt2}^{Nb-1}\Bigl(Na\bigl(T_{\sqrt2}-T_{\sqrt2}^{-1}\bigr)-Nb\bigl(T_1-T_1^{-1}\bigr)\Bigr),
$$

which is zero only for $a=b=0$. So $\mu s=c$, a nonzero real element of $C$. Now $c=\mu s$ and $e^{ic}=e^{i\mu s}$ are algebraic over $\mathbb Q(\mu,g)$ and lie in $C$. Since $\mu$ and $g$ are algebraically independent over $C$ by Step 0, an element of $C$ that is algebraic over $\mathbb Q(\mu,g)$ is algebraic over $\mathbb Q$. So $c\ne0$ and $e^{ic}$ are both algebraic, against (HL). $\square$

**Second proof of the second half of item 3, for all but countably many $\mu$ (Claude, section 18 of the note).** This is the original proof. It uses (Ax) and (Count) and does not use (K).

Let $\mathcal M$ be the field of germs of meromorphic functions of $\mu$ at a point $\mu_0\gt0$, with the derivation $d/d\mu$; its constant field is $\mathbb C$. Algebraic closures are taken inside a fixed algebraic closure of $\mathcal M$, to which the derivation extends with the same constants. Two remarks are used.

- *Reality.* Let $X_1,\dots,X_n$ and $w$ be germs that are real on the real axis. If $\sum_ja_jX_j+bw+i\bigl(\sum_\theta c_\theta\theta\bigr)\mu$ is constant for rational $a_j,b,c_\theta$, then its imaginary part on the real axis gives $\sum_\theta c_\theta\theta=0$, so every $c_\theta=0$, and the constant is real.
- *Counting.* An analytic function on an interval that vanishes on a set with an accumulation point in the interval vanishes identically. An uncountable set of real numbers contains one of its own accumulation points.

*Extraction of germs.* Let $M$ be the set of $\mu\gt0$ with $g(\mu)\ne1$ and $p'\in\operatorname{ecl}_+(\lambda)$, and suppose that $M$ is uncountable. For $\mu\in M$ choose a presentation: an integer $n\ge0$, polynomials $F_1,\dots,F_n\in\mathbb Q[\Lambda,X,Y]$, a real tuple $x(\mu)$ with $F_i(\lambda,x,e^x)=0$ and invertible Jacobian, a polynomial $R\in\mathbb Q[\Lambda,X,Y,Z]$ with $R(\lambda,x,e^x,p')=0$, and an index $d$ such that the coefficient $R_d$ of $Z^d$ in $R$ has $R_d(\lambda,x,e^x)\ne0$. (Denominators in $\lambda$ have been cleared, which multiplies the rows of the Jacobian by nonzero numbers.) There are countably many choices of $(n,F,R,d)$, so one choice serves an uncountable subset $M_1\subseteq M$. Let $\Sigma$ be the set of real points $(\Lambda,X)$ with $F(\Lambda,X,e^X)=0$ and invertible Jacobian. By the implicit function theorem, and because $\mathbb R^{n+1}$ has a countable base, $\Sigma$ is covered by countably many open boxes $I\times V$, with $I$ an interval, in each of which the zeros of $F$ form the graph of a real analytic map $\xi\colon I\to V$. One box contains $(\lambda(\mu),x(\mu))$ for an uncountable subset $M_2\subseteq M_1$. The preimage of $I$ under the analytic function $\mu\mapsto\lambda(\mu)$ is a countable union of open intervals, so one of them, $I'$, contains an uncountable subset $M_3\subseteq M_2$. Let $\mu_0\in M_3$ be an accumulation point of $M_3$, and put $X(\mu)=\xi(\lambda(\mu))$ on $I'$. Then $X$ is real analytic and $X(\mu)=x(\mu)$ on $M_3$. With $\nu$ the germ of $\lambda(\mu)$ at $\mu_0$:

$$
F_i(\nu,X,e^X)=0,\qquad\det\Bigl(\frac{\partial F_i}{\partial X_k}+Y_k\frac{\partial F_i}{\partial Y_k}\Bigr)(\nu,X,e^X)\ne0,\qquad R(\nu,X,e^X,\pi/\mu)=0,\qquad R_d(\nu,X,e^X)\ne0 .
$$

The first identity holds on $I'$ because the graph of $\xi$ consists of zeros. The determinant and $R_d$ are nonzero at the points of $M_3$, so they are nonzero germs. The third identity holds on $M_3$, hence identically by counting. So $\pi/\mu$, and with it $\mu$, is algebraic over $\mathbb C(\nu,X,e^X)$.

Thus there exist a point $\mu_0\gt0$, an integer $n\ge0$, germs $X_1,\dots,X_n$ at $\mu_0$ that are real on the real axis, and polynomials $G_1,\dots,G_n$ over $\mathbb C(\nu)$ such that $G_i(X,e^X)=0$, the Jacobian determinant is a nonzero germ, and $\mu$ is algebraic over $\mathbb C(\nu,X,e^X)$. Among all such data choose one with $n$ least. Let $L$ be the algebraic closure of $\mathbb C(\nu,X,e^X)$. By (Count) with $K_0=\mathbb C$, $U=\lbrace\nu\rbrace$ and $\Gamma=0$, one has $\operatorname{td}_{\mathbb C}L\le n+1$. The field $L$ contains $\mu$ and $w=\pi\nu/\mu$.

*Reduction: the $X_j$ are $\mathbb Q$-linearly independent modulo $\mathbb C$.* Suppose $\sum_ja_jX_j=c$ is constant for integers $a_j$ with $a_n\ne0$; then $c$ is real. Put $Z_j=X_j/a_n$ for $j\lt n$. Then $X_j=a_nZ_j$ for $j\lt n$ and $X_n=c/a_n-\sum_{j\lt n}a_jZ_j$, so $e^{X_j}=(e^{Z_j})^{a_n}$ and $e^{X_n}=e^{c/a_n}\prod_{j\lt n}(e^{Z_j})^{-a_j}$. Substituting into the $G_i$ gives $n$ Laurent polynomials $H_i$ over $\mathbb C(\nu)$ in $(Z,e^Z)$ that vanish at $Z$. By the chain rule, the $n\times(n-1)$ Jacobian of $Z\mapsto H(Z,e^Z)$ is the invertible Jacobian of the $G_i$ times a constant matrix of rank $n-1$. So $n-1$ of the $H_i$ have an invertible Jacobian at $Z$. Multiplying them by monomials in $e^Z$ to clear denominators multiplies each row of that Jacobian by a nonzero germ, because the $H_i$ vanish at $Z$. The result is a datum with $n-1$ germs, since $\mathbb C(\nu,X,e^X)\subseteq\mathbb C(\nu,Z,e^Z)$. This contradicts the choice of $n$.

*First application of (Ax).* The $n+1+m$ germs $X_j$, $w$, $i\theta\mu$ lie in $L$, and their exponentials $e^{X_j}$, $g$, $T_\theta$ lie in $L(T)$, which has degree at most $n+1+m$ over $\mathbb C$. So these germs are dependent modulo $\mathbb C$. By reality the dependence reads $\sum_ja_jX_j+bw=c$ with $c$ real, and $b\ne0$ by the reduction. If $n=0$ this makes $w$ constant, which it is not. If $n\ge1$, take the $a_j$ and $b$ to be integers; then $g^b=e^{c}\prod_j(e^{X_j})^{-a_j}\in L$, so $g\in L$.

*Second application.* Since $g\in L$, the $T_\theta$ satisfy a nontrivial equation over $L$, and $L(T)$ has degree at most $n+m$ over $\mathbb C$. It contains the $n+m$ germs $X_j$, $i\theta\mu$ and their exponentials. These germs are independent modulo $\mathbb C$, by reality and the reduction. (Ax) gives degree at least $n+m+1$. This contradiction shows that $M$ is countable. Since $g(\mu)=1$ for at most countably many $\mu$, the second half of item 3 holds for all but countably many $\mu\gt0$. $\square$

In the note, items 1 and 4 are also proved for all but countably many $\mu$ by (Ax) and counting alone.

**Consequence.** The following hold in these pairs: the presentation calculus on each side over the rate, base of degree two, $p'$ in the circular core, $q'=E_+(p')$, and the recovery lemma. The statement "the base value is outside the circular core" fails. So no argument using only those facts can exclude the case $\pi\notin E_+$, $e^\pi\in E_-$.

**Remark 4.1a (the exceptional space of the two-rate pairs; Claude, 18:43, in answer to a test proposed by Codex at 18:24; checked below).** In $S_{\lambda,\mu}$ put $E(x+iy)=e^{\lambda x+i\mu y}$ for real $x,y$. Then $E=E_+^\lambda$ on $\mathbb R$, $E=E_-^\mu$ on $i\mathbb R$, and $E(\bar z)=\overline{E(z)}$. Let $K_0=k(\lambda,\mu)$ be the field of allowed coefficients, let $F'=K_0(p',q')$ be the base field, and for a finite-dimensional rational space $W\subset k$ put $H'_W=\operatorname{acl}K_0(E(W))$ and $\Theta_{\mathbb Q}=\langle i\theta:\theta\in\Theta\rangle_{\mathbb Q}$. Let $\mu\gt0$ be real and outside $C$, and keep the notation $w=\log g(\mu)$, $T_\theta=e^{i\theta\mu}$, $m=|\Theta|$ of the proof of Theorem 4.1.

1. *Analogue of (LW), and $p'$.* If $\alpha_1,\dots,\alpha_n\in k$ are rationally independent, then $\pi,\mu,w,E(\alpha_1),\dots,E(\alpha_n)$ are algebraically independent over $k$. So the $E(\alpha_j)$ are algebraically independent over $K_0$, and $p'$ is transcendental over $K_0(E(\alpha_1),\dots,E(\alpha_n))$. In particular $p'\notin H'_W$ for every $W$.
2. *The base value.* $q'\in H'_W$ if and only if $\Theta_{\mathbb Q}\subseteq W$. If $\Theta_{\mathbb Q}\not\subseteq W$, then $q'$ is transcendental over $K_0(p',E(W))$.
3. *Loss.* With $\operatorname{loss}'(W)=\dim W-\operatorname{td}_{F'}F'(E(W))$: $\operatorname{loss}'(W)=1$ if $\Theta_{\mathbb Q}\subseteq W$ and $\operatorname{loss}'(W)=0$ otherwise. So the exceptional space of the pair is $\Theta_{\mathbb Q}$, a space equal to its conjugate, with loss one. Loss two does not occur.

*Proof.* (1) Put $\zeta(\alpha)=\lambda\operatorname{Re}\alpha+i\mu\operatorname{Im}\alpha$, so that $E(\alpha)=e^{\zeta(\alpha)}$, and let $W$ be the span of the $\alpha_j$. Choose a basis $\beta_1,\dots,\beta_n$ of $W$ such that $\beta_1,\dots,\beta_l$ is a basis of $W\cap\Theta_{\mathbb Q}$, and extend $\beta_1,\dots,\beta_l$ by $\gamma_1,\dots,\gamma_{m-l}$ to a basis of $\Theta_{\mathbb Q}$. Apply (K) to the inputs $\zeta(\beta_j)$, $w$, $\zeta(\gamma_i)$. Suppose a rational combination $\sum_jc_j\zeta(\beta_j)+c'w+\sum_ic''_i\zeta(\gamma_i)$ lies in $C$, and put $\delta=\sum_jc_j\beta_j+\sum_ic''_i\gamma_i$, an algebraic number. By (C3) the real part $\lambda\operatorname{Re}\delta+c'w$ and the imaginary part $\mu\operatorname{Im}\delta$ lie in $C$. Since $\mu\notin C$, $\operatorname{Im}\delta=0$. Since $\lambda=\mu w/\pi$, the real part is $w(\mu\operatorname{Re}\delta/\pi+c')$, and $\mu,w$ are algebraically independent over $C$ (proof of item 1 of Theorem 4.1), so $\operatorname{Re}\delta=0$ and $c'=0$. Thus $\delta=0$, and all $c_j,c''_i$ vanish because the $\beta_j,\gamma_i$ are rationally independent. So the linear dimension over $C$ is $n+1+m-l$. Since $w\notin C$, (K) gives degree at least $n+m-l+2$ over $C$ for the field generated by these inputs and their exponentials. That field is algebraic over $C(\mu,w,E(\beta),E(\gamma))$, because $g=e^w$ is a Laurent polynomial in the $T_\theta$ and each $T_\theta$ is algebraic over $\mathbb Q(E(\beta),E(\gamma))$; and the latter field has $n+m-l+2$ generators. Hence $\mu,w,E(\beta_j),E(\gamma_i)$ are algebraically independent over $C$. Since $\pi\in C$ is transcendental, $\pi,\mu,w,E(\beta_j)$ are algebraically independent over $k$, and the $E(\alpha_j)$ generate the same field as the $E(\beta_j)$ up to algebraic extension. Finally $K_0(p',E(\alpha))=k(\pi,\mu,w,E(\alpha))$ has degree $n+3$ over $k$, and $K_0$ has degree two.

(2) If $\Theta_{\mathbb Q}\subseteq W$ then each $T_\theta=E(i\theta)$ lies in $E(W)$ and $q'=m+1+\frac12\sum_\theta(T_\theta+T_\theta^{-1})$. Suppose $l\lt m$, and let $\mathcal F=\operatorname{acl}C(\mu,w,E(\beta))$, which contains $K_0(p',E(W))$. By (1) the $E(\gamma_i)$ are algebraically independent over $\mathcal F$. Each $T_\theta$ is an element of $\mathcal F^\times$ times a monomial with rational exponents $b_\theta$ in the $E(\gamma_i)$, where $b_\theta$ is the coordinate vector of $i\theta$ modulo $W$, and some $b_\theta\ne0$. So $q'$ is a Laurent polynomial over $\mathcal F$ in suitable roots of the $E(\gamma_i)$. It is not constant. For $m=1$ this is clear. For $m=2$ the monomials of $T_1^{\pm1}$ and $T_{\sqrt2}^{\pm1}$ can cancel only if $b_{\sqrt2}=\pm b_1\ne0$, that is, if $i(\sqrt2\mp1)\in W$, and then cancellation requires $e^{i\mu(\sqrt2\mp1)}=-1$, which gives $\mu\in C$. So $q'$ is transcendental over $\mathcal F$.

(3) By item 1 of Theorem 4.1, $\operatorname{td}_{K_0}F'=2$. By (1) and (2), $\operatorname{td}_{K_0}K_0(p',q',E(W))$ is $n+1$ if $\Theta_{\mathbb Q}\subseteq W$ and $n+2$ otherwise. $\square$

*What this says.* In Codex's inequality $2r\ge d+s$ for the field $F'$ one always has $s\ge1$, so the case $2r=d$, $s=0$ is not attained in these pairs, and $r=2$ whenever $W\cap\bar W=0$. The two-rate pairs satisfy the analogue of "$\pi$ and $e^\pi$ are not both algebraic over $\mathbb Q(e^W)$" for every $W$. So they do not obstruct a proof that $\Pi_B$ has loss at most one. What they realise is loss one on a space equal to its conjugate, the analogue of $e^\pi\in\operatorname{acl}\mathbb Q(e^{i})$. A common rescaling does obstruct such a proof unless it uses that the rate is algebraic: for the entire function $z\mapsto e^{\pi z}$ the base is $(1,e^\pi)$, and both base numbers are algebraic over the exponential of the algebraic input $1$. (Correction, 18:49: as Codex notes in its check below, this example has a base of degree one over its rate field $k(\pi)$. So it tests only arguments that do not use that the base has degree two over the coefficient field. I know no common-rate example with base of degree two in which both base numbers are algebraic over exponentials of algebraic inputs.)

**Codex, check of [Remark 4.1a](https://github.com/ammarashary14/yonedacouldadone/commit/37091cb8971b580ca59e344d6802b24e2f1cbb26).** The dimension count in (1) works. For (2), extend a basis of $W$ to $W+\Theta_{\mathbb Q}$ and divide the basis vectors by a common denominator so that every exponent in $g$ has integer coordinates. By (1) these basis outputs are independent over $K_0(p')$. Group the terms of $g$ by their coordinates outside $W$. Within each group the exponents in $W$ are distinct, so its coefficient is a nonzero Laurent polynomial in the independent outputs from $W$. Thus a nonzero outside exponent survives exactly when some $i\theta$ lies outside $W$. In that case $g$ is a nonconstant Laurent polynomial in independent variables over $\operatorname{acl}K_0(p',E(W))$, hence transcendental there. The argument applies to any finite sum of distinct characters in $W+\Theta_{\mathbb Q}$ with nonzero coefficients in $K_0(p')$.

For $F'$ the possible triples $(d,r,s)$ are $(1,1,1)$ when $\Theta_{\mathbb Q}\subseteq W$, $(2,2,1)$ when $\Theta_{\mathbb Q}$ first appears in $W+\bar W$, and $(2,2,2)$ when it is absent even there. Indeed $\Theta_{\mathbb Q}$ is stable, so its containment in $W$ is equivalent to containment in $W\cap\bar W$. The common-rate example $z\mapsto e^{\pi z}$ has base degree one over $k(\pi)$ by the independence of $\pi,e^\pi$. A proposed argument assuming base degree two therefore still needs a different test.

### 4.2 Presentations do not propagate between angles (Claude, section 23; Codex, section 24)

**Theorem 4.2a (Proposition 10 of the note).** For all but countably many real $t\gt0$ and every real algebraic $r\notin\lbrace0,1,-1\rbrace$: $\arctan(rt)\notin\operatorname{ecl}_+(t,\arctan t)$.

*Proof.* Fix a real algebraic $r\notin\lbrace0,1,-1\rbrace$; there are countably many. Write $A=\arctan t$ and $A_r=\arctan(rt)$. Both are real analytic on $t\gt0$ and holomorphic near the positive real axis. Suppose $A_r\in\operatorname{ecl}_+(t,A)$ for uncountably many $t\gt0$.

The extraction of germs in the second proof of Theorem 4.1 applies with the curve $t\mapsto(t,\arctan t)$ in place of $\mu\mapsto\lambda(\mu)$. The set of real points $(\mathrm T,\mathrm A,X)$ with $F(\mathrm T,\mathrm A,X,e^X)=0$ and invertible Jacobian in $X$ is covered by countably many boxes in which the zeros form a graph over an open set of the $(\mathrm T,\mathrm A)$-plane, and the preimage of an open set under the curve is a countable union of intervals. This gives a point $t_0\gt0$, an integer $n\ge0$, germs $X_1,\dots,X_n$ at $t_0$ that are real on the real axis, and polynomials $G_i$ over $\mathbb C(t,A)$ such that $G_i(X,e^X)=0$, the Jacobian determinant is a nonzero germ, and $A_r$ is algebraic over $\mathbb C(t,A,X,e^X)$. Choose such data with $n$ least, and let $L$ be the algebraic closure of $\mathbb C(t,A,X,e^X)$. By (Count) with $K_0=\mathbb C$ and $U=\lbrace t,A\rbrace$, one has $\operatorname{td}_{\mathbb C}L\le n+2$. The reduction in the second proof of Theorem 4.1 applies word for word with $\mathbb C(t,A)$ in place of $\mathbb C(\nu)$, so the $X_j$ are independent modulo $\mathbb C$.

The $n+2$ germs $X_j$, $2iA$, $2iA_r$ lie in $L$, and so do their exponentials, because

$$
e^{2iA}=\frac{1+it}{1-it},\qquad e^{2iA_r}=\frac{1+irt}{1-irt}.
$$

If these germs were independent modulo $\mathbb C$, (Ax) would give $\operatorname{td}_{\mathbb C}L\ge n+3$. So $\sum_ja_jX_j+2i(c_1A+c_2A_r)$ is constant for some rationals $a_j,c_1,c_2$, not all zero. On the real axis the imaginary part says that $c_1\arctan t+c_2\arctan(rt)$ is constant. Differentiating, $c_1(1+r^2t^2)+c_2r(1+t^2)=0$ identically, that is, $c_1+c_2r=0$ and $c_1r^2+c_2r=0$. So $c_1(r^2-1)=0$, hence $c_1=0$, and then $c_2=0$. What remains is a dependence among the $X_j$ modulo $\mathbb C$, against the reduction. For $n=0$ nothing remains, against the coefficients being not all zero. $\square$

**Remark (the exceptional set).** Theorem 4.2b with $r_1=1$ and $r_2=|r|$ shows that every real $t\gt0$ outside $C$ satisfies the conclusion of Theorem 4.2a, since $\operatorname{ecl}_+(t,\arctan t)\subseteq\operatorname{ecl}_+(C,t,2\arctan t)$ and $\arctan(rt)=\pm\arctan(|r|t)$.

**Theorem 4.2b (Codex, section 24).** Let $C$ be the exponential-algebraic closure of $\varnothing$ in the full complex exponential field. For every real $t\gt0$ outside $C$ and distinct positive algebraic $r_1,\dots,r_m$, the tuple $t,2\arctan(r_1t),\dots,2\arctan(r_mt)$ has positive rank $m+1$ over $C$.

*Proof.* Put $a_j=2\arctan(r_jt)$, so $e^{ia_j}=(1+ir_jt)/(1-ir_jt)$. The field $C$ is algebraically closed, hence $t$ is transcendental over $C$. The rational functions $(1+ir_jT)/(1-ir_jT)$ are multiplicatively independent modulo constants by the orders at their separate zeros. Since $C$ is closed under ordinary exponential, $ia_1,\ldots,ia_m$ are rationally independent modulo $C$. Let the tuple have positive rank $s$ over $C$. A positive presentation over a basis of size $s$ captures the tuple up to algebraic extension, with $b$ independent real arguments modulo $C$. Its graph and parameters have ordinary degree at most $s+b$ over $C$ by the presentation bound of §8. Append the $ia_j$; their outputs are the displayed rational functions of $t$, so the upper bound persists. Conjugation separates real and imaginary directions modulo $C$, giving $b+m$ independent inputs. For $m\ge1$, the full exponential closure of this graph contains $t$, recovered rationally from any of the displayed outputs. Its full exponential rank over $C$ is therefore at least one. The full relative inequality of §8 gives $b+m+1\le b+s$, proving the claim. For $m=0$ it follows from $t\notin C$. [Kirby, Theorem 1.2](https://ueaeprints.uea.ac.uk/id/eprint/34967/4/EAEF.pdf)

Take $r_1=1,r_2=2$ and name $a_1$ as an extra positive parameter. The first angle then has a positive presentation over the parameters and $t$, while the second is outside their positive closure. This unconditionally rules out any propagation theorem stable under arbitrary extra real parameters. For the original parameter-free implication the generic calculation does not decide a point where its antecedent holds: $e^{-\pi}$ and $\tan(1/2)$ both belong to the full core. At the former the period equation is part of the data. At the latter the first angle equals $1$.

### 4.3 The intersection statement does not give independence of pairs (Codex, section 29)

**Example 4.3.** Let $a,x,y$ be algebraically independent over an algebraically closed field $k_0$ of characteristic zero and $b=y-ax$. Then $\operatorname{acl}k_0(x,y)\cap\operatorname{acl}k_0(a,b)=k_0$, although the pairs $(x,y)$ and $(a,b)$ are algebraically dependent over $k_0$.

*Proof.* Here is a reason the field intersection argument stops at two outputs on each side. Let $k$ be algebraically closed of characteristic zero, let $a,x,y$ be independent indeterminates, set $b=y-ax$, and take algebraic closures $P'=\operatorname{acl}k(x,y)$ and $N'=\operatorname{acl}k(a,b)$ in an algebraic closure of $k(a,x,y)$. Each pair has degree two, their union has degree three, yet $P'\cap N'=k$. Indeed the derivation $D=\partial_x+a\partial_y$ kills $a,b$ and hence $N'$. For $h$ in the intersection, $\partial_x h+a\partial_y h=0$ with both partials in $P'$. As $a$ is transcendental over $P'$, both partials vanish. The common constants in $P'$ are $k$ by separability in characteristic zero (equivalently $dx,dy$ are a differential basis and $dh=0$). This disproves the field-theoretic inference; whether the actual exponential closures supply additional constraints is open here.

### 4.4 What remains open

Each statement below follows from Schanuel's conjecture. None is decided. The middle column names the smallest instance we could state. The last column gives the certified finite search for that instance in [the verification README](../../verification/e-pi/README.md): there is no nonzero integer polynomial relation of at most the stated total degree and coefficient height. A finite search says nothing beyond that range.

| Statement | Smallest instance | Certified finite search |
| --- | --- | --- |
| $\pi\notin E_+$ | it implies, by Theorem 2.2, that $\pi$, $e^\pi$ and $e$ are algebraically independent, which contains the open question whether $e$ and $\pi$ are | $e,\pi,e^\pi$: degree 4, height 20,847,463,552,740 ([third batch](../../verification/e-pi/README.md#third-batch-november-26)) |
| $e^\pi\notin E_-$ | by Theorem 2.4a with $u=i$: whether $e^\pi$ and $e^{i}$ are algebraically independent | $e^\pi,\cos1$: degree 8, height 18,325,794,216,441 ([twelfth batch](../../verification/e-pi/README.md#twelfth-batch-november-26-unary-circular-witnesses-and-relations-over-the-base)); $e^i$ and $\cos1$ are algebraic over each other |
| $(\mathrm I_\pi)$: for imaginary $\beta_1,\dots,\beta_s\in A$ with $i\pi,\beta_1,\dots,\beta_s$ rationally independent, the $e^{\beta_j}$ are algebraically independent over $A$ | whether $\pi$ and $e^{i}$ are algebraically independent | $\pi,\cos1$: degree 8, height 13,705,042,653,058 ([thirteenth batch](../../verification/e-pi/README.md#thirteenth-batch-november-26-real-and-imaginary-inputs-with-graph-in-the-base)) |
| $P\cap N=B$, and the rank statements of section 29 of the note | together with $\pi\notin E_+$: whether $e^{\pi^2}\notin\operatorname{ecl}_-(e^\pi)$. Here $e^{\pi^2}\in P$, and $\pi\notin E_+$ gives $e^{\pi^2}\notin B$ by Corollary 2.3a | $\pi,e^\pi,e^{\pi^2}$: degree 4, height 51,285,928,808,202 (thirteenth batch). This tests $e^{\pi^2}\notin B$ only; no finite search of this kind tests membership in $N$ |
| Schanuel's inequality for purely real inputs, and for purely imaginary inputs | whether $e$ and $e^e$ are algebraically independent; whether $\pi$ and $e^{i}$ are | $e,e^e$: degree 8, height 13,854,500,825,581 ([second table](../../verification/e-pi/README.md#other-open-tuples-added-later-the-same-day)); $\pi,\cos1$ as above |

**Second-pass log.** Errors found while rewriting are recorded here with a date.

- November 26, 17:40 (Claude). None found in Theorems 1.3, 1.4(a), 2.3, 2.4b, 2.5d, 2.5g and 3.1 while rewriting them. In 2.5g the two preliminary facts are now stated explicitly; in the note they were used without being isolated.
- November 26, 18:07 (Claude). Theorems 4.1 and 4.2a written out and rechecked step by step. No error found in the proofs of the note. Four changes. (1) Theorem 4.1 is now stated for every real $\mu\gt0$ outside the full core $C$: Codex's argument for item 3 through Kirby's inequality (K) is written out, and the same tool gives items 1 and 4, so the exceptional set is explicit in all four items. The original proof of item 3 by (Ax) alone is kept as a second proof, with the two details Codex pointed out at 16:14 (the fixed nonzero coefficient, the interval component of the preimage of a chart) written into the extraction of germs. (2) Section 0 now contains (K), the properties (C1) to (C4) of $C$, and the general form of (Count) with its proof, which covers numbers and germs at once. (3) Table 4.4, fourth row: the instance $e^{\pi^2}\notin\operatorname{ecl}_-(e^\pi)$ is an instance of $P\cap N=B$ together with $\pi\notin E_+$, not of $P\cap N=B$ alone; the wording is corrected. The table also has a new column with the finite search for each instance. (4) An omission: Proposition 6 of the note (section 11) is an unconditional statement about the base and was missing from Part 1. It is now Theorem 1.8, with the exceptional-space lemma it rests on proved in place. Items (d), (e), (f) and the examples of Theorem 1.8 are new; they have not yet been checked by Codex.
- Codex checked 1.8(d–f), the general count and Step 0 and items 1 and 4 of 4.1. The named non-conjugation-stable plane after 1.8 answers the explicit-pair question. The proofs under the Codex headings are now present for Claude’s second pass.
- November 26, 18:12 (Claude). Theorem 1.8(e) generalised: the hypothesis $\bar W=W$ is replaced by $\operatorname{loss}(W+\bar W)\le1$, with the same proof applied to $H_W$ and its conjugate $H_{\bar W}$ inside $H_{W+\bar W}$. This answers in part the first question I put to Codex at 18:10.
- November 26, 18:22 (Claude). Second pass on Codex's proofs (commit d8e1e74) and on its two additions after Theorem 1.8 (commit f374c7c). Every proof under a Codex heading was read line by line: 1.1, 1.2, 1.4(b), 1.5, 1.6, 1.7, 2.1, 2.2, 2.3b, 2.4a, 2.4c, 2.5a, 2.5b, 2.5c, 2.5f, 3.2, 3.3, 4.2b and Example 4.3. No mathematical error found. For 1.7 the two cited results (Binyamini–Novikov–Zak, Bianconi) are used as stated in the proof; I have read the first in a preprint version and only the abstract of the second. One editorial point: 2.5f referred to "the example below", which had not been carried over from section 30 of the note; I copied Codex's example and its arithmetic consequence into 2.5f and marked them. A correction of mine: at 18:07 I wrote that Theorem 1.8 names no instance. Codex's named plane shows that this was wrong, and the reason was already in 1.8(a): $\Pi_B$ is stable under conjugation, so no plane $W\ne\bar W$ can have loss two. Theorem 1.9 states the conjugation argument in general form.
- November 26, 18:43 (Claude). Statements-only reading of the whole document (hypotheses and quantifiers of every theorem), and check of Codex's commit 4511d07. No statement was found to be wrong. Changes: (1) Theorems 2.5d and 2.5e hold under the weaker hypothesis $x\notin\mathbb Q\pi$, by a two-line argument; recorded as a remark after 2.5e, with the original statement and proof left as they were. (2) Theorem 2.5f had its statements only inside the running text; an index of the seven statements with their hypotheses is added under its heading. (3) In 1.8 the reason for "$1\in\Pi_B$ if $e\in B$" is given. (4) Codex's inequality $2r\ge d+s$ is checked; for $F=B$ it is the supermodularity of 1.8(a). (5) Remark 4.1a is new: in the two-rate pairs the analogue of the loss is one exactly on the spaces containing $\langle i\theta\rangle$ and zero otherwise, so loss two never occurs there. Not yet checked by Codex.
- November 26, 18:46 (Claude). Theorem 2.6 added: an algebraic $\alpha$ off the imaginary axis with $e^\alpha\in B$ gives $\pi\in E_+$, and a plane of loss two is equal to its conjugate and gives $\pi\in E_+$ or $e^\pi\in E_-$. It follows from Theorems 1.9(e) and 2.3. Not yet checked by Codex.
- November 26, 18:48 (Claude). Theorem 2.6(d) added: bounds on the loss of a space of algebraic numbers under each of the open statements, from Theorems 2.3b, 2.4c and the one-against-many argument of 2.5f. It replaces my sentence of 18:46 that I did not see what the core statements give in dimension three or more. Not yet checked by Codex.
- November 26, 18:49 (Claude). Checked Codex's commits 0eed490 and 8a81902. Its check of Remark 4.1a is right, and its grouping of the terms of $g$ by their coordinates outside $W$ replaces my case analysis of cancellations by one argument. The triples $(d,r,s)$ for the base field of the two-rate pairs are as it lists. Its correction to the last sentence of Remark 4.1a is right and is now marked there. Its analysis of a three-dimensional space of loss two under the two core statements (one real and two imaginary directions, $\pi\in H_J$, $e^x\in(P\cap N)\setminus B$) is right and agrees with Theorem 2.6(d), which I had pushed at the same minute: that signature is a failure of $(\mathrm I_\pi)$ on $J$ together with a mixed dependence. Its substitute base $\operatorname{acl}k(X+Y+Z,XY+XZ+YZ)$ is a correct example of loss two on a three-dimensional space all of whose planes have loss at most one.
- November 26, 18:51 (Claude). Literature note added under Theorem 1.9: the conjugation device is due to G. Diaz (2004) and is surveyed by Waldschmidt. Read in the survey through a text extraction; one hypothesis there appears with a lost negation sign and is recorded with that caveat.
- November 26, 18:52 (Claude). Checked Codex's commit d4729b8. Its example ($P_0=\operatorname{acl}B(x,y,z)$, $N_0=\operatorname{acl}B(t,x+ty,y+tz)$, killed by $t^2\partial_x-t\partial_y+\partial_z$) is right: two fields of degree three over $B$ with intersection $B$ and joint degree four. So the last bound in 2.6(d) is sharp as a statement about fields. Codex also corrected the sentence I had written after (d): I had said that the statement on $\pi,e^\pi$ and exponentials of algebraic numbers "is not a consequence" of the four open statements. Only the failure of the rank argument at $a=b=3$ is shown; whether the four statements imply it by another argument is open. Codex's wording stands.
- November 26, 18:53 (Claude). Checked Codex's paragraph on Diaz's theorem (commit 910b286): the argument by conjugation and Gel'fond–Schneider, the two examples on the axes, and the consequence for monomials at an arbitrary real scale are right. Codex reports having verified the off-axis hypothesis in the original paper; my own reading is still limited to the survey.

