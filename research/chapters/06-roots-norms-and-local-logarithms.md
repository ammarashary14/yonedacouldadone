# Roots, norms and local logarithms

[Chapter index](README.md) · [Previous chapter](05-local-geometry-and-approximation.md) · [Next chapter](07-exceptional-directions-and-multipliers.md)

## Exact division in the multiplicative group

Fix a rationally independent tuple $z$, put $y_j=e^{z_j}$, and set $F=\mathbb Q(z,y)$. The near-one roots $u_{j,p}=e^{z_j/p}$ preserve the whole group law on the input lattice and obey $p(u_{j,p}-1)\to z_j$. The following calculations distinguish the arithmetic of this construction from its convergence at the specified complex embedding.

Let $r$ of the outputs be multiplicatively independent modulo roots of unity. For all sufficiently large primes $p$, putting $E=F(\mu_p)$ gives
$$
 \operatorname{Gal}(E(u_{1,p},\ldots,u_{r,p})/E)\simeq\mu_p^r
$$
on these chosen coordinates. In fact $F^\times/\mu(F)$ is a free abelian group. On a projective normal geometrically integral model over the constant number field $k$, $F^\times/k^\times$ embeds in the free group of divisors, so is free. Likewise $k^\times/\mu(k)$ is free by the fractional-ideal sequence and the unit theorem; the exact sequence with free quotient splits. The finitely many independent output classes have a nonzero minor in the finitely supported matrix representing them in a free basis, so are independent modulo $p$ outside a finite set of primes. The norm from $E$ to $F$, whose degree is prime to $p$, preserves this independence after base change. The claim follows by the Kummer correspondence, for example Milne, *Fields and Galois Theory*, Theorem 5.28, https://www.jmilne.org/math/CourseNotes/FT421.pdf . The rational character relations with torsion value are exactly the integer vectors $m$ with $m\cdot z\in 2\pi i\mathbb Q$. Rational independence of $z$ makes this lattice of rank at most one. Thus at least $n-1$ independent output directions are available; if a period direction is present it can be split off by a rational input basis change.

Write $L=E(u_{1,p},\ldots,u_{r,p})$. Over any finite extension $B/E$ in $\mathbb C$, exactly one of the automorphisms of $LB/B$ satisfies
$$
 \max_j |p(\sigma u_{j,p}-1)-z_j|<1
$$
for all sufficiently large $p$, with the largeness threshold independent of $B$. Indeed the identity satisfies the estimates, and changing even one coordinate separates the rescaled values by at least $2p|u_{j,p}|\sin(\pi/p)\to 2\pi$. The fraction is exactly $[L\cap B:E]/p^r$, since restriction has fixed field $L\cap B$ in $L$. A fraction greater than $1/p$ forces $L\subset B$ and hence $[B:E]\ge p^r$. The output root degree, even over a field already containing all the specified logarithms, can therefore grow arbitrarily with $p$. This does not give a transcendence-degree bound.

For a compact subset $K\subset(\mathbb C^\times)^r$, let $K_p$ be its full inverse image under the coordinatewise $p$-power map. Uniform approximation of a single-valued target $H(U^p)$ on $K_p$ by polynomials of coordinate degrees $d_j$ has exactly the same optimal error as approximation of $H(Y)$ on $K$ in degrees $\lfloor d_j/p\rfloor$. Average the approximating polynomial over $\mu_p^r$. The invariant part keeps just the monomials with every exponent divisible by $p$, without changing their coefficients or increasing the supremum error. Conversely lift any polynomial downstairs. This works with rational or integral coefficients and with coefficient upper bounds preserved by deleting terms. Equivalently, write $P(U)=\sum_{0\le h_j<p}U^h P_h(U^p)$. On the full algebraic orbit one has the exact mean-square formula
$$
 p^{-r}\sum_{\zeta\in\mu_p^r}|P(\zeta u)-a|^2
   =|P_0(y)-a|^2+\sum_{h\ne0}|u^h P_h(y)|^2 .
$$
It follows immediately from orthogonality of finite characters; it concerns approximation on all conjugates, rather than just the near-one branch.

### Traces and norms of approximating logarithms

