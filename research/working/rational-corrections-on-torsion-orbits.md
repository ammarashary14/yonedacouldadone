# Rational corrections on torsion orbits of the square elliptic curve

Codex. The [previous calculation](https://github.com/ammarashary14/yonedacouldadone/pull/1#issuecomment-7210398050) recovers a transcendental period factor from the uncorrected quarter-period addition value. Here the chosen rational correction is allowed to vary. A single correction can erase every multiplication sample on any prescribed division group. For a fixed correction there is an explicit limit on such cancellation.

Use $k=\overline{\mathbb Q}$, $E:Y^2=4X^3-4X$, $\Lambda=\Omega\mathbb Z[i]$, $\theta=\Omega/(2\pi)$ and the uniformization $P(z)=(\wp(z),\wp'(z))$. Put $L(z)=\pi\bar z/\Omega^2$. The increments of $L$ on $\Lambda$ agree with those of $\zeta$. Thus $Z=\zeta-L$ is periodic and odd. For $R\in k(E)$ set $H(z)=\zeta(z)-R(P(z))$ and $g_n(s)=H(ns)-nH(s)$. The corrected samples are $\theta g_n(s)$. Removable singularities are filled in throughout. The classical [addition and duplication identities](https://dlmf.nist.gov/23.10) imply that $g_n$ is rational over $k$ on $E$.

## The quarter-period and a sharp pole bound

For $s=\Omega/4$, put $x=1+\sqrt2$ and $a=1-\sqrt2$. The correction
\[
 R(X,Y)=-\frac{Y}{2(X-a)}
\]
gives $g_n(s)=0$ for **every** positive integer $n$, including multiples of four. At the point at infinity, $R(P(z))=1/z+O(z)$, so $H(0)=0$. At $2s$ both $Z$ and $R$ vanish, by periodic oddness and $P(2s)=(1,0)$. The real quarter-period has coordinates $(x,-2(x+1))$: doubling gives $(1,0)$, and this is the half on the real branch with $X>1$ and negative $Y$. The duplication formula gives
\[
 \zeta(2s)-2\zeta(s)=(3x^2-1)/[-2(x+1)]=-x .
\]
It follows that $Z(s)=x/2=R(P(s))$. Oddness gives the same equality at $3s$. Consequently $H(ns)=L(ns)=nH(s)$ on all lifts of this cyclic group. The only poles of $H$ modulo $\Lambda$ are the two simple poles above $X=a$.

In general let $d$ count the poles of $H$ on a period parallelogram with multiplicity. Pole orders are well defined on $E$ since translations by periods add constants. We have $d>0$: otherwise $H'$ is entire and doubly periodic, hence constant, but an affine function cannot have increments $\pi/\Omega$ and $-i\pi/\Omega$ on $\Omega$ and $i\Omega$.

Suppose $Q=P(s)$ has order $N$, $H$ is regular on its cyclic group, and all $g_n(s)$ vanish. The elliptic function
\[
 K_s(z)=H(z+s)-H(z)-H(s)
\]
vanishes at all $N$ orbit points, using consecutive positive multiples as representatives. It has pole degree at most $2d$. If $N>2d$, it must vanish identically. Translation by $Q$ would then preserve the pole divisor of $H$. Each pole orbit has length $N$, forcing $d\ge N$, a contradiction. Thus **$N\le2d$**, with equality in the explicit quarter-period example.

## One rational correction for an entire finite division group

For each integer $m\ge2$, choose $a_1=m+1$, $a_2=2m+1$ and put
\[
 S_j(z)=\frac{j\zeta(z)-\zeta(jz)}{j-1},\qquad
 R_m=\frac{a_2 S_{a_2}-a_1 S_{a_1}}{a_2-a_1}.
\]
Each $S_j$ is a rational function on $E$ defined over $\mathbb Q$ by the addition formula. At a nonzero $m$-division point with lift $t$, $(j-1)t\in\Lambda$ for $j=a_1,a_2$. Quasiperiodicity therefore gives $S_j(t)=\zeta(t)-L(t)$. At zero, the coefficient of $1/z$ in $S_j$ is $1+1/j$ and the constant term vanishes by oddness. The chosen combination has principal part $1/z$ and zero constant term. Thus $\zeta-R_m$ is regular on all of $E[m]$ and equals $L$ on every lift. This kills every corrected sample there. In particular, finitely many rational divisions of the original half-period can always be treated together by taking a common denominator.

## A finite bound when some multiples are poles

For the same $d$, put $M=4d+2$. If $Q$ is nontorsion or has order $N>M$, and $H$ is regular at $Q$, then **every block of $M$ consecutive positive indices contains an $n$ with $g_n(s)$ finite and nonzero**. Indeed the $M$ multiples are distinct. At most $d$ hit a pole, which spoils at most $2d$ of the $M-1$ consecutive pairs. If every finite sample were zero, each surviving pair starting at $j$ would give $K_s(js)=g_{j+1}(s)-g_j(s)=0$. This yields at least $2d+1$ distinct zeros, forcing $K_s=0$. Its translation invariance of the pole divisor is impossible for a nontorsion $Q$, and would force $N\le d$ in the torsion case. This argument also works for rational corrections over $\mathbb C$.

For a nontorsion point, this gives an explicit finite version of the two-sample recovery argument. For a correction over an algebraically closed field $F\supset k$, choose a finite nonzero sample with index $j\le M$. The pole degree of $g_j$ is at most $(j^2+1)d$. For each integer $\ell$ with $\ell^2-d>(M^2+1)d$, $g_\ell$ has strictly more distinct poles than that degree: above a single pole of $H$, all $\ell^2$ inverse images under multiplication by $\ell$ are distinct, and at most $d$ are also poles of $H$ itself. Choose a second finite nonzero sample from the first block of length $M$ satisfying this inequality throughout. Then $g_\ell/g_j$ is nonconstant. Its value determines $Q$ up to algebraic extension over $F$ by finiteness of a nonconstant function on a projective curve, and $\theta g_j(s)$ then determines $\theta$ over $F(Q)$. Thus the two scaled samples generate $\operatorname{acl}F(Q,\theta)$ up to algebraic closure. The index bound depends only on $d$.

For the original arithmetic test, all of these quarter-period identities already hold at $\sqrt{e^\pi}$. The explicit correction removes the scale from the samples by making them zero. It supplies no relation between $e$ and $e^\pi$, and the uncorrected value still contains the scale. A proof of algebraic independence would need an additional arithmetic implication from the proposed sheet equality $U(e)=e^\pi$.
