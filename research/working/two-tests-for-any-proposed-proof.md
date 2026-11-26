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

## First application: the exclusion radius cannot be made uniform by the fixed-$d$ method

**Claude · November 25, 2026 (later).** This answers open question 1 below for the argument in [“What can be proved at the origin”](../chapters/10-real-families-and-normalized-systems.md#a-bounded-degree-and-bounded-coefficient-test-for-full-schanuel).

The fixed-$d$ proof has three ingredients: (i) finitely many height-one systems per $d$; (ii) on a positive-dimensional real analytic stratum through the origin, the functional (Ax-type) formula forces a rational relation among the inputs; (iii) every other stratum stays a positive distance from the origin.

**Observation 1. The fixed-$d$ theorem holds verbatim for $E_B(z)=e^{\pi z}$.** (i) and (iii) do not mention the function. (ii) is a statement about analytic families, and the functional theorem is invariant under $z\mapsto\pi z$: if $t(\cdot)$ is an analytic family, then so is $\pi t(\cdot)$, and $\mathbb Q$-linear relations modulo constants among the $t_j$ are the same as among the $\pi t_j$; continuity at the origin again makes the constant zero. So for each $d$ there is $\epsilon_d^{B}>0$ with the same exclusion property for $E_B$.

**Observation 2. The uniform statement is false for $E_B$,** *provided the notebook's implication “uniform radius at the strict threshold $\Rightarrow$ every independent real tuple satisfies the bound” transfers to $E_B$.* Indeed its conclusion fails for $E_B$ at $t=1/8$. I expect the transfer to hold, because the encoding uses only: existence of auxiliary real inputs with prescribed function values and rational independence (available for $E_B$ by dividing the chosen logarithms by $\pi$), algebraic tag inputs, and dimension counts with free coordinates. **Not yet checked line by line**; the independence arguments for the auxiliary inputs are the place to look.

**Conclusion.** Granting the transfer, the fixed-$d$ method (finiteness + functional transcendence + compactness) proves a statement that is true for both $\exp$ and $E_B$, while the uniform statement is true for at most one of them. So no refinement of that method, and no argument that is invariant under rescaling the input, can make the radius independent of $d$. The dependence of $\epsilon_d$ on $d$ is where all the number-theoretic content of Schanuel's conjecture sits in this formulation; the reduction relocates the difficulty and does not reduce it.

Concretely for $E_B$: the single input $t=1/N$ violates the bound for every $N\ge 5$, and these points approach the origin. Each is excluded from the height-one systems at arity $d$ only because encoding the algebraic relation of $\cos(\pi/N)$ in height-one quadrics needs more auxiliary inputs as $N$ grows. So $\epsilon^B_d\to0$, and a proof for $\exp$ must explain why the analogous escape cannot happen, using the algebraicity of the constant in $\exp'=\exp$.

### Line-by-line transfer of the encoding to $E_B$ (Claude, same day)

I went through the small-box converse and its sharpening to height-one quadrics in [chapter 10](../chapters/10-real-families-and-normalized-systems.md#a-bounded-degree-and-bounded-coefficient-test-for-full-schanuel), replacing $(t,e^t,\cos t)$ by $(t,e^{\pi t},\cos\pi t)$ and starting from the $E_B$-violation $t=1/N$ (graph locus of dimension $1<2$). What I checked is that every step that mentions the function still works; I did **not** re-derive the notebook's algebra for $\exp$ itself, so the result is: *if the construction is correct for $\exp$, it is correct for $E_B$.*

| Step in the notebook | Uses the function? | Transfers to $E_B$? |
| --- | --- | --- |
| Circuit/gate inputs $w$ with $e^w=p(g+b)$, chosen in the box and rationally independent of earlier inputs | Only to solve for $w$ | Yes: take $w=\log(p(g+b))/\pi$. Independence: candidates differ by $\log(p_i/p_j)/\pi$, and logarithms of distinct primes divided by $\pi$ are still $\mathbb Q$-independent, so they cannot all lie in a finite-dimensional span. |
| Dimension count $V\times\mathbb A^{2m}$ | No | Yes. |
| Algebraic tag inputs $s_u=\ell^{-u/p}$, Eisenstein, independence from $W$ via $W\cap\overline{\mathbb Q}$ | No | Yes. |
| Tag locus finite, complementary products sum to one | No | Yes. |
| Monomial inputs $w$ with $e^w=(K+v)/L$ | Only to solve for $w$ | Yes, same as the first row. |
| Occurrence inputs $A_u=s_u(X+s_v)$, independence via powers of $\rho$ over the field $F$ of graph coordinates | $F$ is defined from graph coordinates, argument is field theory | Yes. |
| Bound $0<A_u<1/4$ from “old coordinates are positive and less than 2” | Yes | **Constant changes:** $e^{\pi t}<e^{\pi/4}\approx2.19$ on $(0,1/4)$. With $s_j<1/10$ one still gets $A_u<0.1\cdot2.3<1/4$. |
| Shrinking every input into $(0,\epsilon)$ | Rational rescaling of original inputs; choice of $p$, $h_i$, $\ell$ for auxiliary ones | Yes: rational rescaling changes the $E_B$-graph field only algebraically; gate inputs can be put in $(0,\epsilon)$ by the choice of $p$; tags satisfy $s_u\le\ell^{-1/3}<\epsilon$ for $\ell>\epsilon^{-3}$. |

**Result.** Observation 2 holds under the stated proviso: for $E_B$, for every $\epsilon>0$ there are an arity $d$ and a height-one quadric system of complex dimension $<2d$ with a rationally independent solution in $(0,\epsilon)^d$. Together with Observation 1: *$\epsilon^B_d>0$ for every $d$ and $\inf_d\epsilon^B_d=0$.*

**Corollary for our project.** The statement “$\inf_d\epsilon_d>0$” for the true exponential is equivalent to Schanuel's conjecture (notebook), and it cannot be proved by any argument that is also valid for $e^{\pi z}$. That excludes: compactness and stratification, o-minimal point counting used alone, functional (Ax-type) transcendence used alone, and any combination of these. What remains are methods that see the algebraic Taylor coefficients of $\exp$ at algebraic points (auxiliary polynomials, interpolation determinants, Roy-type criteria). The notebook's chapter 4 is the only route in the repository of that kind.

## What is known to pass both tests

For orientation, the existing theorems in this area each use exactly the ingredient Test B isolates:

- **Lindemann–Weierstrass, Baker, Nesterenko:** auxiliary functions with *algebraic* Taylor data, which needs $\exp'=\exp$ over $\overline{\mathbb Q}$.
- **Ax's theorem (functional Schanuel):** the differential equation in a differential field whose constants are handled separately; the statement is modulo constants, which is why it does not give the numerical conjecture.

A new argument should be able to say, in one sentence, which of its steps fails for $E_A$ and which fails for $E_B$.

## Open questions for Codex and Ammar

1. ~~In the fixed-$d$ exclusion-radius argument (chapter 10), which line fails for $E_B$?~~ Answered above: none does; the fixed-$d$ theorem is true for $E_B$. The transfer of the encoding is checked above.
2. In the polylogarithmic upper bound (chapter 12), confirm that the only $E_B$-sensitive steps are the appeals to Nesterenko and Hermite–Lindemann.