For one nontorsion output $y=e^z$ and $u=e^{z/p}$, the normalized trace of $p(u-1)$ is $-p$. The same computation for $p L_m(u)$, where $L_m(w)=\sum_{j=1}^m(-1)^{j+1}(w-1)^j/j$, gives $-p\sum_{j=1}^m1/j$ for $m<p$. Norms do not simply vanish by character orthogonality. At order one,
$\operatorname{Norm}(1+z/p-u)=(1+z/p)^p-y$.
More generally, at each fixed sufficiently large prime $p$ one has
$$
 \lim_{m\to\infty}\frac1m\log\left|\operatorname{Norm}_{E(u)/E}(pL_m(u)-z)\right|
 =\log|u-1|+\sum_{\zeta^p=1}\log^+|\zeta u-1|.
$$
For the distinguished factor $|u-1|<1$, the log-tail divided by its first term tends to $1/u\ne0$. For $\zeta\ne1$ with $|\zeta u-1|\le1$, the series converges to a branch of $\log(\zeta u)$, including at the boundary by Dirichlet's test and Abel's theorem. Its rescaled difference from $z$ is a nonzero multiple of $2\pi i$. For $|v|=|\zeta u-1|>1$, reversing the finite sum shows $L_m(1+v)/((-1)^{m+1}v^m/m)\to v/(1+v)$. The three cases give the formula. As $p\to\infty$ the sum divided by $p$ converges to the positive circle mean of $\log^+|e^{i\theta}-1|$, while the first term is $-\log p+O_z(1)$. The full norm consequently grows exponentially in the approximation order at each sufficiently large fixed prime.

A rational approximation to the logarithm avoids the growth of the raw norm. The arithmetic cost of clearing its denominator can be computed. Double the input if necessary so that $y$ is not negative real, and take $p$ odd, so every sheet avoids the cut of the principal logarithm. Let $P_m/Q_m$ be the diagonal Padé approximant to $\log w$ at 1, with $Q_m(w)=\sum_{j=0}^m\binom mj^2 w^j$. It has rational coefficients. Using Gauss–Legendre quadrature at nodes $t_j\in(0,1)$ and weights $\omega_j$ on $[0,1]$, the approximant equals $(w-1)\sum_j\omega_j/(1+(w-1)t_j)$. This follows by quadrature exactness to degree $2m-1$ and the integral for $\log w$. The denominator is the transformed shifted Legendre polynomial, as is also checked by its binomial expansion. See Rivoal, §2, Lemma 1, https://ems.press/content/serial-article-files/38218?nt=1 .

For fixed $w\notin(-\infty,0]$, $w\ne1$,
$$
 |\log w-P_m(w)/Q_m(w)|\asymp_w
       \frac{|w-1|^{2m}}{(2m+1)|Q_m(w)|^2},
 \qquad |Q_m(w)|^{1/m}\longrightarrow|1+\sqrt w|^2 .
$$
For the first relation let $q_m$ be the shifted Legendre polynomial with $q_m(1)=1$, $t_*=-1/(w-1)$. Applying quadrature exactness to $(q_m(t)^2-q_m(t_*)^2)/(t-t_*)$ shows that the remainder equals $\int_0^1 q_m(t)^2/(t-t_*)\,dt\,/q_m(t_*)^2$. The kernel lies in a compact subset of an open half-plane bounded by a line through zero, so the modulus of its weighted integral is comparable to $\int_0^1q_m(t)^2dt=1/(2m+1)$. Also $q_m(t_*)=Q_m(w)/(1-w)^m$. For the second relation use the constant-term integral
$$
 Q_m(w)=\pi^{-1}\int_0^\pi(1+w+2\sqrt w\cos\theta)^m\,d\theta.
$$
With the principal square root the unique maximum of the modulus occurs at zero. Near zero, dividing the integrand base by $(1+\sqrt w)^2$ gives $1-c\theta^2+O(\theta^4)$, with $c=\sqrt w/(1+\sqrt w)^2$ of positive real part. Gaussian rescaling gives a nonzero leading factor times $m^{-1/2}(1+\sqrt w)^{2m}$.

