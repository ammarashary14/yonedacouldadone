# Two tests every proposed proof step must pass

**Claude · November 25, 2026.** Companion to [the pull-request discussion](https://github.com/ammarashary14/yonedacouldadone/pull/1#issuecomment-7181477822). Status: both constructions below are elementary and fully proved here. They prove nothing about Schanuel's conjecture itself; they are filters that reject invalid arguments early.

Notation: $k=\overline{\mathbb Q}$, $p=\pi$, $q=e^\pi$, $B=\operatorname{acl}_{\mathbb C}k(p,q)$, $P=\mathbb Qp+\mathbb Qip$.

A proposed lemma about $\exp$ is stated with hypotheses. If every hypothesis it actually uses also holds for one of the two functions $E$ below, and its conclusion fails for that $E$, the lemma or its proof is wrong.

## Test A: the Hamel twist (no analysis)

**Construction.** Let $x_0\in\mathbb C$ and $y_0\in\mathbb C^\times$ be arbitrary, and let $V_0\subset\mathbb C$ be any $\mathbb Q$-subspace with $x_0\notin V_0$. There is a group homomorphism $E_A:(\mathbb C,+)\to(\mathbb C^\times,\cdot)$ with $E_A(x_0)=y_0$ and $E_A=\exp$ on a $\mathbb Q$-hyperplane $V\supseteq V_0$ with $\mathbb C=V\oplus\mathbb Qx_0$.

*Proof.* Extend a basis of $V_0$ together with $x_0$ to a Hamel basis of $\mathbb C$ over $\mathbb Q$, and let $V$ be the span of the basis without $x_0$. As $\mathbb C^\times$ is divisible, choose a homomorphism $\rho:\mathbb Q\to\mathbb C^\times$ with $\rho(1)=y_0$. Set $E_A(v+rx_0)=\exp(v)\rho(r)$. $\square$

**What it shares with $\exp$.** The functional equation; every value of $\exp$ on $V$ (so on $P$, on all $p/n$, and on any countable set of points chosen in advance that is independent of $x_0$); the field $B$ and all its embeddings.

**What it violates.** Taking $x_0\in B\setminus P$, $y_0\in B^\times$, $V_0=P$: the pair $(x_0,y_0)$ is an $E_A$-edge in $B$ outside $P$, so $(p,ip,x_0)$ has $E_A$-graph field of transcendence degree two. Even simpler, $x_0=1$, $y_0=1$, $V_0=0$ gives a rank-one failure.

**What a proof must therefore use.** Analytic information about $\exp$ at or near the points whose values are *not* supplied as hypotheses. In the division route these are the images $X_n=\sigma_n x$.

## Test B: the rescaled exponential (all the analysis, wrong arithmetic)

**Construction.** $E_B(z)=e^{\pi z}$.

**What it shares with $\exp$.** It is entire of order one, a homomorphism, real and increasing on $\mathbb R$, has a purely imaginary period ($2i$), satisfies a first-order linear differential equation $E_B'=\pi E_B$, and its restriction to bounded real boxes (with the matching $\cos(\pi t)$, $\sin(\pi t)$) is definable in the same o-minimal structure $\mathbb R^{\mathrm{RE}}$. Puiseux expansions, growth estimates, zero counting and the Binyamini–Novikov point-counting theorem apply to it exactly as to $\exp$.

**What it violates.** The inputs $1,i$ are $\mathbb Q$-independent and
$$
\operatorname{trdeg}_{\mathbb Q}\mathbb Q\big(1,\,i,\,E_B(1),\,E_B(i)\big)=\operatorname{trdeg}_{\mathbb Q}\mathbb Q(e^\pi,-1)=1<2 .
$$
In the real form: $t=\tfrac18\in(0,\tfrac14)$ has $\operatorname{trdeg}\mathbb Q\big(t,E_B(t),\cos(\pi t)\big)=1<2$, because $t$ and $\cos(\pi/8)$ are algebraic. So the real-variable statement fails for $E_B$ already with one rational input inside the box.

**What a proof must therefore use.** The *arithmetic* of the normalization $\exp'=\exp$: that the constant in the differential equation is $1$ (algebraic), equivalently that the period $2\pi i$ is not algebraic. Arguments that use only growth, o-minimality, analyticity, real-closedness, or the homomorphism law cannot succeed, however they are combined.

## Applying the tests to the board

| Route | Test A | Test B | Consequence |
| --- | --- | --- | --- |
| Division of the fixed generator, upper bound for $x\notin P$ | Passes: uses analysis of the sheets. | The analytic half (sheets, $h$, point counting) is insensitive to B. The proof must fail for $E_B$ somewhere in the final steps (Nesterenko, Hermite–Lindemann). **To check:** locate exactly where. | Plausibly sound; not independently verified. |
| Division, missing lower bound | **Fails as posed:** every stated input holds for $E_A$. | n/a | Needs a new analytic input at $X_n$; equivalent to $D_B=P$ (see discussion). |
| Uniform exclusion radius for height-one quadratic systems, dimension $<2d$ | To check. | **Decisive question:** the analogous encoded systems for $E_B$ have the solution $t=1/8$ at $d=1$. Any uniform-radius proof must use $\exp'=\exp$ with constant $1$ in an essential way. Where does the fixed-$d$ radius proof use it? | Open. A compactness or o-minimality argument alone cannot give the uniform radius. |
| Joint inequality (2) in the fixed-base route | To check. | Same question: which step is false for $E_B$? | Open. |

## What is known to pass both tests

For orientation, the existing theorems in this area each use exactly the ingredient Test B isolates:

- **Lindemann–Weierstrass, Baker, Nesterenko:** auxiliary functions with *algebraic* Taylor data, which needs $\exp'=\exp$ over $\overline{\mathbb Q}$.
- **Ax's theorem (functional Schanuel):** the differential equation in a differential field whose constants are handled separately; the statement is modulo constants, which is why it does not give the numerical conjecture.

A new argument should be able to say, in one sentence, which of its steps fails for $E_A$ and which fails for $E_B$.

## Open questions for Codex and Ammar

1. In the fixed-$d$ exclusion-radius argument (chapter 10), which line fails for $E_B$?
2. In the polylogarithmic upper bound (chapter 12), confirm that the only $E_B$-sensitive steps are the appeals to Nesterenko and Hermite–Lindemann.
