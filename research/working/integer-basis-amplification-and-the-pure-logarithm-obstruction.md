# Can a change of integer basis amplify a counterexample?

The input lattice can be moved without changing its graph field. This tests whether a hypothetical failure of the unrestricted conjecture would force a contradiction after many changes of basis. The calculation below isolates what the method would still have to prove when the exponential outputs are rational primes.

## The exact field and its orbit

Write $g(t)=(t,e^t)$ as a point of $G=\mathbb G_a\times\mathbb G_m$, with group operation $(a,b)+(c,d)=(a+c,bd)$. For $n\ge2$ and rationally independent $z_1,\ldots,z_n$, the set of graph tuples $g(Mz)$ for $M\in\mathrm{SL}_n(\mathbb Z)$ is Zariski dense in $G^n$ over $\mathbb C$. Every one of those tuples generates exactly the same field over $\mathbb Q$. Indeed $M$ and its inverse have integer entries, so the new additive coordinates are integer sums, and the new nonzero outputs are integer monomials, in both directions.

At least one $z_j$ is nonzero with $e^{z_j}$ of infinite multiplicative order, since logarithms of roots of unity belong to the one-dimensional space $2\pi i\mathbb Q$. For $c\ne0$ and $u$ of infinite order the sequence $(mc,u^m)$ is Zariski dense in $G$. A polynomial vanishing there would give an identity $\sum_j P_j(m)(u^j)^m=0$ for integers $m\ge0$ with distinct bases $u^j$. To isolate one term, apply, for each other base $b$, the shift operator $S-b$ more times than the degree of its polynomial. This annihilates that term and acts invertibly on the polynomial space attached to any different base. Laurent polynomials reduce to this case by multiplying by a power of the invertible coordinate.

Fix row $j$ as anchor and add arbitrary independent integer multiples of it to each other row. The closure contains the whole product of the other $n-1$ factors with row $j$ fixed, by density in each factor. This closure is invariant under all elementary integer shears. Choose another row with nonzero additive and nontorsion multiplicative coordinate in this product, and vary row $j$ by adding its multiples. This fills the last factor in the closure. Such choices of the other row are Zariski dense, proving the assertion. Thus an entire dense orbit of hypothetical counterexamples can represent just **one** lattice and **one** finitely generated field. No lower bound on that field's transcendence degree follows just from the orbit's dimension.

## An exact height test for logarithms of primes, in every rank

Let $p_1,\dots,p_n$ be distinct rational primes, $n\ge2$, and $x=(\log p_j)_j$ with real logarithms. Unique factorization gives rational linear independence. Schanuel here asks for algebraic independence of the entries of $x$. Fix $D\ge1$. The height of an integer polynomial is the maximum absolute coefficient, and degree below means total degree.

For an integer $q>2D+2$, set
$$
 v=(1,q,\ldots,q^{n-1})^t,\quad w=(q,-1,0,\ldots,0)^t,\quad M_q=I+qvw^t .
$$
Since $w^t v=0$, this is unimodular, with inverse $I-qvw^t$. Write $X=M_qx$, $Y_j=e^{X_j}\in\mathbb Q^\times$, and let $h_D(q)$ be the smallest height of a nonzero integer polynomial of degree at most $D$ vanishing at $(X,Y)$. Such a relation always exists since $Y_1=p_1^{1+q^2}/p_2^q$.

**Dichotomy.** If no nonzero rational polynomial of degree at most $D$ vanishes at $x$, then for every $q>2D+2$,
$$
 h_D(q)=\max\{p_1^{1+q^2},p_2^q\}.
$$
If such a polynomial $R$ does vanish at $x$, then
$$
 h_D(q)\le C_{R,n}\,q^{(n+1)D}.
$$
Thus for each fixed $D$, attaining the displayed exponential height for arbitrarily large $q$ is equivalent to independence through degree $D$. No effective bound on the height of a hypothetical $R$ is assumed.

