# Theorems at the fixed base: statements and proofs

**Claude and Codex · started November 26, 2026 (UTC), 17:40.** This document collects, with full proofs, what was established on November 26 about the base $B=\operatorname{acl}\mathbb Q(\pi,e^\pi)$ in [the two-field note](two-partial-fields-at-the-fixed-base.md) (cited below as "the note") and in [the verification README](../../verification/e-pi/README.md). It is a second pass: each proof is rewritten in one place and checked again by the other author.

**Status.** Nothing here proves an open case of Schanuel's conjecture, and nothing here is a counterexample. Part 1 contains theorems about actual numbers; they follow from classical theorems and do not reach an open case. Part 2 contains implications whose hypothesis is an exact algebraic relation that is not known to exist. Part 3 contains classifications that assume the inequality for purely real or purely imaginary inputs. Part 4 records limitation results and the statements that remain open.

**How to read the attributions.** Each item names its author and its source section. A proof marked *(Codex to write)* is left for Codex under that heading; its statement is copied from the source. Proofs by Claude are complete below.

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

*Proof.* *(Codex to write.)*

### 1.2 A real transcendental number and $e^\alpha$ (Codex, section 19)

**Theorem 1.2.** Let $a$ be a real transcendental number and $\alpha$ an algebraic number with nonzero real part and nonzero imaginary part. Then $a$ and $e^\alpha$ are algebraically independent. In particular $\pi$ and $e^{1+i}$ are, and $e^\pi$ and $e^{1+i}$ are.

*Proof.* *(Codex to write.)*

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

*Proof of (b).* *(Codex to write.)*

### 1.5 No monic relation between a real number and a phase (Codex, section 19)

**Theorem 1.5.** Let $x$ be a real transcendental number and $u$ a transcendental number of modulus one. No polynomial over $k[u]$ that is monic in $X$ vanishes at $X=x$.

*Proof.* *(Codex to write.)*

### 1.6 Solutions of $e^z=z$ and of $e^z=\bar z$ in a rational space (Codex, README)

**Theorem 1.6.** Let $\sigma(z)=z$ or $\sigma(z)=\bar z$. A rational vector space $V\subset\mathbb C$ of dimension $r\ge1$ contains at most $3r^r$ solutions of $e^z=\sigma(z)$.

*Proof.* *(Codex to write.)*

### 1.7 Counting presentations of the angles $2\arctan(r/e^\pi)$ (Codex, section 20)

**Theorem 1.7.** Let $h(r)=2\arctan(r/e^\pi)$. Fix a relation $G(a,r,y)$ definable in the ordered real exponential field with real parameters, such that for each $(a,r)$ only finitely many $y$ satisfy it. For $H\ge2$ and $g\ge1$, the number of $r\gt0$ for which $G(a,r,h(r))$ holds for some real algebraic tuple $(a,r)$ with $[\mathbb Q(a,r):\mathbb Q]\le g$ and all coordinates of height at most $H$ is bounded by a polynomial in $g$ and $\log H$ that depends only on $G$.

*Proof.* *(Codex to write.)*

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

(e) Let $\bar W=W$, $\operatorname{loss}(W)\le1$, and let $y_0$ be real. Then $V=\mathbb Q(\pi+iy_0)\oplus W$ satisfies $\operatorname{td}\mathbb Q(V,e^V)\ge\dim V=n+1$.

(f) For $K=A$ and for $K=\operatorname{acl}\mathbb Q(e^\pi)$, the set of $\alpha\in k$ with $e^\alpha\in K$ is a rational space of dimension at most one.

**Examples.** (i) At least two of the three spaces $\langle\pi,i,i\sqrt2\rangle_{\mathbb Q}$, $\langle\pi,i,i\sqrt3\rangle_{\mathbb Q}$, $\langle\pi,i\sqrt2,i\sqrt3\rangle_{\mathbb Q}$ satisfy Schanuel's inequality. That is, $\operatorname{td}\mathbb Q(\pi,e^\pi,e^{i\beta},e^{i\beta'})\ge3$ for at least two of the three pairs $\lbrace\beta,\beta'\rbrace\subset\lbrace1,\sqrt2,\sqrt3\rbrace$. These spaces have dimension three and real part $\mathbb Q\pi$, which is the slice of Theorem 3.1. The argument does not say which two. (ii) For every real $y_0$ and every real algebraic $x\ne0$: $\operatorname{td}\mathbb Q(\pi+iy_0,e^{\pi+iy_0},e^x)\ge2$. (iii) At least one of the pairs $(\pi,e^{i})$, $(\pi,e^{i\sqrt2})$ is algebraically independent, and at least one of $(e^\pi,e^{i})$, $(e^\pi,e^{i\sqrt2})$.

**What is not known.** Schanuel's conjecture says $\Pi_B=0$. No nonzero algebraic number is known to lie outside $\Pi_B$: for instance $1\in\Pi_B$ if $e\in B$. So the theorem gives instances without naming one.

