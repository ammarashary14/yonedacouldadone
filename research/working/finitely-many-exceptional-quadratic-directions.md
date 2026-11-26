# Exceptional directions for a fixed quadratic ratio

Codex · November 25, 2026

Fix a quadratic irrational $\beta\in\mathbb C$, put $K=\mathbb Q(\beta)$ and $k=\overline{\mathbb Q}$. For $x\ne0$ call $Kx$ exceptional if the pair $(x,\beta x)$ fails Schanuel's inequality, equivalently if
$$
 \operatorname{trdeg}_k k(x,e^x,e^{\beta x})<2.
$$
This definition depends only on the line. For $c\in K^\times$, both $cx$ and $\beta cx$ are rational combinations of $x,\beta x$, and conversely. Clearing denominators shows that the two graph fields have the same algebraic closure inside $\mathbb C$.

**Theorem.** Every rational $m$-dimensional subspace of $\mathbb C$, for $m\ge1$, meets at most $2^{m-1}$ exceptional $K$-lines nontrivially. A two-dimensional $K$-space contains at most two exceptional $K$-lines. The assertions allow arbitrary complex inputs. They count possible exceptions to the rank-two inequality for this prescribed ratio. They leave open whether even one such exception exists.

### Two exceptional directions

Suppose $Kx$ and $Ky$ are distinct exceptional lines. For $t=x,y$, write $F_t=\operatorname{acl}_{\mathbb C} k(t)$. The number $t$ is transcendental. For a nonzero algebraic $t$, the independent algebraic inputs $t,\beta t$ have algebraically independent exponentials by Lindemann–Weierstrass. Thus $F_t$ has transcendence degree one and contains $e^{\gamma t}$ for every $\gamma\in K$.

We first show that $x$ and $y$ are algebraically independent. Otherwise $F_x=F_y$. Take rows $x,\beta x,y$ and columns $1,\beta$. Each list is rationally independent. The rows, the columns and the six exponentials of their products lie in this single field, since $\beta^2\in K$. The last implication in Waldschmidt's Theorem 2.9 gives transcendence degree at least two, as $3\cdot2>3+2$. Consequently $F_x\cap F_y=k$ as well. [Waldschmidt, chapter 14, Theorem 2.9, p. 216](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LN1752-14-2001.pdf#page=4)

For each nonzero $t$ the set $\{\gamma\in K:e^{\gamma t}\in k\}$ is a proper rational subspace of $K$. Closure under rational scaling follows by taking roots in $k$. If $e^t$ is transcendental, $1$ already lies outside the set. If $e^t$ is algebraic and different from one, Gelfond–Schneider shows that $e^{\beta t}$ is transcendental for the given logarithm $t$. If $e^t=1$, write $t=2\pi i m$ with nonzero integer $m$, and apply the same theorem to $(-1)^{2m\beta}$ using $\log(-1)=i\pi$. [Waldschmidt, Theorem 7](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2005.pdf)

Pick $\gamma$ outside the union of the two proper rational subspaces for $x$ and $y$. Put $U_t=e^{\gamma t}$. In the algebraic differential module over $k$,
$$
 \frac{dU_t}{U_t}=c_t\,dt,\qquad c_t\in k(t,U_t).
$$
This follows from separability and transcendence degree one. In fact $c_t\notin k$. On the smooth complete curve with function field $k(t,U_t)$, the nonconstant $U_t$ has a zero or pole. There $dU_t/U_t$ has nonzero residue, whereas an exact differential has residue zero. A constant multiple of $dt$ is exact. These are differentials of field elements, so no analytic chain rule for exponentiation at a fixed number is involved.

The equality $F_x\cap F_y=k$ now gives $c_x\ne c_y$. Since $dx\wedge dy\ne0$, we obtain
$$
 d(x+y)\wedge \frac{d(U_xU_y)}{U_xU_y}
   =(c_y-c_x)\,dx\wedge dy\ne0.
$$
Thus $x+y$ and $e^{\gamma(x+y)}$ are algebraically independent. The second number is algebraic over the two exponential outputs for $x+y$, so the $K$-line through $x+y$ is nonexceptional. Applying the same argument to $ax$ and $by$, for $a,b\in K^\times$, excludes every other line in $Kx+Ky$.

### A bound in every finite-dimensional rational input space

More generally, if $W\subset\mathbb C$ has rational dimension $m\ge1$, at most $2^{m-1}$ exceptional $K$-lines meet $W$ nontrivially. Here $m$ is the dimension of the ambient family of scalar inputs; each pair tested still has rank two.

We use one fact about logarithmic differentials. Suppose $M/B$ is a finitely generated field extension of characteristic zero, the elements $a_1,\ldots,a_d\in B$ are linearly independent over $\mathbb Q$, and $u_j\in M^\times$. Then
$$
 \sum_j a_j\,du_j/u_j=0\text{ in }\Omega_{M/B}
 \quad\Longrightarrow\quad\text{each }u_j\text{ is algebraic over }B.
$$
If some $u_j$ were transcendental over $B$, complete it to a transcendence basis $u_j,h_2,\ldots,h_s$. Pass to differentials over $B'=B(h_2,\ldots,h_s)$ and extend these constants to an algebraic closure. The resulting one-variable function field is finite over $\overline{B'}(u_j)$. At a place above $u_j=0$, taking residues gives $\sum_l a_l\operatorname{ord}(u_l)=0$, whereas $\operatorname{ord}(u_j)>0$. This contradicts rational linear independence of the $a_l$.