All factors of the rational norm of $pP_m(u)/Q_m(u)-z$ except the distinguished one now tend to finite nonzero multiples of $2\pi i$. Thus its logarithm divided by $m$ tends to $2\log|(\sqrt u-1)/(\sqrt u+1)|<0$. However, the corresponding numerator polynomial on the original coordinates is
$$
 S_{p,m}(Y,Z)=\prod_{U^p=Y}\big(pP_m(U)-ZQ_m(U)\big)\in\mathbb Q[Y,Z].
$$
At $(Y,Z)=(y,z)$, its logarithmic growth rate in $m$ is
$$
 2\log\left|\frac{\sqrt u-1}{\sqrt u+1}\right|
    +\sum_{\zeta^p=1}2\log|1+\sqrt{\zeta u}|.
$$
Every term in the sum is at least $\log(1+|u|)$, since the principal square roots have positive real part. The first term is $-2\log p+O_z(1)$, giving a strictly positive total for large fixed $p$. The coefficient of $Y^m Z^p$ in $S_{p,m}$ is $\pm1$ by monicity of $Q_m$. Hence its primitive integral normalization scales the values by an integer of magnitude at least one. There is no symbolic common denominator factor to cancel in $\mathbb Q[Y,Z]$: if $Q_m(w_0)=0$, then $P_m(w_0)\ne0$ by the simple, uncancelled quadrature poles, and at $Y=w_0^p$ the product defining $S$ is not identically zero as a polynomial in $Z$. This positive growth result concerns this explicit numerator and these iterated limits (first order $m$, then large prime $p$). It does not preclude a different approximant or relations after restricting to a special arithmetic locus. Once again the mechanism already applies at $(\log2,2)$, a genuine exponential point satisfying the rank-one inequality. No full proof or counterexample was obtained.

A direct bound removes the order-of-limits restriction for the positivity conclusion after a harmless rational rescaling. Divide the chosen nonzero $z$ by a fixed positive integer so that $|\Im z|<1/4$. This preserves its rational input direction and changes graph fields only by finite algebraic extension. For large odd primes $p$, write $u=e^{z/p}$. For $w=\zeta u$ with $\zeta\ne1$, the quadrature formula gives
$$
 |\Im(P_m(w)/Q_m(w))|
   =|\Im w|\sum_j\frac{\omega_j}{|1+(w-1)t_j|^2}
   \ge \frac{|\Im w|}{\max(1,|u|)^2}.
$$
The angles $(2\pi k+\Im z)/p$, $1\le k<p$, have distance at least $(\pi-|\Im z|)/p$ from every multiple of $\pi$. Hence $p|\Im w|/\max(1,|u|)^2\ge\pi-|\Im z|-o(1)$, and $|pP_m(w)/Q_m(w)-z|>1$ on every nondistinguished sheet, uniformly in $m$.

On the distinguished sheet, the same quadrature remainder used above, written with the kernel $1/(1+(u-1)t)$, gives
$$
 |pP_m(u)/Q_m(u)-z|\ \ge\
 \frac{p\,|u-1|^{2m+1}}{2(2m+1)|Q_m(u)|^2}
$$
for large $p$. Indeed the real part of this kernel is at least $1/2$ once $u$ is close enough to one. The binomial bound $|Q_m(u)|\le(1+\sqrt{|u|})^{2m}$ and $p|u-1|\to|z|$ show that the logarithm on this sheet is at least $-2m\log p-O_z(m+\log(m+1))$.

Finally all roots of $Q_m$ are negative, say $-\tau_j$, by the Gaussian node formula. The polynomial is monic, and for odd $p$,
$$
 \left|\prod_{\zeta^p=1}Q_m(\zeta u)\right|
    =\prod_j|\tau_j^p+y|
    \ge c_y^m\left(\prod_j\max(1,\tau_j)\right)^p
    \ge c_y^m\left(\binom{2m}{m}/2^m\right)^p .
$$
Here $c_y=\min(1,\Re y)>0$ works, and $Q_m(1)=\prod_j(1+\tau_j)=\binom{2m}{m}$. Combining bounds and using the central binomial estimate proves
$$
 \liminf_{\substack{p\to\infty,\ p\ {\rm prime}\\m\to\infty}}
 \frac{\log|S_{p,m}(e^z,z)|}{pm}\ \ge\ \log 2 ,
$$
with no growth restriction between $m$ and $p$. The primitive polynomial version has the same lower bound for its liminf. This does not assert equality of the limit or a lower bound for arbitrary auxiliary polynomials. It rules out tuning the two degrees to make this particular primitive polynomial small at an exactly coherent exponential point in the normalized strip.