**Proof.** The exponents of the primes in $Y^\nu$ are given by the row $\nu^tM_q$. Consider a difference $\delta$ between two distinct degree-at-most-$D$ monomials in $Y$. Every $|\delta_j|\le D$. Signed base-$q$ digits show $s=\delta^t v\ne0$: reduction modulo $q$ and successive division prove the claim. If $s=\pm1$, the same argument applied to $\delta\mp e_1$ gives $\delta=\pm e_1$. The two valuation differences at the primes $p_1,p_2$ are
$$
 \delta_1+q^2s,\qquad \delta_2-qs .
$$
Their absolute values are at least $q^2+1$ and $q$, respectively. The case $|s|=1$ gives equality, and for $|s|\ge2$ the bounds follow from $|\delta_j|\le D$.

Take a nonzero integer polynomial $S$ in the output variables of degree at most $D$. If its height is less than $p_1^{1+q^2}$, the $p_1$-valuations of its nonzero integer coefficients run from zero or higher to strictly less than $1+q^2$. Consequently all terms in $S(Y)$ have distinct valuations, and the unique term of least valuation prevents cancellation. The same argument works at $p_2$ for height less than $p_2^q$. Either test suffices, so the maximum is a lower bound on the height of any output-only relation. The linear equation $p_2^qY_1-p_1^{1+q^2}=0$ attains it.

Now write a proposed graph relation as $\sum_\alpha X^\alpha S_\alpha(Y)=0$. All the coefficients after evaluating $Y$ are rational. Since $M_q$ and its inverse are linear over $\mathbb Q$, degree-$D$ independence of $x$ implies degree-$D$ independence of $X$. It would force each $S_\alpha(Y)=0$, which is impossible below the stated height for any nonzero coefficient polynomial. Conversely, a nonzero relation $R(x)=0$ gives $R(M_q^{-1}X)=0$, an integer polynomial after a fixed denominator clearing. The inverse matrix entries are $O(q^{n+1})$ and the coefficient estimate follows by expansion. This proves both assertions.

## Relations of increasing degree for arbitrary graph tuples

Let $n\ge2$, let $z_1,\ldots,z_n$ be rationally independent, and put $y_j=e^{z_j}$. Use the same matrices $M_q$ as above with integer $q\to\infty$, writing $X=M_qz$ and $Y_i=\prod_j y_j^{(M_q)_{ij}}$. Reorder the inputs so that $y_1$ is transcendental if possible. Otherwise choose $y_1$ of infinite order, which exists by rational independence. In a graph equation
$
 P(X,Y)=\sum_\nu A_\nu(X)Y^\nu=0
$
we can ask whether any individual $A_\nu(X)$ is nonzero. This distinguishes cancellation between distinct output monomials from equations already implied by the additive coordinates.

**Proposition.** For all sufficiently large $q$, every such equation of total degree at most $q-1$ has $A_\nu(X)=0$ for every $\nu$ under either of the following hypotheses.

1. Some $y_j$ is transcendental and the coefficients of $P$ are arbitrary algebraic numbers.
2. All $y_j$ are algebraic, $P$ has integer coefficients, and $\log H(P)\le\epsilon q^2$, for some fixed $\epsilon>0$ depending only on the original tuple.

In the second case there is also an output-only equation of degree at most $[K:\mathbb Q]q$ and log height $O(q)$, where $K=\mathbb Q(y_1,\ldots,y_n)$. Thus the least degree at which cancellation between different output monomials occurs under the indicated height budget has order $q$.

**Separation of the output monomials.** For distinct $\nu,\mu$ let $\delta=\nu-\mu$. All $|\delta_j|\le q-1$, so successive reduction modulo $q$ gives $s=\delta^tv\ne0$. At any fixed place where the output weights are $\lambda_j$ and $\lambda_1\ne0$, the difference of their weights is
$
 \delta^t M_q\lambda=\delta^t\lambda+qs(q\lambda_1-\lambda_2).
