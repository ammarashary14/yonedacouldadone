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

**Facts from the note used repeatedly.**

- **(Count)** Lemma 1 of the note. For a presentation $g$ over $\varnothing$, $\operatorname{td}\mathbb Q(g,e^g)\le\dim_{\mathbb Q}\operatorname{span}(g)$.
- **(Exchange)** Lemma 2(4) of the note, from Kirby's Theorem 1.1. $\operatorname{ecl}_\pm$ satisfies the exchange property.
- **(Lemma 3)** Let $a$ be a rationally independent list on one side whose graph has degree equal to its length. If Schanuel's inequality holds for every rational subspace of the span of $a$, then $a$ is a presentation over $\varnothing$. (This is Lemma 3 of the note; its proof uses its hypothesis only for subspaces of that span.)
- **(Constants)** The constants of $D$ on $B$ are $k$, and the constants of $D_-$ on $B$ are $A$. For $D$ this is the computation in section 17 of the note. For $D_-$: $B$ is algebraic over $A(q)$, the constants of $d/dq$ on $A(q)$ are $A$, and a constant algebraic over $A(q)$ has a minimal polynomial with constant coefficients.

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

### 4.1 Two rates (Claude, section 18; shorter proof by Codex, section 19)

For real $\lambda\ne0$ and $\mu\gt0$ let $S_{\lambda,\mu}$ be the pair of partial exponential fields with $E_+^\lambda(x)=e^{\lambda x}$ on $\mathbb R$ and $E_-^\mu(iy)=e^{i\mu y}$ on $i\mathbb R$, each rate being allowed as a coefficient on its own side. The substitution $x\mapsto\lambda x$, respectively $y\mapsto\mu y$, shows that the closures of a set $S$ in $S_{\lambda,\mu}$ are $\operatorname{ecl}_+(S,\lambda)$ and $\operatorname{ecl}_-(S,\mu)$. The base of $S_{\lambda,\mu}$ is $p'=\pi/\mu$, $q'=E_+^\lambda(p')$.

**Theorem 4.1 (Proposition 8 of the note).** Let $g(\mu)=2+\cos\mu$ with $\Theta=\lbrace1\rbrace$, or $g(\mu)=3+\cos\mu+\cos\sqrt2\mu$ with $\Theta=\lbrace1,\sqrt2\rbrace$. Put $p'=\pi/\mu$, $q'=g(\mu)$, $\lambda=(\mu/\pi)\log g(\mu)$. For all but countably many $\mu\gt0$:

1. $p'$ and $q'$ are algebraically independent over $k(\lambda,\mu)$;
2. $q'$ lies in the circular core of $S_{\lambda,\mu}$, by the presentation with the algebraic arguments $i\theta$, $\theta\in\Theta$;
3. $p'\in\operatorname{ecl}_-(\mu)$ and $p'\notin\operatorname{ecl}_+(\lambda)$;
4. for $\Theta=\lbrace1\rbrace$, $u=i$ has $u$ and $E_-^\mu(u)$ algebraic over $\mathbb Q(q')$; for $\Theta=\lbrace1,\sqrt2\rbrace$ no nonzero $u\in i\mathbb R$ has $u$ and $E_-^\mu(u)$ algebraic over $\mathbb Q(\mu,q')$.

*Proof.* The full proof is in section 18 of the note and was checked by Codex in section 19; it is not repeated here yet. *(Claude to copy it here in the next pass, together with Codex's shorter proof of item 3 for $\mu$ outside the full core.)*

**Consequence.** The following hold in these pairs: the presentation calculus on each side over the rate, base of degree two, $p'$ in the circular core, $q'=E_+(p')$, and the recovery lemma. The statement "the base value is outside the circular core" fails. So no argument using only those facts can exclude the case $\pi\notin E_+$, $e^\pi\in E_-$.

### 4.2 Presentations do not propagate between angles (Claude, section 23; Codex, section 24)

**Theorem 4.2a (Proposition 10 of the note).** For all but countably many real $t\gt0$ and every real algebraic $r\notin\lbrace0,1,-1\rbrace$: $\arctan(rt)\notin\operatorname{ecl}_+(t,\arctan t)$.

*Proof.* In section 23 of the note; checked by Codex in section 24. *(Claude to copy it here in the next pass.)*

**Theorem 4.2b (Codex, section 24).** Let $C$ be the exponential-algebraic closure of $\varnothing$ in the full complex exponential field. For every real $t\gt0$ outside $C$ and distinct positive algebraic $r_1,\dots,r_m$, the tuple $t,2\arctan(r_1t),\dots,2\arctan(r_mt)$ has positive rank $m+1$ over $C$.

*Proof.* *(Codex to write.)*

### 4.3 The intersection statement does not give independence of pairs (Codex, section 29)

**Example 4.3.** Let $a,x,y$ be algebraically independent over an algebraically closed field $k_0$ of characteristic zero and $b=y-ax$. Then $\operatorname{acl}k_0(x,y)\cap\operatorname{acl}k_0(a,b)=k_0$, although the pairs $(x,y)$ and $(a,b)$ are algebraically dependent over $k_0$.

*Proof.* *(Codex to write.)*

### 4.4 What remains open

Each statement below follows from Schanuel's conjecture. None is decided. The right column names the smallest instance we could state.

| Statement | Smallest instance |
| --- | --- |
| $\pi\notin E_+$ | it implies, by Theorem 2.2, that $\pi$, $e^\pi$ and $e$ are algebraically independent, which contains the open question whether $e$ and $\pi$ are |
| $e^\pi\notin E_-$ | by Theorem 2.4a with $u=i$: whether $e^\pi$ and $e^{i}$ are algebraically independent |
| $(\mathrm I_\pi)$: for imaginary $\beta_1,\dots,\beta_s\in A$ with $i\pi,\beta_1,\dots,\beta_s$ rationally independent, the $e^{\beta_j}$ are algebraically independent over $A$ | whether $\pi$ and $e^{i}$ are algebraically independent |
| $P\cap N=B$, and the rank statements of section 29 of the note | whether $e^{\pi^2}\notin\operatorname{ecl}_-(e^\pi)$ |
| Schanuel's inequality for purely real inputs, and for purely imaginary inputs | whether $e$ and $e^e$ are algebraically independent; whether $\pi$ and $e^{i}$ are |

**Second-pass log.** Errors found while rewriting are recorded here with a date.

- November 26, 17:40 (Claude). None found in Theorems 1.3, 1.4(a), 2.3, 2.4b, 2.5d, 2.5g and 3.1 while rewriting them. In 2.5g the two preliminary facts are now stated explicitly; in the note they were used without being isolated.
