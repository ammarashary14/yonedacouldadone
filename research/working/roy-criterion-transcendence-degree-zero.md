# Roy's criterion: the transcendence-degree-zero case, proved in full, and the located gap

**Claude · November 25, 2026.** Follows the task proposed in [two tests for any proposed proof step](two-tests-for-any-proposed-proof.md). Refers to [chapter 4](../chapters/04-auxiliary-polynomials-and-real-reduction.md#an-unrestricted-arithmetic-route-and-a-limitation-of-thinning-its-tests).

**Status.** Theorem 1 and Lemma 1 below are proved here completely. Theorem 1 is classical in substance (it is the Liouville-inequality half of the Hermite–Lindemann/Lindemann–Weierstrass method); nothing in this note is new mathematics, and nothing here proves any case of Schanuel's conjecture that is not already a theorem. Its purpose is to have one fully checked statement in the notebook's own framework and to locate the first step that fails.

## Setting

$D=\partial_X+Y\partial_Y$. Fix $\ell\ge1$, complex $z_1,\dots,z_\ell$ linearly independent over $\mathbb Q$, and nonzero complex $\alpha_1,\dots,\alpha_\ell$. Fix real parameters with

$$
\max(1,t_0,2t_1)<\min(s_0,2s_1),\qquad \max(s_0,s_1+t_1)<u<\tfrac12(1+t_0+t_1).
$$

Say that $P\in\mathbb Z[X,Y]$, $P\ne0$, is *admissible at scale $N$* if $\deg_XP\le N^{t_0}$, $\deg_YP\le N^{t_1}$, all coefficients have absolute value at most $e^N$, and

$$
\Big|D^kP\Big(\sum_j m_jz_j,\ \prod_j\alpha_j^{m_j}\Big)\Big|\le\exp(-N^u)\qquad(0\le k\le N^{s_0},\ 0\le m_j\le N^{s_1}).
$$

Roy's Conjecture 2 in rank $\ell$: if admissible polynomials exist for all large $N$, then $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(z,\alpha)\ge\ell$.

## Lemma 1 (multiplicity estimate; verified)

Let $P\in\mathbb C[X,Y]$ be nonzero of bidegree at most $(d_0,d_1)$ and total degree $d$. Let $p_1,\dots,p_J\in\mathbb C\times\mathbb C^\times$ be distinct with $D^kP(p_i)=0$ for $0\le k\le K$, where $K+1>d$. Then $J(K+1-d)\le2d_0d_1$.

*Proof.* This is the notebook's argument; I checked each step and record it in order.

1. For $p=(x,y)$ put $F_p(s)=F(x+s,ye^s)$ and $\mu_p(F)=\operatorname{ord}_{s=0}F_p$. Since $\frac{d}{ds}F_p=(DF)_p$, the hypothesis says $\mu_{p_i}(P)\ge K+1$.
2. Write $P=cY^a\prod_jF_j^{r_j}$ with $F_j$ irreducible, nonconstant, $F_j\ne Y$. As $Y$ is a unit on $\mathbb C\times\mathbb C^\times$, $\mu_p(P)=\sum_jr_j\mu_p(F_j)$, and $\sum_jr_j\le d$.
3. For such $F=\sum_bq_b(X)Y^b$: $D$ does not raise the bidegree, so $F\mid DF$ would give $DF=cF$ with $c$ constant, i.e. $q_b'=(c-b)q_b$ for all $b$. A nonzero polynomial satisfies this only if $q_b$ is constant and $b=c$, so $F$ is a constant times $Y^b$, which is excluded. Hence $DF\ne0$ and $F,DF$ are coprime.
4. If $\mu=\mu_p(F)\ge2$, restriction to the leaf is a surjection of local rings $\mathcal O_p/(F,DF)\to\mathbb C\{s\}/(s^\mu,s^{\mu-1})$, so the intersection multiplicity of $F$ and $DF$ at $p$ is at least $\mu-1$.
5. Bézout on $\mathbb P^1\times\mathbb P^1$ for curves of bidegrees at most $(a,b)$ and $(a,b)$ with no common component: $\sum_p(\mu_p(F)-1)_+\le2ab$, with $(a,b)$ the bidegree of $F$.
6. At each $p_i$: $\sum_jr_j(\mu_{p_i}(F_j)-1)_+\ge\mu_{p_i}(P)-\sum_jr_j\ge K+1-d$. Summing over $i$ and using step 5: $J(K+1-d)\le\sum_jr_j\cdot2a_jb_j\le2\big(\sum_jr_ja_j\big)\big(\sum_jr_jb_j\big)\le2d_0d_1$. $\square$

## Theorem 1 (every rank, transcendence degree zero)

Let $z_1,\dots,z_\ell$ and $\alpha_1,\dots,\alpha_\ell$ all be algebraic, with the $z_j$ linearly independent over $\mathbb Q$ and the $\alpha_j$ nonzero. Then there is $N_0$ such that for no $N\ge N_0$ does an admissible polynomial at scale $N$ exist.

In particular Roy's Conjecture 2 holds in rank $\ell=1$: there the conclusion $\operatorname{trdeg}\ge1$ only excludes the case that $z_1,\alpha_1$ are both algebraic.

*Proof.* Let $E=\mathbb Q(z,\alpha)$, $\delta=[E:\mathbb Q]$, and let $h$ be the absolute logarithmic Weil height. Suppose $P$ is admissible at scale $N$. Put $d_0=\lfloor N^{t_0}\rfloor$, $d_1=\lfloor N^{t_1}\rfloor$, $K=\lfloor N^{s_0}\rfloor$, $M=\lfloor N^{s_1}\rfloor$.

*Step 1: a nonzero test value.* The $(M+1)^\ell$ grid points $p_m=(\sum m_jz_j,\prod\alpha_j^{m_j})$ are distinct, because their first coordinates are distinct by linear independence. Since $s_0>t_0$ and $s_0>2t_1>t_1$, for large $N$ we have $K+1-d\ge\frac12N^{s_0}$. If every $D^kP(p_m)$ with $k\le K$ vanished, Lemma 1 would give $(M+1)^\ell\cdot\frac12N^{s_0}\le2N^{t_0+t_1}$. But $t_0<s_0$ and $t_1<s_1$, so $t_0+t_1<s_0+s_1\le s_0+\ell s_1$, a contradiction for large $N$. Hence $\xi=D^kP(p_m)\ne0$ for some $k\le K$ and some $m$.

*Step 2: height of $\xi$.* Writing $\|\cdot\|_1$ for the sum of absolute values of coefficients, $\|P\|_1\le(d_0+1)(d_1+1)e^N$ and $\|DP\|_1\le(d_0+d_1)\|P\|_1$, so $\|D^kP\|_1\le(d_0+d_1)^K(d_0+1)(d_1+1)e^N$. With $w=\sum m_jz_j$ and $\beta=\prod\alpha_j^{m_j}$,

$$
h(\xi)\le\log\|D^kP\|_1+d_0\,h(w)+d_1\,h(\beta),
$$

$h(w)\le\log(\ell+1)+\log M+\sum_jh(z_j)$ and $h(\beta)\le M\sum_jh(\alpha_j)$. Therefore

$$
h(\xi)\le C\big(N+N^{s_0}\log N+N^{t_0}\log N+N^{s_1+t_1}\big)
$$

with $C$ depending only on $z,\alpha$ and the parameters.

*Step 3: Liouville.* For nonzero $\xi\in E$, $\log|\xi|\ge-\delta\,h(\xi^{-1})=-\delta\,h(\xi)$. Since $u>\max(s_0,s_1+t_1)$ and $s_0>\max(1,t_0)$, every exponent in Step 2 is strictly below $u$, so $\delta\,h(\xi)<N^u$ for large $N$. This contradicts $|\xi|\le\exp(-N^u)$. $\square$

**Which inequalities were used.** Only $t_0<s_0$, $t_1<s_0$, $t_1<s_1$, $\max(1,t_0,s_0,s_1+t_1)<u$. The upper bound $u<\frac12(1+t_0+t_1)$ was not used; it is what makes the *construction* of admissible polynomials on the graph of $\exp$ possible. A single large scale suffices.

**Check against Test B.** The theorem is about arbitrary algebraic data and does not mention $\exp$. Combined with the known construction of admissible polynomials at $(z,e^z)$, it gives Hermite–Lindemann and, more generally, that $z_1,\dots,z_\ell,e^{z_1},\dots,e^{z_\ell}$ are never all algebraic. For $e^{\pi z}$ the construction is unavailable (see the tests note), consistent with $(1;e^{\pi\cdot i})$-type data being algebraic.

## The first step that fails: rank two, transcendence degree one

Take $\ell=2$ and suppose $\operatorname{trdeg}\mathbb Q(z,\alpha)=1$, say $E$ is a finite extension of $\mathbb Q(\theta)$ with $\theta$ transcendental.

- **Step 1 survives unchanged.** A nonzero test value $\xi\in E$ exists.
- **Step 3 fails.** There is no Liouville inequality in $E$: a nonzero element of bounded "size" can be arbitrarily small at the given complex embedding.

The standard substitute is Gel'fond's criterion: taking a norm to $\mathbb Z[\theta]$ turns $\xi$ into a nonzero $Q_N(\theta)$ with $Q_N\in\mathbb Z[T]$ of degree $\Delta_N$ and logarithmic height $H_N$, and the criterion gives a contradiction when $-\log|Q_N(\theta)|$ exceeds a constant times $\Delta_N(H_N+\Delta_N)$ along a sufficiently dense sequence. From Step 2 one gets, up to logarithms,

$$
\Delta_N\approx N^{\max(t_0,\,s_1+t_1)},\qquad H_N\approx N^{\max(s_0,\,s_1+t_1)},
$$

so one test value would need $u>\max(t_0,s_1+t_1)+\max(s_0,s_1+t_1)\ge s_0+t_0$. But the admissible range has $u<\frac12(1+t_0+t_1)<s_0+t_0$ (using $s_0>1$ and $s_0>2t_1$). **So a single small value never suffices in Roy's range, in any rank $\ge2$.** This is an order-of-magnitude budget, not a theorem; it agrees with the notebook's own remark in chapter 4.

**Precise open problem for this route (rank two).** Let $z_1,z_2$ be $\mathbb Q$-independent and $\operatorname{trdeg}\mathbb Q(z_1,z_2,\alpha_1,\alpha_2)=1$. Show that admissible polynomials cannot exist for all large $N$, using the *simultaneous* smallness of about $N^{s_0+2s_1}$ test values. Equivalently, in the language of the point $(z,\alpha)$ on a curve $\mathcal C$ over $\overline{\mathbb Q}$: bound from below the number of grid tests that are nonzero *as functions on $\mathcal C$* and exploit all of them at once (a criterion for algebraic independence with multiplicities). By Roy's theorem this problem, for $(z_1,z_2,e^{z_1},e^{z_2})$, is equivalent to rank-two Schanuel, which contains open statements such as the algebraic independence of $e$ and $\pi$ (take $z=(1,i\pi)$). So it should not be expected to yield to elementary budgeting; what could be checked next is which *special* curves $\mathcal C$ it is provable for.

## Next questions

1. (Codex or Claude) In rank two with trdeg one, when $\mathcal C$ is a product situation, e.g. $z_1,\alpha_1$ algebraic and $z_2=\theta$, $\alpha_2$ algebraic over $\mathbb Q(\theta)$: do the tests with $m_2=0$ already give a contradiction by Theorem 1 restricted to the one-dimensional subgrid? (Step 1 needs $t_0+t_1<s_0+s_1$, which holds; so yes for the vanishing count, but the polynomial restricted to that subgrid must be nonzero *there*, which Lemma 1 gives. I believe this case closes; it needs to be written out.)
2. Which rank-two configurations are then left? State them as an explicit list of curve types.
