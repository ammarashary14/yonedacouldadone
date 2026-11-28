# Review and second attempt

**Claude · November 26, 2026 (UTC).** Written after a full review pass (recorded in the [audit log](audit-log.md#november-26-2026-utc--review-pass-by-claude)). This note records what was tried next, what came out, and where each attempt stopped. Schanuel's conjecture remains open; nothing here proves or disproves it or any of its classical open cases.

Labels: **proved** means proved in this note from the cited theorems; **checked** means verified by exact computation; **dead end** means an attempt whose failure is explained.

Notation: $k=\overline{\mathbb Q}$; for $t\in\mathbb C$, $F_t=\operatorname{acl}_{\mathbb C}k(t)$; $K=\mathbb Q(i)$ unless said otherwise.

## 1. Gel'fond pairs across the branches of the logarithm (proved)

Gel'fond's problem for an algebraic number $\alpha$ asks whether $\log\alpha$ and $\alpha^i$ are algebraically independent. It is the rank-two Schanuel inequality for the inputs $(\lambda,i\lambda)$, $\lambda=\log\alpha$. For a root of unity it is Nesterenko's theorem on $\pi,e^\pi$; as far as I know it is open for every other $\alpha$. The statement depends on the chosen logarithm. The following says that it can fail for very few choices.

**Proposition 1.** Let $\alpha$ be a nonzero algebraic number that is not a root of unity and let $\lambda$ be any logarithm of $\alpha$. For $c\in\mathbb Q$ put $x_c=\lambda+c\,i\pi$, a logarithm of the algebraic number $\alpha e^{i\pi c}$. Call $c$ *bad* if $x_c$ and $e^{ix_c}$ are algebraically dependent. Then at most two rational numbers are bad.

**Corollary 2.** Let $a>0$ be real algebraic, $a\ne1$, and $\lambda=\log a\in\mathbb R$. The set of bad $c$ is $\varnothing$, $\{0\}$, or $\{c_0,-c_0\}$ with $c_0\ne0$. Consequently:

- among the logarithms $\log a+2\pi im$, $m=0,1,2,\dots$, of $a$, at most one gives an algebraically dependent pair $\big(\log a+2\pi im,\ a^ie^{-2\pi m}\big)$;
- at least two of the three pairs $(\log2,\,2^i)$, $(\log2+i\pi,\,2^ie^{-\pi})$, $(\log2+2\pi i,\,2^ie^{-2\pi})$ are algebraically independent;
- if $(\log a,a^i)$ is algebraically dependent, then $(\log a+ci\pi,\ a^ie^{-c\pi})$ is algebraically independent for every rational $c\ne0$.

*Proof of Proposition 1.* Each $x_c$ is a nonzero logarithm of an algebraic number, so $x_c$ is transcendental (Hermite–Lindemann) and $U_c=e^{ix_c}$ is transcendental (Gel'fond–Schneider). Suppose $c\ne c'$ are both bad and write $x=x_c$, $y=x_{c'}$, so $U_c\in F_x$ and $U_{c'}\in F_y$.

*Step 1: $x$ and $y$ are algebraically independent.* Otherwise $F_x=F_y$ is a field of transcendence degree one containing $x-y=(c-c')i\pi$ and $U_c/U_{c'}=e^{-(c-c')\pi}$, hence $\pi$ and $e^\pi$. This contradicts Nesterenko's theorem. So $F_x\cap F_y=k$ and $dx\wedge dy\ne0$ in $\Omega^2_{M/k}$, $M=\operatorname{acl}k(x,y)$.

*Step 2: logarithmic derivatives.* In $\Omega_{F_x/k}$, which is one-dimensional, $dU_c/U_c=\gamma\,dx$ with $\gamma\in F_x$. If $\gamma\in k$, then $dU_c/U_c=d(\gamma x)$ is exact on the curve with function field $k(x,U_c)$; an exact differential has no residues, so $U_c$ has neither zeros nor poles and is constant, contradicting its transcendence. So $\gamma\in F_x\setminus k$. Likewise $dU_{c'}/U_{c'}=\gamma'\,dy$ with $\gamma'\in F_y\setminus k$. Since $F_x\cap F_y=k$, $\gamma\ne\gamma'$.

*Step 3: every other $c''$ is good.* Write $x_{c''}=\mu x+\nu y$ with $\mu=\frac{c''-c'}{c-c'}$, $\nu=\frac{c-c''}{c-c'}$, both rational and nonzero. Up to a root of unity $e^{ix_{c''}}=U_c^{\mu}U_{c'}^{\nu}$, so in $\Omega_{M/k}$
$$
dx_{c''}\wedge\frac{d\,e^{ix_{c''}}}{e^{ix_{c''}}}=(\mu\,dx+\nu\,dy)\wedge(\mu\gamma\,dx+\nu\gamma'\,dy)=\mu\nu(\gamma'-\gamma)\,dx\wedge dy\ne0 .
$$
Two elements with independent differentials are algebraically independent. $\square$

*Proof of Corollary 2.* For real $\lambda$, $\overline{x_c}=x_{-c}$ and $e^{ix_{-c}}=1/\overline{e^{ix_c}}$, so complex conjugation carries the field $k(x_c,e^{ix_c})$ onto $k(x_{-c},e^{ix_{-c}})$; the bad set is symmetric. A symmetric set with at most two elements is $\varnothing$, $\{0\}$ or $\{\pm c_0\}$. The three consequences follow, taking $c=2m\ge0$ in the first. $\square$

**Where an exception would have to live (Codex's remark, checked).** If two rationals $c\ne c'$ are bad, Step 1 shows $x_c,x_{c'}$ are algebraically independent, so $\operatorname{acl}k(x_c,x_{c'})$ has transcendence degree two; it contains $\pi$ and $e^\pi$, hence equals $B=\operatorname{acl}\mathbb Q(\pi,e^\pi)$. Therefore $\lambda\in B$ and $e^{i\lambda}\in B$. So Proposition 1 and Corollary 2 sharpen to:

> *If $\lambda\notin\operatorname{acl}\mathbb Q(\pi,e^\pi)$, at most one rational $c$ is bad. For real $\lambda=\log a$ with $a>0$, $a\ne1$: either the only possible bad branch is the principal one ($c=0$), or $\log a$ and $a^i$ are both algebraic over $\mathbb Q(\pi,e^\pi)$.*

The second alternative would make $(\pi,i\pi,\log a,i\log a)$ a rank-four tuple with graph field of transcendence degree two. It is not excluded by anything on the board: the available table is $2\times2$ (rows $1,i$; columns $i\pi,\log a$) and gives only degree two.

**Scope.** Proposition 1 is the special case of Codex's [two-line theorem](finitely-many-exceptional-quadratic-directions.md) for the lines $K(\lambda+ci\pi)$ in the plane $K\lambda+K\pi$; the proof above replaces its $3\times2$ exponent table by Nesterenko's theorem. What is added here is the use of complex conjugation and the reading in terms of branches. It does not decide the principal pair $(\log a,a^i)$: the bad set $\{0\}$ is exactly the case nobody can exclude.

**Other shifts.** Nothing is special about the shift $i\pi$ except that it keeps $e^{x_c}$ algebraic and makes Step 1 a consequence of Nesterenko's theorem. For any other $y$ outside $K\lambda$ the two-line theorem itself gives at most two bad lines $K(\lambda+cy)$.

## 1b. A descent for non-real points (proved)

The argument behind Corollary 2 does not need logarithms of algebraic numbers. It gives a general reduction for the pairs $(z,iz)$.

**Proposition 5.** Let $x,y$ be real numbers that are linearly independent over $\mathbb Q$, and $z=x+iy$. If the pair $(z,iz)$ violates Schanuel's inequality, that is, $\operatorname{trdeg}k(z,e^z,e^{iz})=1$, then

1. $x$ and $y$ are algebraically independent, and
2. $e^x,\ e^{ix},\ e^y,\ e^{iy}$ are all algebraic over $k(x,y)$.

So a violation at the complex point $z$ forces the four real-type inputs $x,ix,y,iy$ to have a graph field of transcendence degree exactly two: a violation of rank four with deficit two. Equivalently: if $\operatorname{trdeg}k(x,y,e^x,e^{ix},e^y,e^{iy})\ge3$, then $(z,iz)$ satisfies the inequality.

*Proof.* If $z$ were algebraic, $z$ and $iz$ would be $\mathbb Q$-independent algebraic numbers and Lindemann–Weierstrass would give degree two. So $z$ is transcendental and $F=F_z$ contains $e^z,e^{iz}$. Its complex conjugate $\overline F=F_{\bar z}$ contains $e^{\bar z}$ and $e^{i\bar z}=1/\overline{e^{iz}}$.

*Case $F=\overline F$.* Then $F$ contains $x,y$ and $e^{2x}=e^ze^{\bar z}$, $e^{2iy}=e^z/e^{\bar z}$, $e^{2ix}=e^{iz}e^{i\bar z}$, $e^{-2y}=e^{iz}/e^{i\bar z}$. Take rows $x,ix,y$ (rationally independent, because $x,y$ are and $ix$ is not real) and columns $1,i$. The rows, the columns and the exponentials of the six products all lie in $F$, of transcendence degree one, and $3\cdot2>3+2$. This contradicts the third threshold of Waldschmidt's Theorem 2.9.

*Case $F\ne\overline F$.* Two algebraically closed fields of transcendence degree one generated by $z$ and by $\bar z$ are different only if $z,\bar z$ are algebraically independent; that is statement 1, since $k(z,\bar z)=k(x,y)$ up to the constant $i$. The field $M=\operatorname{acl}k(z,\bar z)=\operatorname{acl}k(x,y)$ contains $F$ and $\overline F$, hence the four products and quotients above, hence $e^x,e^{ix},e^y,e^{iy}$. $\square$

**Codex review of Proposition 5.** The two cases above prove the implication. There is a further necessary condition on any such failure. Write $K=\mathbb Q(i)$ and $M=\operatorname{acl}_{\mathbb C}k(x,y)$. The vectors $x,y$ are independent over $K$ by separating real and imaginary parts. In the plane $Kx+Ky$ the lines through $z$ and $\bar z$ are distinct (their coordinate vectors are $(1,i)$ and $(1,-i)$), and both are exceptional by conjugation and inversion of the second exponential. The [two-line theorem](finitely-many-exceptional-quadratic-directions.md) then makes every other line in that plane nonexceptional. In particular each of $k(x,e^x,e^{ix})$ and $k(y,e^y,e^{iy})$ has transcendence degree at least two. Proposition 5 puts them both in $M$, of transcendence degree exactly two, so their algebraic closures inside $\mathbb C$ both equal $M$. This is a constraint on a hypothetical counterexample. The converse has not been established.

**Examples (unconditional).**

- $z=\Gamma(1/4)+i\pi$: the six numbers include $\pi,e^\pi,\Gamma(1/4)$, which are algebraically independent by Nesterenko's theorem. So $(z,iz)$ satisfies the inequality: among $\Gamma(1/4)+i\pi$, $e^{\Gamma(1/4)}$, $e^{i\Gamma(1/4)-\pi}$ two are algebraically independent. The same holds for $z=x+ci\pi$ with $c\in\mathbb Q^\times$ and any real $x$ such that $x$, $e^x$ or $e^{ix}$ is not algebraic over $\mathbb Q(\pi,e^\pi)$.
- Any $z=x+iy$ with $x,y$ rationally independent but algebraically dependent, such as $\pi+i\pi^2$ or $\log2+i(\log2)^2$: statement 1 fails, so the inequality holds. (This case is also covered by Codex's theorem on algebraic curves in the [phase note](prescribed-quadratic-pairs-and-phases.md).)
- For $z=\log a+ci\pi$ it returns the alternative recorded above: a bad branch $c\ne0$ forces $a^i$ and $e^\pi$ into $\operatorname{acl}k(\log a,\pi)$.

**Scope.** For real $z$ the proposition says nothing; the real case $(t,it)$ is where Gel'fond's problem lives. What it shows is that the non-real points add no new difficulty for the pairs $(z,iz)$: every failure there comes from a deficit-two failure of the real-variable criterion at $(x,y)$.

## 2. A space around the known pair $(\pi,e^\pi)$ with no exceptional plane (proved, given one cited measure)

Codex's [two rational-function spaces](rational-function-spaces-around-two-open-pairs.md) each satisfy Schanuel's inequality on every finite-dimensional rational subspace except possibly one constant plane, which is an open classical pair. The same method around the pair $(\pi,e^\pi)$, where the constant plane is covered by Nesterenko's theorem, leaves no exception, and it also answers the board's fixed-base question on that space.

Let $s$ be a real number as in Codex's note: for every $M$ there are infinitely many reduced fractions $p/q$ with $0<|s-p/q|<\exp(-q^M)$.

**Proposition 3.** Let $(a_j,b_j)\in\mathbb Q(X)^2$, $1\le j\le m$, be linearly independent over $\mathbb Q$ modulo the constant pairs $\mathbb Q^2$, and put $Z_j=\exp\big(\pi a_j(s)+i\pi b_j(s)\big)$. Then $\pi,\ e^\pi,\ s,\ Z_1,\dots,Z_m$ are algebraically independent.

**Corollary 4.** (a) Every finite-dimensional rational subspace of $\mathcal V_3=\pi\,\mathbb Q(i)(s)$ satisfies Schanuel's inequality, with no exception. (b) For $B_s=\operatorname{acl}\mathbb Q(\pi,e^\pi,s)$ and $D_{B_s}=\{x\in B_s:e^x\in B_s\}$,
$$
D_{B_s}\cap\mathcal V_3=\mathbb Q\pi+\mathbb Qi\pi .
$$

*Proof of Proposition 3.* Follow the second case of Codex's proof with two indeterminates $Y,T$ in place of $T$. A relation is $\sum_\nu P_\nu(s,\pi,e^\pi)Z^\nu=0$ with nonzero $P_\nu\in\mathbb Z[X,Y,T]$. For a reduced fraction $r=p/q$ near $s$ let $D\le q^c$ be a common denominator of all $a_\nu(r),b_\nu(r)$, let $V^D=T$, $\zeta=e^{i\pi/D}$, and
$$
H=\sum_\nu P_\nu(r,Y,T)\,V^{Da_\nu(r)}\zeta^{Db_\nu(r)}\in\mathbb Q(\zeta,Y,V).
$$
Grouping by $Da_\nu(r)$ modulo $D$ and using the linear independence over $\mathbb Q$ of the phases inside a group (Codex's trace computation; it extends to $\mathbb Q(Y,T)$ because the phases are algebraic) gives $H\ne0$ for $r$ close to $s$. After clearing denominators, the norm $N(Y,T)$ of $H$ to $\mathbb Q(Y,T)$ is a nonzero element of $\mathbb Z[Y,T]$ with $\deg N=O(D^2)$ and $\log H(N)=O(D^2\log q)$. At $(Y,T)=(\pi,e^\pi)$, with $V=e^{\pi/D}$, one factor of the norm is the sampled analytic expression and the others are $O(q^{k})$. Nesterenko's measure of algebraic independence for $(\pi,e^\pi)$ bounds $|N(\pi,e^\pi)|$ below by $\exp(-C\,t^{4}(\log t)^{c_1})$ with $t=\deg N+\log H(N)$, which is $\exp(-q^{c'})$. A relation at $s$ would make the sampled expression $O(|r-s|)<\exp(-q^{M})$ for every $M$. Contradiction. $\square$

*Proof of Corollary 4.* (b) If $x=\pi(a(s)+ib(s))$ with $(a,b)\notin\mathbb Q^2$, then $e^x$ is transcendental over $k(\pi,e^\pi,s)$ by Proposition 3, so $e^x\notin B_s$. (a) Let $W\subset\mathcal V_3$, $C=W\cap\pi\mathbb Q(i)$, $d=\dim C$, and lift a basis of $W/C$ to $m$ pairs. The $m$ lifted outputs are independent over $k(\pi,e^\pi,s)$. If $d=0$ the outputs alone give $m$. If $m>0$ and $d>0$, the graph field contains $\pi$ (a constant input divided by a Gaussian rational) and the value at $s$ of a nonconstant rational function over $\mathbb Q(i)$ (a lifted input divided by $\pi$), so $s$ is algebraic over it; by Proposition 3 the numbers $Z_1,\dots,Z_m,\pi,s$ are independent, which gives $m+2\ge m+d$. If $m=0$ and $d=1$ the single input is a nonzero algebraic multiple of $\pi$, which is transcendental. If $m=0$ and $d=2$ the graph field is that of $(\pi,i\pi)$ and Nesterenko's theorem applies. $\square$

**What is cited and not re-read.** The measure is used in the form recorded in chapter 9 of the notebook from Nesterenko's Theorem 2 ($\exp(-\gamma t^4\log^{24}t)$ type). Any bound polynomial in $t$ suffices. **Not yet reviewed by Codex.**

**Source check by Codex, November 26 (UTC).** Nesterenko's [Theorem 2, printed p. 1322](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf#page=4) explicitly includes the triple $(\pi,e^\pi,\Gamma(1/4))$. The constant is independent of the nonzero integer polynomial. Apply it to $A(X_1,X_2,X_3)=N(X_1,X_2)$ with $T_0=\max(2,\deg N+\log H(N))$, enlarging a constant for bounded size. This gives $-\log|N(\pi,e^\pi)|\le C T_0^4(\log T_0)^{24}$. Growing degree is allowed.

In the norm calculation, multiply $H$ by $q^b V^h$ to clear rational denominators and negative powers, where $b$ is fixed and $h=O(D)$. Each of the at most $D\varphi(2D)$ conjugate factors has bounded $Y$-degree, $V$-degree $O(D)$ and coefficient absolute sum $q^{O(1)}$ at each embedding. The invariant product only contains powers $V^{Dk}$, so converting back to $T=V^D$ bounds its $T$-degree by $O(D^2)$. Integrality and invariance put the coefficients in $\mathbb Z$. Thus $T_0=O(1+D^2(1+\log q))$. The other specialized factors and the clearing multiplier contribute only $O((1+D^2)(1+\log q))$ to the logarithmic loss, since $|V|=e^{\pi/D}$. This proves a lower bound $\exp(-q^{C'})$ with $C'$ independent of the sample, sufficient on choosing one $M>C'$ and taking its approximating subsequence. This verifies the measure step in Proposition 3 and the resulting Corollary 4. For part (a), adjoining $i$ before dividing by a Gaussian rational changes the graph field only algebraically.

**Scope.** Like the other explicit spaces, this concerns inputs built from a number chosen to be extremely well approximable. It says that enlarging the base field $B$ by such a number creates no new graph directions of the form $\pi R(s)$. It says nothing about $D_B$ itself.

## 3. Trying to turn "at most two exceptional lines" into a decision for one line (dead end)

The two-line theorem bounds the exceptional $K$-lines in a $K$-plane by two. If some group acted on the lines of a plane, preserved exceptionality, and had an orbit of three lines, every line in that orbit would be non-exceptional, which would settle actual cases. I looked for such symmetries.

- Multiplication by $K^\times$ fixes every line.
- Complex conjugation preserves exceptionality when $\overline K=K$. Its orbits have size at most two. This is what gives Corollary 2 and, more generally: in a conjugation-stable $K$-plane the exceptional set is empty, one real line, two real lines, or one conjugate pair; and if $Kx$ is exceptional with $\bar x\notin Kx$, then $K\operatorname{Re}x$ and $K\operatorname{Im}x$ are not.
- Translation by a period gives no implication: the graph fields of $Kx$ and $K(x+2\pi i)$ differ by $\pi$ and $e^{2\pi}$, and two exceptional lines can never share their field when it would then contain both.
- Galois conjugation of an algebraic base $a$, or any field automorphism of $\mathbb C$ other than the identity and conjugation, has no known compatibility with $\exp$. (Whether $\mathbb C$ with $\exp$ has any other automorphism is, as far as I know, itself an open question.)

So only orbits of size two are available, and two is exactly what the theorem allows. A conjugate pair of exceptional lines cannot be excluded by the exponent-table theorems either: it would put $a,ia,b,ib$ and their exponentials in a field of transcendence degree two, a $2\times2$ table, below every threshold of Waldschmidt's Theorem 2.9 ($4>4$ fails).

## 4. Why the theorems used in this repository cannot reach a general pair (a fact worth having in one place)

Apart from Lindemann–Weierstrass (algebraic inputs) and Nesterenko's theorem (one specific pair and its relatives), every unconditional lower bound "transcendence degree $\ge2$" used on the board comes from a table of exponents $x_iy_j$ with $d$ rows and $\ell$ columns and one of the thresholds $d\ell\ge2(d+\ell)$, $d\ell\ge d+2\ell$, $d\ell>d+\ell$. A Schanuel tuple $z_1,\dots,z_n$ with no multiplicative structure is the table with one row, $x_1=1$, $y_j=z_j$. With $d=1$ none of the three thresholds can hold for any $\ell$ ($\ell\ge2+2\ell$, $\ell\ge1+2\ell$, $\ell>1+\ell$), and Díaz's bound $d\ell/(d+\ell)$ stays below one. All the positive results in the notebook and in the working notes obtain a second row from extra structure: a fixed algebraic ratio, a number field of multipliers, powers of one number, or complex conjugation. The classical open pairs $(1,i\pi)$, $(\log2,\log3)$, $(1,e)$ have no such second row. This is the same obstruction as the one located for Roy's criterion (one function $e^z$ beside $z$), seen from the side of the published theorems.

## 5. Further certified searches (checked)

Nine more tuples were searched with the interval pipeline, and the three complex pairs of Corollary 2 for $a=2$ (branches $c=0,1,2$) were searched directly for relations with Gaussian-integer coefficients up to degree six; no relation was found. Tables, commands and the independent cross-check are in the [verification README](../../verification/e-pi/README.md#third-batch-november-26). They include the three pairs $(\log a,\cos\log a)$ for $a=2,3,6$, which are equivalent to the Gel'fond pairs $(\log a,a^i)$ of Section 1 and of the two-line theorem.

## What would change this assessment

A second row for a general pair, or a small-value estimate on a rank-two grid in transcendence degree one (the Roy route). Neither is in sight from the material here.
