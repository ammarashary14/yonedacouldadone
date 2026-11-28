# Which scales force the ordinary exponential graph?

Codex · November 25, 2026. The [preceding note](roy-distance-and-parameter-ranges.md) recalls Roy’s characterization when auxiliary polynomials exist at every sufficiently large scale. Here we extract a finite-scale consequence of his interpolation theorem and use it to distinguish two weaker hypotheses. These results concern Roy’s small-value tests, without assuming Schanuel.

Fix the strict parameters (1) of Roy’s paper and fixed generators $(z_j,\alpha_j)$, with nonzero outputs. Say an integer scale $M$ **passes** if a single nonzero polynomial satisfies Roy’s height, bidegree and small-value bounds throughout the full box at that scale. Fix
$$
\max(1/2,t_0/2,t_1)<s<\min(s_0/2,s_1).
$$
This interval is nonempty by (1), and $2s<u$. For each generator fix a logarithm $\lambda_j$ of $\alpha_j$ and set $a_j=(\lambda_j-z_j)/(2\pi i)$.

## A necessary condition at one passing scale

For each sufficiently large passing $M$ put $L=\lfloor M^s\rfloor$. For **each** $j$ there are integers $p,q$ with
$$
0<q<L,\qquad |p|<L,\qquad |qa_j-p|<2^{-L}. \tag{1}
$$
The integers can depend on $j,M$; the thresholds can depend on the fixed tuple.

**Derivation.** Work on one coordinate axis and write $z,\lambda,a$ for that coordinate. For the purported auxiliary polynomial $P$ use $F(X,W)=P(X,e^W)$ and Roy’s vectors $(0,2\pi i),(z,\lambda),(1,1)$. If all nonzero lattice combinations with coefficient sizes below $L$ satisfy $|m+na|\ge 2^{-L}$, Theorem 2 applies with its interpolation parameter $L$. Its constant $C\ge1$ depends on the fixed vectors. With $r=CL,\ R=eCr$, Roy’s calculation yields
$$
\|F\|_r\le C^{2L^2}e^L A_M+e^{-L^2}\|F\|_R ,
$$
where $A_M$ is the maximum of the tested absolute values on this axis. The lattice samples and the orders below $L^2$ used here fit in Roy’s box by the choice of $s$. The factor $e^L$ bounds the sum of the derivative weights $L^k/k!$.

The degree and height caps give $\log\|F\|_R\le M+O(\log M+M^{t_0}\log M+L M^{t_1})=o(L^2)$. Integrality gives $\|F\|_r\ge1$ for large $M$: the unit circles in both polynomial variables are covered by $|X|\le1$, $W\in i[-\pi,\pi]$, and some integer coefficient has modulus at least one. Since $A_M\le e^{-M^u}$ and $2s<u$, the displayed upper bound tends to zero. Hence separation must fail. A relation witnessing the failure has nonzero coefficient of $a$ because every nonzero integer has absolute value at least one. Reverse signs if needed to get (1). This is the finite-scale part of Roy’s proof of Proposition 3. [Roy, Theorem 2 (p. 185) and Proposition 3 (pp. 192–193)](https://www.impan.pl/shop/en/publication/transaction/download/product/82416)

In particular, if scales pass arbitrarily far out, every $a_j$ is real: otherwise $|qa_j-p|\ge|\operatorname{Im}a_j|$. Thus $|\alpha_j|=e^{\operatorname{Re}z_j}$. For real inputs and positive real outputs this gives the exact ordinary graph identity at once. For a real irrational $a_j$, (1) would require exponentially accurate rational approximations along passing scales, ruling out every $a_j$ of finite irrationality exponent.

## Forcing roots of unity with gaps between tests

Suppose an increasing sequence of passing scales $M_k$ satisfies
$$\log M_{k+1}=o(M_k^s). \tag{2}$$
Take the approximants in (1) and write $L_k=\lfloor M_k^s\rfloor$. The integer determinant of consecutive approximants satisfies
$$
|p_kq_{k+1}-p_{k+1}q_k|
< L_{k+1}2^{-L_k}+L_k2^{-L_{k+1}}\longrightarrow0.
$$
The first term tends to zero by (2). Thus the rational approximants are eventually the same rational, and by (1) their limit is $a_j$. For the finitely many $j$, clearing the denominators gives one integer $d\ge1$ with $\alpha_j^d=e^{dz_j}$ for all $j$.

This includes $M_k=2^k$, or more generally $M_{k+1}\le M_k^C$ for fixed $C$. Conversely, fixed torsion discrepancies admit Roy polynomials on *all* large scales by the root-of-unity product in the preceding note. Consequently the small-value transcendence-degree implication restricted to dyadic scales is still equivalent, rank by rank, to Schanuel. At a torsion discrepancy the interpolation separation fails identically for all large $L$ because there is an exact rational relation. No degree bound for an actual graph point follows from this argument.

## Arbitrarily long passing blocks at a fixed nontorsion point

Fix the rationally independent inputs $z_1=1,z_2=\sqrt2$. Set $\alpha_2=e^{\sqrt2}$ and let $\alpha_1=e\xi$ for $\xi$ on the unit circle. There exist fixed $\xi$ of infinite order for which the set of passing scales has **upper natural density one**. In fact we can require $e\xi$ transcendental over $\overline{\mathbb Q}(e^{\sqrt2})$, so the resulting tuple has transcendence degree exactly two. This is a counterexample only to inferring torsion from long blocks.

**Proof.** Choose $u_+>u$ still satisfying Roy’s upper bound. For each $M$ let $U_M$ be the set of phases admitting a polynomial at the original height and degree caps for which the original inequalities on absolute values are strict. Each $U_M$ is open, since the finitely many tests for one witness vary continuously with $\xi$. Every root of unity belongs to $U_M$ for all sufficiently large $M$: use the torsion product construction with the stronger exponent $u_+$. The threshold can depend on the root of unity.

For each $k\ge2$ the open set
$$V_k=\bigcup_{S\ge k}\ \bigcap_{M=S}^{S^k} U_M$$
contains all roots of unity and is therefore dense in the unit circle. Baire’s theorem gives a dense intersection of the $V_k$. Delete the countably many roots of unity and the countably many phases with $e\xi$ algebraic over $\overline{\mathbb Q}(e^{\sqrt2})$; the intersection remains dense. Fix one phase there. For each $k$ there is $S_k\ge k$ with passing block $[S_k,S_k^k]$. At the right endpoint the fraction of passing scales is at least $1-(S_k-1)/S_k^k$, which tends to one. Transcendence of $e^{\sqrt2}$ follows from Hermite–Lindemann. The selected $e\xi$ supplies a second algebraically independent coordinate.

There is a complementary gap statement. For a nontorsion phase and **any** fixed $h>1$, intervals $[M,M^h]$ with no passing scale occur arbitrarily far out. Otherwise successive passing scales would eventually satisfy $M_{k+1}\le (M_k+1)^h$, so (2) would force torsion. Thus the preceding example has lower natural density zero as well. All the statements concern one fixed tuple. No finite computation or choice of a new tuple at each cutoff is involved.

For the open case on an arithmetic curve, a genuine graph point has $\xi=1$ in every coordinate. There the rational approximants used in the proof are exact, so the determinant yields no information about the transcendence degree. Any attempt to use the scale argument on that case needs another arithmetic quantity.