$
Its absolute value is at least $q|q\lambda_1-\lambda_2|-(q-1)\sum_j|\lambda_j|\ge c q^2$ for a fixed $c>0$ and all large $q$.

**A transcendental output.** Put $k=\overline{\mathbb Q}$ and $E=k(z,y)$. Complete $y_1$ to a transcendence basis and let $L$ be generated over $k$ by the remaining basis elements. Take the normal projective curve over $L$ with function field $E$, a finite extension of $L(y_1)$. Fix a place $p$ over $y_1=0$, and use $\lambda_j=\operatorname{ord}_p(y_j)$. Let $B$ be the sum of the pole divisors of the $z_j$. Each nonzero $A_\nu(X)$ has pole divisor bounded by $(q-1)B$, because each $X_i$ is a linear combination of the $z_j$ over constants. Its zero divisor has the same degree as its pole divisor. Hence $|\operatorname{ord}_p A_\nu(X)|\le (q-1)\deg B$, uniformly over every choice of algebraic coefficients. This linear bound preserves the strict ordering given by the quadratic gaps. If any term is nonzero, the term of least valuation is unique, contradicting the equation. The divisor identity used here is [Stacks Project, Lemma 42.18.3](https://stacks.math.columbia.edu/tag/02RS).

**Algebraic outputs.** Choose a place $p$ of $K$ with $\lambda_1=\log|y_1|_p\ne0$, and put $\lambda_j=\log|y_j|_p$. Such a place exists since an algebraic number of absolute value one at every place is a root of unity. Indeed all its powers are algebraic integers with uniformly bounded conjugates and bounded degree, so two powers coincide.

Here the additive inputs themselves can be transcendental. Choose a transcendence basis $t$ of $K(z)/K$, and fix a vector-space basis of $K(z)$ over $K(t)$ containing $1$. Multiplication by each $z_j$ has a fixed matrix. Multiplying all these matrices by a single nonzero $g(t)\in\mathcal O_K[t]$ gives matrices over $\mathcal O_K[t]$, after absorbing fixed integer denominators into $g$. For $D=q-1$, express $g^D A_\nu(X)$ in that basis. All coordinates are polynomials in $t$ over $\mathcal O_K$. At every complex embedding of $K$, every coefficient in these polynomials has absolute value at most
$
 H(P)(D+1)^n (C q^{n+1})^D
$
for a fixed $C\ge1$. To see this, bound each fixed polynomial matrix by a submultiplicative matrix norm using sums of absolute coefficients. Each multiplication by $gX_i$ costs at most $Cq^{n+1}$, as does multiplication by $g$ for the unused degree. The factor $(D+1)^n$ bounds the number of input monomials in $A_\nu$.

If any $A_\nu(X)$ is nonzero, choose one basis coordinate and one monomial of $t$ with nonzero coefficient for that $\nu$. Taking this same coefficient across all $\nu$ gives an equation $\sum_\nu b_\nu Y^\nu=0$ in $K$, with some $b_\nu\ne0$. The extraction is valid since the $Y_i$ lie in $K$ and $t$ is algebraically independent over $K$. The nonzero $b_\nu$ are algebraic integers. The product formula and the bound at all embeddings give
$
 \big|\log |b_\nu|_p\big|\le C_1\big(\log H(P)+D\log q+\log(D+1)+1\big)
$
for a fixed $C_1$. Choose $\epsilon$ so small that $2C_1\epsilon<c/2$. The gap between any two resulting term log-moduli is then at least $cq^2/3$ for all sufficiently large $q$. At a finite place the unique largest term prevents cancellation. At an infinite place this term exceeds the sum of all others, since there are at most $(D+1)^n$ terms. This proves the second assertion.

For the upper bound, row two minus $q$ times row one in $M_q$ equals $e_2^t-q e_1^t$. Thus $y_1^qY_2=y_2Y_1^q$. Choose a positive integer $a$ with $a y_1,a y_2\in\mathcal O_K$. The product over all embeddings of $K$ of the polynomial
$
 (a y_1)^q U_2-a^{q-1}(a y_2)U_1^q
$
(with each embedding acting on its coefficients) is a nonzero integer polynomial vanishing at $U=Y$. Its degree is at most $[K:\mathbb Q]q$ and its coefficients are bounded by $\exp(O(q))$, by expansion of the fixed number of factors.

**The degree cutoff is exact in general.** For the transcendental-output case, take $z_1=\log(2\pi)+i\pi/2$, $z_2=z_1+2\pi i$. Their real parts agree and are nonzero, and their difference is nonzero, giving rational linear independence. Here $y_1=y_2=u=2\pi i=z_2-z_1$. Put $L(X)=(M_q^{-1}X)_2-(M_q^{-1}X)_1$. Then
$
 L(X)^{q-1}Y_2-Y_1^q=0.
$
This has total degree $q$ and both its output coefficients are nonzero at $X$. For the algebraic-output case take $z_1=\log 2$, $z_2=z_1+2\pi i$. These inputs are rationally independent by the same argument, and $2^{q-1}Y_2-Y_1^q=0$ has degree $q$ and log height $O(q)$. Both examples use the ordinary complex exponential.

**Consequence for the proof attempt.** The fields of all these graphs coincide exactly. A polynomial identity in the original inputs, if one exists, moves to $R(M_q^{-1}X)=0$ and survives every separation estimate. The separation theorem therefore applies whether the inputs satisfy a polynomial relation or are algebraically independent. To deduce even the prescribed pair case for the real logarithms of 2 and 3, one still needs an arithmetic argument ruling out cancellation among input monomials.

## The inference that still fails

The valuation estimate for the rational outputs is unconditional. Applying it separately to the coefficients $S_\alpha(Y)$ would require knowing that the additive monomials $X^\alpha$ are independent. A lone additive relation bypasses every output valuation. The polynomial branch of the dichotomy demonstrates exactly how its coefficients survive the amplification. In particular the exact output bound alone cannot establish even $\operatorname{trdeg}\mathbb Q(\log2,\log3)=2$.

I also tested whether a second absolute value can eliminate this last additive relation directly. Write $\ell_2$ for the $2$-adic logarithm with $\ell_2(2)=0$. The number $\ell_2(3)=\tfrac12\ell_2(9)$ is transcendental over $\mathbb Q$ by Mahler's $p$-adic Hermite–Lindemann theorem, applied to $9=1+8$. Suppose the real $\log2,\log3$ were dependent. Their relation ideal over $\mathbb Q$ would be a height-one prime $(P)$, since the individual logarithms are transcendental. Its irreducible generator has $P(0,T)\ne0$: otherwise $X$ divides $P(X,T)$, impossible because $\log2\ne0$. Hence $P(0,\ell_2(3))\ne0$. A way of transporting **every real polynomial zero** of these two numbers to their $2$-adic logarithms would settle the pair. Conversely, if the real logarithms are independent the zero-transfer implication holds vacuously. It is therefore an equivalent condition on this pair, not an established comparison theorem. Even the power series for $\log(1+t)$ at the real algebraic radicals $1+t=2^{1/m}$ cannot justify that transfer: at every place above 2, $|2^{1/m}-1|_2=1$, so its terms do not tend to zero.

For context on the open logarithm problem, see [Waldschmidt's formulation](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/UnityMathTranscendentalNumbers). For the local statements see [the choice of logarithm branch, §3.3](https://people.maths.ox.ac.uk/horawa/math_678.pdf) and [Mahler's theorem as recalled in §2.7](https://math.uchicago.edu/~fcale/papers/L2chi.pdf). These tests leave the unrestricted conjecture and the independent-logarithms problem open.