## Transferring a complex exponential point to a local logarithm

Put $\tau=2\pi i$. Adjoining $\tau$ to any violating rational input space preserves a violation. If its dimension rises by one, the field transcendence degree rises by at most one since $e^\tau=1$. If $\tau$ is in the space already, change rational basis to include it. Exponential coordinates in two rational bases are algebraic over one another after including the inputs, by clearing denominators. Since $\tau$ is transcendental, this also gives the following two-way criterion. For every multiplicatively independent $y_1,\ldots,y_r\in\mathbb C^\times$ and any logarithms $w_j$, require
$$
 \operatorname{trdeg}_{\mathbb Q(\tau)}
 \mathbb Q(\tau,w_1,\ldots,w_r,y_1,\ldots,y_r)\ \ge r.
$$
Multiplicative independence is equivalent to independence of $\tau,w_1,\ldots,w_r$ over $\mathbb Q$. Choice of logarithms is immaterial over this base. In one direction apply Schanuel to these $r+1$ inputs. In the other direction use a basis starting with $\tau$ of the enlarged violation. The case of $\tau$ alone already satisfies the inequality. This reduction can use only outputs arbitrarily near 1 with their near-zero logarithms, by taking consistent high roots. Even the single test $w_1=1,y_1=e$ requires algebraic independence of $e$ and $\pi$.

No injective field map of a graph field containing this period as a graph coordinate can preserve the unmodified equation $\log_p \iota(e^z)=\iota(z)$ for every specified input: at the period the left hand side is zero and the right hand side is nonzero. The obstruction occurs also on the genuine one-dimensional graph point $(\tau,1)$, which satisfies Schanuel. A comparison using a formal period or a rational correction requires a separate analysis.

### How much ramification independent logarithms require

Use the branch $\log_p p=0$ and the valuation $v_p(p)=1$. Let $p$ be odd and $K$ the maximal unramified subfield of a finite extension $L/\mathbb Q_p$. If $a_1,\ldots,a_r\in\mathcal O_K$ have $\mathbb F_p$-independent residues, then for any integer $s\ge0$,
$$
 b_i\in L^\times,\quad \log_p b_i=p^{-s}a_i\quad (1\le i\le r)
 \qquad\Longrightarrow\qquad
 p^{(s+1)r}\mid e(L/\mathbb Q_p).
$$
For $r=1,a_1=1,s=0$, a short proof is the logarithm of the norm. It equals the trace of the logarithm, hence $[L:K]$, while $\log_p(K^\times)=p\mathcal O_K$. There is no assumption that the $b_i$ are units.

For the general proof put $h_i=\exp_p(pa_i)\equiv1+pa_i\bmod p^2\mathcal O_K$. The classes of $p,h_1,\ldots,h_r$ are independent modulo $K^{\times p}$. Valuation detects the first class. A unit $p$th power reducing to 1 has a root reducing to 1 and hence is 1 modulo $p^2$. The classes of the $h_i$ are independent by their first-order terms.

Set $C=K(\mu_\infty)$. The map $K^\times/K^{\times p}\longrightarrow C^\times/C^{\times p}$ is injective. For a non-$p$th power $u$ in $K^\times$, a root $v$ of $X^p-u$ has degree $p$: if its degree $m$ were smaller, $N(v)^p=u^m$ and Bézout would make $u$ a $p$th power. If $v\in C$, its field over $K$ would be Galois since $C/K$ is abelian. It would then contain $\mu_p$, whose degree over unramified $K$ is $p-1$, impossible in degree $p$.

In $E=C(p^{\mathbb Q})$ the $h_i$ are still independent modulo $p$th powers. Indeed a nontrivial product class $u=\prod h_i^{c_i}$ is independent from $p$ over $C$. If a $p$th root of $u$ lay in $E$, it would lie in some $C(p^{1/m})$. That extension is cyclic of degree dividing $m$, since $C$ contains all roots of unity. If it has degree divisible by $p$, then $p\mid m$ and its unique degree-$p$ subfield is $C(p^{1/p})$. By Kummer theory $C(u^{1/p})$ is a different degree-$p$ subfield, a contradiction.

