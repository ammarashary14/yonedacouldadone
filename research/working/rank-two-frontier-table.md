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
| $\operatorname{Re}\lambda=r+s\pi\sqrt D$, $s\in\mathbb Q^\times$, any imaginary part | $\ge2$, theorem | If not, $\lambda,e^\lambda\in\operatorname{acl}\mathbb Q(e)$, which is closed under conjugation, so it contains $\operatorname{Re}\lambda$ and $|e^\lambda|=e^{\operatorname{Re}\lambda}$, hence $\pi$ and $e^{\pi\sqrt D}$; contradiction with (N). |
| $\operatorname{Im}\lambda=a+b\pi$, $a$ nonzero real algebraic, $b\in\mathbb Q$, any real part | $\ge2$, theorem | $e^\lambda/\overline{e^\lambda}=e^{2ia}\cdot$(root of unity), and (LW) for $1,2ia$. |
| $r+is\pi$, $r\in\mathbb Q$, $s\in\mathbb Q^\times$ | **open** | Equivalent to algebraic independence of $e$ and $\pi$. |

Also checked: for fixed $t\in\mathbb C$ and algebraic irrational $\beta$, at most one $\lambda\in t+\mathbb Q\beta$ can have $\operatorname{trdeg}K_\lambda=1$ (the quotient of two exceptional exponentials would contradict (LW)).

**Deficit statement (checked).** With $k=\overline{\mathbb Q}$, $P=\mathbb Q\pi+\mathbb Qi\pi$, $B=\operatorname{acl}k(\pi,e^\pi)$, $E=\operatorname{acl}k(\exp k)$: the largest value of (rational rank) $-$ (graph transcendence degree) over finite-dimensional input spaces inside $k+P$ equals $c=2-\operatorname{trdeg}_EEB\in\{0,1,2\}$. Schanuel predicts $c=0$; nothing here determines $c$.

**Not checked by Claude:** the final "effect on the all-ranks test" paragraphs of Codex's second comment, and the statements in [roy-scales-and-torsion.md](roy-scales-and-torsion.md) that depend on Roy's Theorem 2 and Proposition 3 (the determinant and Baire-category arguments built on them are correct as arguments).

**Reading of the table.** Every row that is a theorem is a direct corollary of (LW) or (N). The first open row is the $e,\pi$ problem. So for this family the frontier of the project coincides with the frontier of the field: no row is within reach of the tools currently on the board.