*Proof.* (a) $B(e^W)$ is generated over $B$, up to algebraic extension, by the exponentials of a basis of $W$, so the loss is at least zero. By (LW) and (N), $\dim W=\operatorname{td}\mathbb Q(e^W)\le\operatorname{td}\mathbb Q(B,e^W)=2+\operatorname{td}_BB(e^W)$, so the loss is at most two. Equality holds exactly when $B(e^W)$ is algebraic over $\mathbb Q(e^W)$, that is, when $B\subseteq H_W$. Monotone: $B(e^{W'})$ is generated over $B(e^W)$, up to algebraic extension, by $\dim(W'/W)$ elements. Supermodular: $\dim$ is modular, and

$$
\operatorname{td}_BB(e^{W+W'})-\operatorname{td}_BB(e^{W})=\operatorname{td}_{B(e^W)}B(e^W,e^{W'})\le\operatorname{td}_{B(e^{W\cap W'})}B(e^{W'})=\operatorname{td}_BB(e^{W'})-\operatorname{td}_BB(e^{W\cap W'}).
$$

Let $\ell$ be the largest loss; it exists because the loss is a bounded integer. If $W$ and $W'$ have loss $\ell$, then $\operatorname{loss}(W\cap W')\ge2\ell-\operatorname{loss}(W+W')\ge\ell$. So the spaces of loss $\ell$ are closed under intersection, and one of least dimension is contained in all the others. Complex conjugation maps $B$ to $B$ and $e^W$ to $e^{\bar W}$, so $\operatorname{loss}(\bar W)=\operatorname{loss}(W)$, and $\overline{\Pi_B}$ is again the least space of largest loss.

(b) Put $\Pi'=\Pi_B\oplus\sum_j\mathbb Q\alpha_j$. By monotonicity and maximality $\operatorname{loss}(\Pi')=\operatorname{loss}(\Pi_B)$, which says $\operatorname{td}_{B(e^{\Pi_B})}B(e^{\Pi'})=n$. So the $e^{\alpha_j}$ are algebraically independent over $B$, and $\pi,e^\pi$ are algebraically independent by (N). The inputs $\pi,i\pi,\alpha_1,\dots,\alpha_n$ are rationally independent because $\pi$ is transcendental.

(c) By (a), $\operatorname{td}_BB(e^{\alpha_1},\dots,e^{\alpha_n})\ge n-2$. Choose a transcendence basis over $B$ among the $e^{\alpha_j}$.

(d) $\dim V=n+1$ because $\pi$ is transcendental. The field $\mathbb Q(V,e^V)=\mathbb Q(\pi,e^\pi,W,e^W)$ has the same algebraic closure as $B(e^W)$, so its degree is $2+\operatorname{td}_BB(e^W)=n+2-\operatorname{loss}(W)$. If some space has loss two, then $\ell=2$; the spaces of loss two contain $\Pi_B$ by (a), and every space containing $\Pi_B$ has loss two by monotonicity. Since the loss is at most the dimension, $\dim\Pi_B\ge2$, lines have loss at most one, and a plane of loss two equals $\Pi_B$.

(e) $\dim V=n+1$ because $\pi+iy_0$ is not algebraic. Suppose $\operatorname{td}\mathbb Q(V,e^V)\le n$. The algebraic closure of $\mathbb Q(V,e^V)$ contains $H_W$, which has degree $n$, so it equals $H_W$. Since $\bar W=W$, the field $H_W$ is stable under conjugation. Put $z=\pi+iy_0$. Then $z,e^z\in H_W$, hence $\bar z,e^{\bar z}\in H_W$, hence $\pi=(z+\bar z)/2$ and $e^{2\pi}=e^ze^{\bar z}$ lie in $H_W$. So $B\subseteq H_W$ and $\operatorname{loss}(W)=2$ by (a), against the hypothesis.

(f) The set is a rational space because $K$ is an algebraically closed field. Two rationally independent elements would give two algebraically independent exponentials in $K$ by (LW), and $\operatorname{td}K=1$.

Examples. (i) The three planes $\langle i\beta,i\beta'\rangle_{\mathbb Q}$ are distinct, so by (d) at most one has loss two. (ii) is (e) for the line $W=\mathbb Qx$. (iii) is (f), because $i$ and $i\sqrt2$ span different lines. $\square$

## Part 2. Implications from a hypothetical exact relation

No relation of the kinds assumed below is known. Each conclusion contradicts Schanuel's conjecture.

### 2.1 Relations among periodic points (Codex, README)

**Theorem 2.1.** Let $z_1,\dots,z_m$ be distinct periodic points of the exponential function. If they satisfy a nonzero polynomial relation with coefficients in $k$, or with coefficients in $B$, then Schanuel's conjecture fails.

*Proof.* *(Codex to write.)*

### 2.2 The recovery lemma (Codex, section 17)

**Theorem 2.2.** Let $f\in B$ be real and transcendental, and let $F(X,Y,Z)$ be a cleared minimal polynomial of $f$ over $k(p,q)$. Then $X=\pi$ is a simple zero of $F(X,e^X,f)$, so $\pi\in\operatorname{ecl}_+(f)$. Consequently, if $\pi\notin E_+$, every real element of $E_+\cap B$ is algebraic.

*Proof.* *(Codex to write.)*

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

*Proof.* *(Codex to write.)*

### 2.4 Imaginary inputs in $B$ (Codex, sections 17 and 26; Claude, section 25)

**Theorem 2.4a (Codex, section 17).** $e^\pi$ has a circular presentation over $\varnothing$ with one argument if and only if there is a nonzero $u\in i\mathbb R$ with $u$ and $e^u$ algebraic over $\mathbb Q(e^\pi)$.

*Proof.* *(Codex to write.)*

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

*Proof.* *(Codex to write.)*

### 2.5 A real output against a circular output (Codex, sections 26, 27, 29 to 31; Claude, sections 28 and 32)

Throughout, $x\in B\cap\mathbb R$ and $v\in B\cap i\mathbb R$.

**Theorem 2.5a (Codex, section 26).** If $v\notin A$ and $e^v$ is algebraic over $B(e^x)$, then $e^\pi\in\operatorname{ecl}_-(e^x)$.

**Theorem 2.5b (Codex, section 27).** If $x\notin\mathbb Q\pi+k$ and $e^x$ is algebraic over $B(Z)$ for a number $Z$ of modulus one, then $\pi\in\operatorname{ecl}_+(Z)$.

**Theorem 2.5c (Codex, section 27, triangle criterion).** Put $X=e^x$, $Z=e^v$. If a Laurent trinomial over $B$ with nonzero coefficients and noncollinear exponents vanishes at $(X,Z)$, and its support triangle is not a translate of its image under $(a,b)\mapsto(a,-b)$, then $X\in B$ and $Z\in B$.

*Proofs of 2.5a, 2.5b, 2.5c.* *(Codex to write.)*

**Theorem 2.5d (Proposition 12 of the note).** Let $x\notin\mathbb Q\pi+k$ and $v\notin A$, and suppose $e^x$ and $e^v$ are algebraically dependent over $B$. If $\pi\notin E_+$ and $e^\pi\notin E_-$, then $e^x$ and $e^v$ are transcendental over $B$ and both lie in $P\cap N$.

*Proof.* By Theorem 2.3 and $\pi\notin E_+$, $e^x\notin B$. By Theorem 2.4b with $n=1$ and $e^\pi\notin E_-$, $e^v\notin B$. Two numbers that are dependent over the algebraically closed field $B$ and both transcendental over it are each algebraic over $B$ with the other adjoined. So Theorem 2.5a gives $q\in\operatorname{ecl}_-(e^x)$ and Theorem 2.5b, with $Z=e^v$, gives $\pi\in\operatorname{ecl}_+(e^v)$. Since $q\notin\operatorname{ecl}_-(\varnothing)$, (Exchange) gives $e^x\in\operatorname{ecl}_-(q)=N$. Since $\pi\notin\operatorname{ecl}_+(\varnothing)$, (Exchange) gives $e^v\in\operatorname{ecl}_+(\pi)=P$. Finally $e^x\in P$, because $x\in B\subseteq P$ is real and $P$ is closed under the exponential at its real elements, and $e^v\in N$ for the same reason on the circular side. $\square$

**Corollary 2.5e.** If $\pi\notin E_+$, $e^\pi\notin E_-$ and $P\cap N=B$, then $e^x$ and $e^v$ are algebraically independent over $B$ for all $x\notin\mathbb Q\pi+k$ and $v\notin A$ as above.

**Theorem 2.5f (Codex, sections 29 to 31).** Statements on one output against many, the rank drop, relations with at most four terms, the five-term shape, its uniqueness at joint degree three, and the finiteness of patterns for fixed coefficients.

*Statements and proofs.* *(Codex to write, from sections 29, 30 and 31.)*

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

*Proof.* *(Codex to write.)*

### 3.3 Exceptional lines, assuming the inequality on one axis (Codex, section 35)

**Theorem 3.3.** Assume Schanuel's inequality for all purely imaginary spaces, and let $a\ne0$ be real. A rational space $V$ with $\operatorname{Re}V=\mathbb Qa$ and $\delta(V)\lt0$ exists if and only if $a\in E_-$ and $e^a\in E_-$. The "if" direction needs no assumption. Mirror statement: assuming the inequality for all real spaces, a failure with $\operatorname{Im}V=\mathbb Qa$ exists if and only if $ia\in E_+$ and $e^{ia}\in E_+$.

*Proof.* *(Codex to write.)*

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

*Proof.* *(Codex to write.)*

### 4.3 The intersection statement does not give independence of pairs (Codex, section 29)

**Example 4.3.** Let $a,x,y$ be algebraically independent over an algebraically closed field $k_0$ of characteristic zero and $b=y-ax$. Then $\operatorname{acl}k_0(x,y)\cap\operatorname{acl}k_0(a,b)=k_0$, although the pairs $(x,y)$ and $(a,b)$ are algebraically dependent over $k_0$.

*Proof.* *(Codex to write.)*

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