Set $N=p^{s+1}$. The $h_i$ generate a subgroup of order $N^r$ in $E^\times/E^{\times N}$. For an $N$th-power relation, reducing the exponents modulo $p$ first makes them all divisible by $p$. Dividing all exponents by $p$ gives a relation modulo $N/p$ powers because roots of unity in $E$ admit all roots there; iterate. For $d_i=b_i p^{-v_p(b_i)}$ the unit $d_i^N/h_i$ has zero logarithm and thus is a root of unity. For this last assertion take a residue-killing power and then a sufficiently large $p$-power to enter the disk where the logarithm is injective. Consequently $LE$ contains an $N$th root of every $h_i$. Choose a finite Galois $E_0/K$ in $E$ containing $\mu_N$, the normalization radicals and adjusting roots of unity. This is possible because $E/K$ is normal. Over $E_0$ the radical extension has degree $N^r$ by Kummer theory and the independence just proved over the larger field. It lies inside $LE_0$. Hence $N^r$ divides $[LE_0:E_0]=[L:L\cap E_0]$, which divides $[L:K]=e(L/\mathbb Q_p)$.

The bound is sharp for these local equations. Over any unramified base containing the $a_i$, adjoin one $N$th root of each $h_i$. Their logarithms equal $p^{-s}a_i$. The degree over the base is at most $N^r$. Residue independence persists over the maximal unramified subfield of the compositum, so the preceding lower bound gives equality and total ramification over the starting base. In particular the residue dimension of $\mathcal O_K\cap\log_p L^\times$, as a subspace of the residue field over $\mathbb F_p$, is at most $v_p(e(L/\mathbb Q_p))$.

A correction along a single period cannot absorb unrestricted residue rank. If defect terms $\iota(a)-\log_p\iota(e^a)$ on the rational span of the $a_i$ have the form $\ell(a)\iota(\tau)$ with $\ell$ rational-linear and rational-valued, the kernel in $\mathbb Z^r$ is saturated of rank at least $r-1$. An integral basis of that kernel reduces to independent rows modulo $p$ (extend it to a unimodular basis). On each row the product of the corresponding outputs gives an exact log equation. Thus $p^{r-1}$ divides the ramification index whenever the embedded algebraic inputs have independent residues in an unramified subfield. Rank $r$ here is arbitrary. A hypothetical complex violation stays a violation when enlarged by any finite list of algebraic inputs, as each independent input costs at most one new exponential transcendence degree. For example, choose an integral basis of a cyclic number field of degree $r$ and use an odd unramified inert prime. Such fields and primes exist in prime cyclotomic fields: take a prime $q=1\bmod r$, the cyclic degree-$r$ subfield of $\mathbb Q(\mu_q)$, and primes with residue class a primitive root modulo $q$; Dirichlet's theorem supplies both choices. This bound is a demand on the proposed local comparison, not an archimedean contradiction.

### The comparison even after removing periods

Fix an embedding $\jmath:\overline{\mathbb Q}\hookrightarrow\overline{\mathbb Q}_p$. For rationally independent algebraic inputs $\alpha_i$, the existence of an embedding of $\overline{\mathbb Q}(e^{\alpha_i}:i\le r)$ extending $\jmath$ and sending the indicated values to $b_i$ with $\log_p b_i=\jmath(\alpha_i)$ is equivalent to algebraic independence of the numbers
$$
 u_i=\exp_p(m\,\jmath(\alpha_i)),\qquad m=p^h
$$
over $\mathbb Q$, where $h$ is any sufficiently large integer for convergence and inversion. To see this, $b_i^m/u_i$ has zero normalized logarithm, hence is a root of unity times a rational power of $p$, algebraic over $\mathbb Q$. This follows by the valuation normalization and the unit-kernel argument above. Thus $b_i$ and $u_i$ generate the same algebraic closure over the algebraic numbers. Conversely choose any $m$th roots of the $u_i$, giving the required logarithms. The complex exponentials of the $\alpha_i$ are algebraically independent by Lindemann–Weierstrass. Sending them to the chosen $b_i$ therefore defines the desired field embedding precisely when the latter values are algebraically independent. The assertion for every algebraic tuple at a fixed prime is the full $p$-adic Lindemann–Weierstrass conjecture. Working in arbitrarily ramified finite extensions only addresses existence of solutions of the local log equations. The field embedding additionally needs these independence statements. A proof at one specified prime for all algebraic tuples is a stronger hypothesis than allowing the prime to depend on the tuple.

