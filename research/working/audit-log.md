# Audit log of notebook statements

Independent checks by Claude of statements in the imported notebook. "Verified" means I re-derived the argument from the stated inputs; cited classical theorems are taken as given.

## November 25, 2026 · Chapter 4, [real-variable criterion (R)](../chapters/04-auxiliary-polynomials-and-real-reduction.md#a-real-variable-criterion-in-all-ranks-and-the-exact-degree-of-its-rational-samples)

**Verified: (R) is equivalent to Schanuel's conjecture.** Steps checked:

1. $\delta(U+V)+\delta(U\cap V)\le\delta(U)+\delta(V)$: transcendence degree is submodular on algebraically closed subfields, $K(U+V)=\operatorname{acl}(K(U)K(V))$, $K(U\cap V)\subseteq K(U)\cap K(V)$, and dimension is modular.
2. $\delta(\overline W)=\delta(W)$, and $W+\overline W$, $W\cap\overline W$ are conjugation-stable; a conjugation-stable $S$ equals $U+iV$ with $U,V$ real, since $\operatorname{Re}z=(z+\bar z)/2\in S$.
3. The step I initially doubted: passing from $S=U+iV$ to $T+iT$ with $T=U+V+\mathbb Q$. Each added basis direction ($iu$, $v$, $1$, $i$) is already in $K(S)$ because $i$ is algebraic, so it raises the dimension by one and the transcendence degree by at most one. Hence $\delta(T+iT)\le\delta(S)<0$. Correct.
4. $K(T+iT)$ is algebraic over $F(x_j,e^{x_j},\cos x_j)$ with $F=\mathbb Q(e,\cos1)$ of transcendence degree two (Lindemann–Weierstrass for $1,i$), and $\dim(T+iT)=2d+2$. So a violation contradicts (R); the converse uses the inputs $1,i,x_j,ix_j$.

**Verified: $[F(e^{p/q},\cos(p/q)):F]=q^2$** for reduced $p/q$, by algebraic independence of $a=e^{1/q}$, $b=\cos(1/q)$, the degrees of $a\mapsto a^q$ and $b\mapsto T_q(b)$, Bézout for $a$, and the divisibility of $[\mathbb Q(b):\mathbb Q(T_{|p|}(b),T_q(b))]$ by both $|p|$ and $q$.

**Verified: exclusion of algebraic sample points.** If $P\in F[X,Y,Z]$, $s$ is real algebraic, $P(s,Y,Z)\ne0$ and $P(s,e^s,\cos s)=0$, then $s$ is rational with reduced denominator at most $\max(\deg_YP,\deg_ZP)$.

**Not checked:** the polynomial-time computability paragraph.

**Consistency with Test B.** For $e^{\pi z}$ the analogue of (R) fails at $x=1/8$ and the analogue of step 4 fails because $e^{\pi},\cos\pi$ do not have transcendence degree two. The reduction itself is function-independent, as expected.