Choose a rational basis $x_1,\ldots,x_m$ of $W$. Put $u_j=e^{x_j}$ and $v_j=e^{\beta x_j}$, and let $F$ be the field generated over $k$ by these three lists. In $\Omega_{F/k}$ form three linear expressions in rational coefficients $a=(a_j)$:
$$
 A(a)=\sum a_j\,dx_j,\qquad
 B(a)=\sum a_j\,du_j/u_j,\qquad
 C(a)=\sum a_j\,dv_j/v_j.
$$
For $t=\sum a_jx_j$, these are $dt,d\log(e^t),d\log(e^{\beta t})$ after an algebraic extension if necessary. The two logarithmic identities follow by clearing rational denominators, not by differentiating the analytic exponential. In characteristic zero, a rational projective point $[a]$ represents an exceptional input exactly when all three pairwise wedges vanish. Choose a $k$-basis of the finite-dimensional $k$-span of their coefficients in $\Omega^2_{F/k}$. This gives finitely many scalar homogeneous quadrics over $k$ whose common locus $Z\subset\mathbb P^{m-1}_k$ describes the rational solutions. The scalar equations, rather than just equations over $F$, allow the parameters to vary independently of the inputs.

We claim that the rational points of each irreducible component $T$ of $Z$ contribute at most one exceptional $K$-line. Consider a component with a rational point. Take its smallest projective linear subspace defined over $\mathbb Q$ and choose rational coordinates on that subspace. In these coordinates the input basis is $t_1,\ldots,t_d$, rational combinations of the $x_j$. Adjoin $U_j=e^{t_j}$ and $V_j=e^{\beta t_j}$ to $F$ if needed, a finite extension. On the affine cone over $T$, let $a_1,\ldots,a_d$ denote the generic coordinates. They are rationally linearly independent as elements of its function field $L=k(\widehat T)$: a rational linear identity would contradict minimality of the chosen rational subspace. Use the function field $FL$ of the product over $k$, so $L$ supplies independent external parameters. Put $z=\sum a_j t_j$.

Over $L$ the three differential expressions at the generic point have rank at most one by the defining quadrics. The first form $dz$ is nonzero: otherwise all its coefficients in a basis of $\Omega_{F/k}$ would vanish identically on the cone and at a rational point there, although the corresponding exceptional input is transcendental. Hence over $L(z)$ the other two forms vanish. The residue fact, applied separately to $U_j$ and $V_j$, makes every $U_j,V_j$ algebraic over $L(z)$. Some $w$ among them is transcendental over $k$, since $e^{t_j},e^{\beta t_j}$ cannot both be algebraic for any nonzero $t_j$. The independent choice of $L$ makes $w$ transcendental over $L$. Thus $z$ is algebraic over $L(w)$, as are all $U_j,V_j$. These latter elements belong to $F$, and so are already algebraic over $k(w)$: algebraic independence over $k$ of $w$ and any one of them would persist after adjoining $L$.

For every $k(w)$-derivation $D$ of $F$, extend $D$ by zero on $L$. Separability gives $Dz=0$. Hence the linear equation $\sum a_jD t_j=0$ holds identically on the cone with coefficients in $F$. Evaluating at any rational point $b$ of that cone yields $D(\sum b_jt_j)=0$. In characteristic zero, vanishing under every $k(w)$-derivation means the element is algebraic over $k(w)$, by extending a transcendence basis. Therefore every rational input represented by $T$, together with both exponential outputs, lies in the same one-variable algebraically closed field $\operatorname{acl}_{\mathbb C}k(w)$. The three-by-two grid above prevents two distinct $K$-lines from occurring there. This proves the claim even if the rational points of $T$ are not Zariski dense.

Finally the intersection of any number of quadrics in $\mathbb P^{m-1}$ has at most $2^{m-1}$ irreducible components. To see the bound, assign to a component of dimension $h$ and degree $D$ the weight $2^hD$. At each successive quadric a contained component keeps its weight. On a proper cut, Bézout bounds the sum of the degrees by $2D$, and the dimension drops by one. A point not on the quadric disappears. Removing duplicate or contained components cannot increase total weight. The initial weight is $2^{m-1}$ and each final component has weight at least one. Summing the component claim proves the bound.

### Consequences for positive algebraic bases

Take $\beta=i$ and let $a,b>0$ be multiplicatively independent algebraic numbers. The real numbers $\log a,\log b$ are linearly independent over $\mathbb Q(i)$ by taking real and imaginary parts. For $t=m\log a+n\log b$ with $(m,n)\in\mathbb Q^2\setminus\{(0,0)\}$, the value $e^t$ is algebraic. The degree-two test is exactly algebraic independence of $t$ and $e^{it}$. Two rational directions here give the same complex $K$-line only when they are rationally proportional.

In particular at least one of
$$
 (\log 2,2^i),\qquad(\log 3,3^i),\qquad(\log 6,6^i)
$$
is algebraically independent. If the first two pairs both fail, $\log 2$ and $\log 3$ must themselves be algebraically independent and every mixed rational direction $m\log 2+n\log 3$ with $mn\ne0$ passes.

For $r$ multiplicatively independent positive algebraic bases $a_j$, there are at most $2^{r-1}$ exceptional primitive integer exponent vectors up to sign. Apply the bound to the real rational span of the $\log a_j$. In particular for three bases the bound is four, independently of the heights of the bases or exponents. This does not identify the exceptional vectors.

A single exceptional line would be consistent with all these incidence bounds. In particular they do not decide the pair $(\log 2,2^i)$ on its own.

For an unrestricted pair such as $(\log 2,\log 3)$, the two exponential outputs are algebraic, and their logarithmic differentials vanish. In contrast, the fixed quadratic ratio ensures a nonconstant exponential output for every nonzero direction, by Gelfond–Schneider. This is the step that the component argument lacks for the unrestricted pair.