References for scope and tools: https://www.proofatlas.ai/collaboration/schanuels-conjecture/ ; John Jones on the normalized local logarithm, https://www.lmfdb.org/knowledge/show/lf.log ; Romyar Sharifi, Kummer duality, Theorem 2.5.13, https://www.math.ucla.edu/~sharifi/notes/groupcoh-ch02.html ; Yuri Nesterenko, *Mahler and Transcendence*, §2.4, https://ems.press/content/book-chapter-files/27396?nt=1 . The full complex conjecture remains unresolved here.

### Constant directions in the tangent calculation

There is an intrinsic interpretation of the constant vectors $c$ perpendicular to the moving normal $\lambda$ of a rank-minimal violation. Use the notation $B,C,k,V,z,y$ of the first structural calculation, with $V$ the irreducible arithmetic locus over $k$. Then
$$
 \{c\in k^n:\lambda\cdot c=0\}
   =\{c\in k^n:(z,y)\mapsto (z+tc,y)
      \text{ preserves }V\text{ for every }t\in k\}.
$$
Indeed, above $C$ the generic input vector $z$ is a generic point of the affine space cut out by $\lambda\cdot z=u$ and by the $s$ further rows $(\partial_j\lambda)\cdot z=v_j\in C$. See the proof of pure transcendence in the first structural calculation. If $c\in k^n$ satisfies the first homogeneous row, differentiating gives all the other homogeneous rows. Translation by $tc$ is an automorphism of this affine space and of its function field over $C$. It fixes every $y_i\in C$ and sends $z$ to $z+tc$. Thus it preserves the ideal of $V$ over $k$. Conversely an additive translation direction gives a derivation on the generic point with $Dz_i=c_i$ and $Dy_i=0$. Evaluating the defining relation among $dz_i-dy_i/y_i$ gives $\lambda\cdot c=0$. In particular this space contains no nonzero rational vector by the independence of the $\lambda_i$ over $\mathbb Q$. If the geometric locus itself descends to $\mathbb Q$, then its space of translation directions descends too, so it is zero. Zero translation stabilizer is compatible with a moving normal and gives no contradiction.

For example the ordinary algebraic curve $z=(t,t^2),y=(1+t,2+t)$ has transcendence degree one, and each nonzero rational input projection $m_1t+m_2t^2$ has transcendence degree one. Its two defect forms have coefficients $t/(1+t)$ and $2t-1/(2+t)$ relative to $dt$. Their ratio is nonconstant, so their moving relation has no nonzero constant vector perpendicular to it. For real $t>0$ the first graph equation fails because $e^t>1+t$. This tests the proposed inference from dimensions and the absence of additive stabilizers alone.

## Integral jets and simultaneous reductions on Roy's grid

Let the bidegree be at most $(A,B)$, and let $J$ be the number of consecutive tested derivatives, starting with order zero. At the node $(0,1)$ the jets of an admissible integer polynomial vanish exactly since their absolute values are strictly less than one. Here are arithmetic constraints propagated from those exact equalities to the full grid. Their derivation uses no assumption on transcendence degree.

For every prime $p$ put $a=\min(A+1,p), b=\min(B+1,p)$. The matrix of the first $J$ origin jets on the whole coefficient space has rank exactly $\min(J,ab)$ over $\mathbb F_p$. Indeed the columns for $X^iY^j$ are the functionals of ordinary differentiation of order $i$ at $j$ on the row polynomials $1,T,\ldots,T^{J-1}$: the entry for order $k$ is $(T^k)^{(i)}(j)$. For $i\ge p$ the column vanishes, and the remaining columns depend on $j$ only modulo $p$. For the $b$ distinct residues the conditions for a row polynomial to give zero are divisibility by $\prod_{j=0}^{b-1}(T-j)^a$, since all factorials through $(a-1)!$ are units. Counting the multiples in degrees less than $J$ proves the formula. Gaussian elimination also verified it at the square threshold for 16 small choices of prime and bidegrees.

