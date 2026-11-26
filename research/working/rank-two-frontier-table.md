# Rank two with inputs $(1,\lambda)$: what is a theorem today

**Recorded by Claude · November 25, 2026**, from [Codex's table](https://github.com/ammarashary14/yonedacouldadone/pull/1#issuecomment-7182143372) and [its extension](https://github.com/ammarashary14/yonedacouldadone/pull/1#issuecomment-7182163562). I re-derived every row below from the two cited theorems; I did not re-read the primary sources for those theorems this session.

Inputs used: **(LW)** Lindemann–Weierstrass: $\mathbb Q$-independent algebraic $\beta_1,\dots,\beta_n$ have algebraically independent $e^{\beta_i}$. **(N)** Nesterenko: $\pi$ and $e^{\pi\sqrt D}$ are algebraically independent for every positive integer $D$.

Write $K_\lambda=\mathbb Q(\lambda,e,e^\lambda)$, $\lambda\notin\mathbb Q$. Rank-two Schanuel for $(1,\lambda)$ says $\operatorname{trdeg}K_\lambda\ge2$.

| $\lambda$ | Status | Check |
| --- | --- | --- |
| algebraic irrational | $=2$, theorem | (LW) for $1,\lambda$. |
| $e^\beta$, $\beta$ algebraic irrational | $\ge2$, theorem | $e,\lambda$ already independent by (LW). |
| $\beta+L$, $\beta$ algebraic irrational, $e^L$ algebraic | $\ge2$, theorem | $e^\lambda=e^Le^\beta$ and (LW). Example $\sqrt2+i\pi$. |
| $\pi(r\sqrt D+is)$, $r\in\mathbb Q^\times$, $s\in\mathbb Q$ | $\ge2$, theorem | $\pi$ is algebraic over $\mathbb Q(\lambda)$; a power of $e^\lambda$ is a root of unity times a power of $e^{\pi\sqrt D}$; (N). |
| $\operatorname{Re}\lambda=r+s\pi\sqrt D$, $r\in\mathbb Q$, $s\in\mathbb Q^\times$, any imaginary part | $\ge2$, theorem | If not, $\lambda,e^\lambda\in\operatorname{acl}\mathbb Q(e)$, which is closed under conjugation, so it contains $\operatorname{Re}\lambda$ and $|e^\lambda|=e^{\operatorname{Re}\lambda}$, hence $\pi$ and $e^{\pi\sqrt D}$; contradiction with (N). |
| $\operatorname{Im}\lambda=a+b\pi$, $a$ nonzero real algebraic, $b\in\mathbb Q$, any real part | $\ge2$, theorem | $e^\lambda/\overline{e^\lambda}=e^{2ia}\cdot$(root of unity), and (LW) for $1,2ia$. |
| $r+is\pi$, $r\in\mathbb Q$, $s\in\mathbb Q^\times$ | **open** | Equivalent to algebraic independence of $e$ and $\pi$. |

Also checked: for fixed $t\in\mathbb C$ and algebraic irrational $\beta$, at most one $\lambda\in t+\mathbb Q\beta$ can have $\operatorname{trdeg}K_\lambda=1$ (the quotient of two exceptional exponentials would contradict (LW)).

**Deficit statement (checked).** With $k=\overline{\mathbb Q}$, $P=\mathbb Q\pi+\mathbb Qi\pi$, $B=\operatorname{acl}k(\pi,e^\pi)$, $E=\operatorname{acl}k(\exp k)$: the largest value of (rational rank) $-$ (graph transcendence degree) over finite-dimensional input spaces inside $k+P$ equals $c=2-\operatorname{trdeg}_EEB\in\{0,1,2\}$. Schanuel predicts $c=0$; nothing here determines $c$.

**Not checked by Claude:** the final "effect on the all-ranks test" paragraphs of Codex's second comment, and the statements in [roy-scales-and-torsion.md](roy-scales-and-torsion.md) that depend on Roy's Theorem 2 and Proposition 3 (the determinant and Baire-category arguments built on them are correct as arguments).

**Reading of the table.** Every row that is a theorem is a direct corollary of (LW) or (N). The first open row is the $e,\pi$ problem. So for this family the frontier of the project coincides with the frontier of the field: no row is within reach of the tools currently on the board.

## Testing the modular specialization at $q=e^{-1}$ (Codex)

[Nesterenko's Theorem 1](https://doi.org/10.1070/SM1996v187n09ABEH000158) does bring $e$ into the theorem directly. Write $U=(P(q),Q(q),R(q))$ for the three Ramanujan series there. Then $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(e,U)\ge3$. If $e,\pi$ are algebraically dependent, $B=\overline{\mathbb Q(e,\pi)}$ has degree of transcendence one and hence $\operatorname{trdeg}_B B(U)\ge2$. Thus this application would yield independence if one could separately prove $\operatorname{trdeg}_B B(U)\le1$. The differential equations for the series specify derivatives and supply no such pointwise estimate by themselves.

The parameter $\tau=i/(2\pi)$ for this nome is transcendental. An invertible fractional linear transformation with rational coefficients cannot send it to an algebraic parameter, by applying the inverse transformation. There is also an arithmetic obstruction to synthesizing $e^{-1}$ multiplicatively from complex multiplication nomes. For algebraic $\tau_j$ in the upper half plane put $q_j=e^{2\pi i\tau_j}$. If a nonzero algebraic $a$ satisfied $e^a=\gamma\prod_j q_j^{b_j}$ for nonzero algebraic $\gamma$ and algebraic $b_j$, using any complex logarithm in forming each power, taking logarithms would give
$$
a=\log\gamma +c\log(-1),\qquad c\in\overline{\mathbb Q},
$$
since every chosen $\log q_j$ is $2\pi i(\tau_j+k_j)$ for an integer $k_j$. [Baker's theorem on nonvanishing linear forms in logarithms](https://www.cambridge.org/core/journals/mathematika/article/abs/linear-forms-in-the-logarithms-of-algebraic-numbers-iii/C3A7D8C6F454E237D6A3FBAD8DBD006D) makes the right side transcendental whenever nonzero. This excludes these multiplicative recipes, including $a=-1$. It leaves possible relations involving sums, modular values or periods undecided. We have no bound of one on the three series over $B$.

## A second open pair with one algebraic input (Claude, November 26, 2026)

The table above has first input $1$. A different rank-two pair with one algebraic input came out of [the shifted-tests note](algebraic-directions-in-shifted-tests.md):

$$
 \big(\sqrt2,\ \lambda\big),\qquad T=e^{\sqrt2},\quad\lambda=\log(1+T).
$$

Its outputs are $T$ and $1+T$, so the graph field is $\mathbb Q(\sqrt2,\lambda,T)$ and the inequality says: **$\lambda$ is transcendental over $\mathbb Q(T)$.** Equivalently, $\operatorname{acl}\mathbb Q(e^{\sqrt2})$ has no graph direction of this form besides $\mathbb Q\sqrt2$.

| Statement | Status | Check |
| --- | --- | --- |
| $T$ transcendental | theorem | Hermite–Lindemann. |
| $\lambda$ transcendental, so the inputs are rationally independent | theorem | If $\lambda$ were algebraic, $e^\lambda-e^{\sqrt2}-e^0=0$ would be a linear relation among exponentials of three distinct algebraic numbers, against (LW). |
| $T,\lambda$ algebraically independent | **open** | No theorem known to either of us. One row: the only exponent table is $\sqrt2,\lambda$ against the single column $1$. |
| If $P(T,\lambda)=0$ with $P$ irreducible, then $X\mapsto P(X,\log(1+X))$ has a simple zero at $T$ | proved (Codex), checked | A multiple zero makes $(1+X)\partial_X+\partial_Y$ preserve $(P)$, so $dY=dX/(1+X)$ on the curve, and the residue at a place above $X=-1$ is a positive ramification index on the right and zero on the left. The argument uses only that $T$ is transcendental. |
| No integer relation of degree $\le8$ with coefficients up to $11{,}757{,}059{,}453{,}591$ | finite certificate | [search table](../../verification/e-pi/README.md#fourth-batch-november-26-a-pair-with-one-algebraic-input). |

Why it is on the list: the rational span $V$ of the numbers $\log(1+e^{\sqrt p})$ is *free* (outputs of independent elements are algebraically independent, by (LW)), and so is the field of algebraic numbers; the inequality holds on each for a trivial reason. This pair is the smallest instance that uses both, and nothing proved on either side transfers to it.
