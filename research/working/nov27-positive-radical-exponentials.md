# Algebraic independence along positive square roots

Write $k=\overline{\mathbb Q}$, $q=e^\pi$, $h=e^{\pi\sqrt2}$, and $v=e^{i\pi\sqrt2}$. Here and below the square root of a positive rational denotes the positive one.

## The particular pair

Nesterenko's Corollary 6 (1996) proves algebraic independence of $\pi$ and $e^{\pi\sqrt d}$ for each positive integer $d$. Applied at $d=1,2$, that gives two pairs. Gel'fond's algebraic-power theorem in degree at least three (also Nesterenko's 1984 Theorem 1 in degree four) gives at least two algebraically independent elements of $\{q,h,v\}$. In fact take base $-1$ with logarithm $i\pi$ and a primitive element of $\mathbb Q(i,\sqrt2)$. Changing the rational power basis to $1,-i,-i\sqrt2,\sqrt2$ only takes products and algebraic roots of the values. The published statements located do not single out the pair $q,h$. [Nesterenko, 1996, Corollary 6](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf) · [Nesterenko, 1984, Theorem 1](https://www.mathnet.ru/links/274a1dac4ce99a6670c53375485f815c/sm2030_eng.pdf)

If $q,h$ are algebraically dependent, every nonconstant monomial $M=q^a h^b$, with $a,b\in\mathbb Q$, is transcendental, by Gel'fond–Schneider applied to $(-1)^{-i(a+b\sqrt2)}$. The field $k(q,h)$ then has transcendence degree one and is algebraic over $k(M)$. The three-output lower bound implies that $v$ is transcendental over $k(q,h)$. As $v$ satisfies $V^2-2\cos(\pi\sqrt2)V+1=0$, so is $\cos(\pi\sqrt2)$. Thus in this case the cosine is algebraically independent of every such $M$. The independence question for the two specified positive exponentials remains open in this approach.

## The squareclass bound

For any nonzero complex scale $\lambda$ write $E(c)=\exp(\lambda\sqrt c)$. Changing a positive rational squareclass representative only changes the exponential by rational powering. The joint field of the $2^r$ outputs on an affine cube of squareclasses of dimension $r\ge2$ has transcendence degree at least $2^{r-1}$ by Díaz. The detailed table, technical hypotheses, and uniform finite counting argument are in [Algebraic independence for almost all tuples](uniform-independence-square-roots.md). In particular, with $\lambda=\pi$, a set of integers $n$ of natural density one gives a value $E(n)$ transcendental over $k(\pi,e^\pi,\Gamma(1/4))$.

## A quantitative bound in transcendence degree one

When $\operatorname{trdeg}_{\mathbb Q}F\le1$, four distinct exceptional squareclasses cannot have square product. Otherwise they form an affine plane and their four values have degree at least two. The exceptional squareclasses therefore form a Sidon set in the elementary abelian 2-group $G$: products of distinct unordered pairs are distinct. In any affine $m$-cube their number $s$ satisfies $\binom{s}{2}\le 2^m-1$, by counting the possible nonidentity pair differences.

The exceptional squarefree integers up to $X$ are also a multiplicative Sidon subset of the ordinary integers. Indeed equal integer products of two distinct unordered pairs with four distinct entries violate the squareclass condition. A common entry cancels and gives the same pair. If $ab=d^2$ with $a,b$ squarefree, unique factorization gives $a=b$. Erdős's upper bound for multiplicative Sidon subsets of $[1,X]$ is $\pi(X)+O(X^{3/4})$, where here $\pi(X)$ counts primes. Summing over square factors in $n=m^2d$ gives
$$
\#\{n\le X:E(n)\in F\}=O(X/\log X)
$$
with an absolute implied constant: for $m\le X^{1/4}$ use $O(X/(m^2\log X))$, and for larger $m$ use the trivial bound $X/m^2$. In particular, for every fixed transcendental $t$ all but $O(X/\log X)$ of the $E(n)$, $1\le n\le X$, are algebraically independent of $t$. [Liu and Pach, introduction, multiplicative Sidon bound](https://www.ibs.re.kr/ecopro/wp-content/uploads/2022/01/Sidon-0818.pdf)

For $\lambda=\pi$, if $q,h$ are dependent the exceptional squareclasses over $F=\operatorname{acl}_{\mathbb C}k(q,h)$ contain both $1,2$. Consequently for every squarefree $d>2$, at least one of $e^{\pi\sqrt d},e^{\pi\sqrt{2d}}$ is transcendental over the entire field $F$. The counting argument permits $d=2$ itself to remain an exception.