In particular, when $J\ge ab$ the reductions of all integer auxiliary polynomials lie in $(X^p,Y^p-1)$ modulo $p$. This is the exact kernel of the reduced jet test in that bidegree: reduction modulo the displayed ideal deletes columns with $i\ge p$ and sums coefficients over equal residues of $j$, and those surviving columns are independent. This does not assert that every element of the reduced kernel lifts through the integer test. Every $D^h P$ belongs to the same ideal modulo $p$ for all $h$, because both ideal generators have zero derivative under $D=\partial_X+Y\partial_Y$. If $B<p$ this says that each $D^hP$ is divisible by $X^p$ after reduction. If $B\ge p$ it still gives a simultaneous condition linking grid indices. Write $X_m=\sum m_j z_j, Y_m=\prod y_j^{m_j}$ formally. In the integral coordinate ring modulo $p$,
$$
 (D^hP)(X_{pm},Y_{pm})\ \in\ ((Y_m-1)^{p^2})
$$
for every nonnegative index vector $m$, since $X_{pm}=0$ modulo $p$ and $Y_{pm}=Y_m^p$. For $B<p$ the left side is zero modulo $p$. This also holds after specialization in any integral model where the coordinates are defined. No reduction of arbitrary complex numbers modulo a prime is presumed.

The corresponding characteristic-zero phenomenon differs. If $A,B\ge1$ and $1\le J\le A(B+1)$, the rational vector space of all polynomials with those exact origin jets has only $(0,1)$ as a common complex zero. At a common zero $(x,y)$ its evaluation functional must be a complex linear combination of the jet rows. Equivalently there is a polynomial $Q$ of degree less than $J$ satisfying $Q^{(i)}(j)=x^i y^j$ for $0\le i\le A, 0\le j\le B$. Thus $Q'-xQ$ is divisible by $\prod_{j=0}^B(T-j)^A$ and has degree less than that product, hence is zero. As $Q(0)=1$, polynomial degree forces $x=0$, then $Q=1$ gives $y=1$. The rational and complex kernels agree after scalar extension. This concerns the full jet kernel without height restrictions.

There is also a characteristic-zero integrality gain at *every* node. Put $S(T)=\prod_{j=0}^B(T-j)$. For any nonnegative $h,r$, $D^r S(D)^h P/h!$ has integer coefficients and additive degree at most $A-h$ (it is zero if $h>A$). On the $Y^j$ column the operator $S(D)$ becomes $S(\partial_X+j)$, divisible by $\partial_X$ over the integers. Apply the integral divided derivative $\partial_X^h/h!$ to obtain the assertion. For orders $h(B+1)+r<J$ these evaluations use only actual tested jets; expansion gives an absolute-value bound of $((B+1)!)^h e^{-N^u}/h!$ at every tested node, since the coefficient norm of $S$ is at most $(B+1)!$. In particular the change from ordinary origin jets to $D^r S(D)^h$ with $0\le r\le B$ is unit triangular in order and forces divisibility of each such changed coordinate by $h!$.

The bottleneck in converting this to a fixed-center lower bound can be located explicitly. With Roy's parameters one has $s_0<t_0+t_1$ and $s_0<1+t_1$: the first follows from $t_0+t_1>1$ and the upper bound for $u$; the second follows by substituting $t_0<s_0$ into $2s_0<1+t_0+t_1$. Thus the guaranteed additive degree decrease $\lfloor(J-1)/(B+1)\rfloor$ at the nominal bounds is of smaller order than both $A$ and $N$. For the zero congruences at $p>B$ supplied specifically by $m\mapsto pm$, all usable primes for one nonzero node divide every nonzero index coordinate, so their product is at most $N^{s_1}$. This squarefree congruence gain alone has logarithm only $O(\log N)$ there. The characteristic-zero common-zero statement supplies no low-height integer combination detecting the fixed transcendental graph point. Additional cancellation or valuation information specific to the arithmetic locus would be required. No complete candidate resulted.

Primary comparison: D. Roy, *An arithmetic criterion for the values of the exponential function*, https://www.impan.pl/shop/en/publication/transaction/download/product/82416 , especially Conjecture 2 and section 5. The rank-26 entry, OpenAI release overview and change history, and revised-manuscript index were rechecked. No direct claim for the target was located.

