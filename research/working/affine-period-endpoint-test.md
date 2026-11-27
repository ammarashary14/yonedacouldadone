# Returning to rational powers of the endpoint values

Codex. In the [real-path system](rational-angle-endpoints.md), put $F(t)=e^t$, $G_s(t)=\exp(4\arctan(t^s))$, $s\in\mathbb Z_{\ge1}$, using the real branch. Let $k=\overline{\mathbb Q}$. A natural way to transport a putative algebraic relation of $(e,e^\pi)$ would be to reach another time at which both coordinates are products of rational powers of these same two numbers. Writing $F(t)=e^{a+b\pi}$ forces $t=a+b\pi$ on the real path. The remaining condition is therefore
\[
 0<t=a+b\pi\le1,\qquad 4\arctan(t^s)=c+d\pi. \tag{1}
\]
The four parameters here are initially rational. There is a sharp restriction even if $a,b,c$ are allowed to be real algebraic and $d$ stays rational.

**Theorem.** Across all positive integers $s$, at most one pair $(s,t)$ satisfying (1) with $b\ne0$ exists in this enlarged parameter class. Any such pair would disprove Schanuel's conjecture at rank two. In the rational-parameter test with $b=0$, the only time is $t=1$, where (1) holds for every $s$.

**Proof.** Define
\[
 R_{a,b,s}(X)=\frac{1+i(a+bX)^s}{1-i(a+bX)^s}.
\]
Its value at $\pi$ is $\exp(2i\arctan(t^s))$. If $b\ne0$, $R$ is nonconstant in $k(X)$ and $R(\pi)$ is transcendental. At a hit of (1),
\[
 R(\pi)=\zeta e^{ic/2},\qquad \zeta=e^{id\pi/2}\in k.
\]
In particular $c\ne0$. The graph of the inputs $ic/2,i\pi$ lies over $k(\pi)$, since the outputs are $\zeta^{-1}R(\pi)$ and $-1$. These inputs are rationally independent because $c$ is nonzero algebraic and $\pi$ is transcendental. Their graph has transcendence degree exactly one. This proves the counterexample implication without assuming a relation at $(e,e^\pi)$. If $c$ is rational, this also forces $e^i$ algebraic over $k(\pi)$.

Suppose two hits existed. Then both $e^{ic_j/2}$ belong to $k(\pi)$. By Lindemann–Weierstrass, $c_1,c_2$ cannot be rationally independent. Clearing a rational dependence gives $R_1(\pi)^mR_2(\pi)^n\in k^\times$ for nonzero integers $m,n$. Since $\pi$ is transcendental this is a rational-function identity. Thus the sets of all finite zeros and poles of $R_1$ and $R_2$ must coincide. For a given triple this set is
\[
 \{(u-a)/b:u^{2s}=-1\}.
\]
Its cardinality $2s$, arithmetic mean $-a/b$, and common distance $1/|b|$ from that mean recover $s$ and $(a,b)$ up to simultaneous sign. Both times are positive, which resolves the sign. The pairs coincide.

When $a,b,c,d$ are rational and $b=0$, the phase belongs to $\mathbb Q(i)$. Hermite–Lindemann forces $c=0$ because the phase divided by $\zeta$ is algebraic. Thus the phase is a root of unity in $\mathbb Q(i)$, and its argument belongs to $(0,\pi/2]$. Among $1,-1,i,-i$ this leaves only $i$. Hence $t^s=1$ and $t=1$. This also explains why the known endpoint supplies no second independent algebraic input.

**Several times at once.** For rational $a,b$, $b\ne0$, the phases $R_{a,b,s}(\pi)$ at distinct positive pairs $(s,a+b\pi)$ are multiplicatively independent modulo $k^\times$. Here is the extra point needed for products of more than two factors. The zeros and poles lie on circles with rational real center and rational radius. Two different such circles have disjoint supports of zeros and poles: if the centers differ, subtraction of their circle equations gives a rational real part for any intersection point. On either circle, the corresponding $u$ in the displayed set then has rational real part. The number $2\Re u=u+u^{-1}$ is a rational algebraic integer, and the order of $u$ is divisible by four (since $u^{2s}=-1$). The only possibilities with rational real part are consequently $u=\pm i$. The real part of the intersection would equal both centers, impossible. Concentric circles of different radii are disjoint. On a fixed circle the positive-time condition fixes $(a,b)$. Among factors on this circle take the largest $s$ with nonzero exponent. A primitive $4s$-th root gives a zero or pole absent for every smaller index. Its order of vanishing cannot cancel. Evaluation at $\pi$ is injective, proving the assertion.

**Verified exclusions.** In the search below $a,b,c,d$ denote integer numerators with common positive denominator $h$. It tests
\[
 4h\arctan(((a+b\pi)/h)^s)=c+d\pi,\quad 0<(a+b\pi)/h\le1,\quad bc\ne0.
\]

* For $|a|,|b|,|c|,|d|\le64$, $1\le h\le32$ and $1\le s\le8$, the verifier excludes all 2,796,736,512 parameter tuples in the stated time range. Equivalent representations are counted. The absolute gap after division by $h$ exceeds $4\cdot10^{-9}$ throughout this box.
* For $|a|,|b|,|c|,|d|\le4$, it excludes **every** $h,s\ge1$. To verify the unbounded tails put $A=a+b\pi>0$ and $C=c+d\pi$. The integer interval checks give $A<17$, $|C|>1/10$, and either $4A=C$ or $|4A-C|>1/100$. At $s=1$ one has $0<4A-4h\arctan(A/h)\le 4A^3/(3h^2)$; at $s\ge2$ the left side of the searched equation, $4h\arctan((A/h)^s)$, is at most $4A^2/h$. Both comparisons exclude $h>12000$. Writing $j=\lceil A\rceil$, we verify $j\le17$ and $j-A>1/10$. For $h\ge j$ and $s\ge2$, the latter left side is at most $4j(A/j)^s\le68(169/170)^s<1/10$ for $s\ge1200$. This leaves a finite interval check.

The verifier below uses Python integers, outward rounding, the alternating arctangent series, Machin's identity and monotonicity. It compares each left-hand enclosure to its two neighbors among disjoint sorted right-hand enclosures. Within the small box it skips higher powers once the left-hand upper bound is below every positive right side.

This restricts one explicit mechanism for transporting an endpoint relation. It leaves open whether a nontrivial hit exists anywhere outside the proved ranges, whether $e,e^\pi$ are algebraically independent, and unrestricted Schanuel. Classical input for the uniqueness and rational-time arguments: [Lindemann–Weierstrass](https://encyclopediaofmath.org/wiki/Lindemann_theorem).

<details>
<summary>Reproduce both exclusions with Python 3 (standard library)</summary>

```python
"""Exact interval search for 4h atan(((a+b*pi)/h)**s) = c+d*pi."""
from bisect import bisect_right
from fractions import Fraction

SCALE = 1 << 100
BOUND, MAX_DEN, MAX_POWER = 64, 32, 8


def ceil_div(x, y):
    return -((-x) // y)


def atan_small(x):
    """Enclose SCALE*atan(x/SCALE) for integer 0 <= x <= SCALE/2."""
    assert 0 <= 2*x <= SCALE
    lo = hi = 0
    low_power = high_power = x
    j = 0
    while high_power > 1:
        low_term = low_power // (2*j+1)
        high_term = ceil_div(high_power, 2*j+1)
        if j % 2:
            lo -= high_term
            hi -= low_term
        else:
            lo += low_term
            hi += high_term
        low_power = low_power*x*x // (SCALE*SCALE)
        high_power = ceil_div(high_power*x*x, SCALE*SCALE)
        j += 1
    # The alternating-series tail is no larger than the next power.
    return lo-high_power, hi+high_power


def atan_inv(m):
    return atan_small(SCALE//m)[0], atan_small(ceil_div(SCALE,m))[1]


def pi_bounds():
    a, b = atan_inv(5)
    c, d = atan_inv(239)
    return 16*a-4*d, 16*b-4*c


PI_LO, PI_HI = pi_bounds()


def atan4(x):
    """Enclose 4*SCALE*atan(x/SCALE) on the unit interval."""
    if 2*x <= SCALE:
        lo, hi = atan_small(x)
        return 4*lo, 4*hi
    numer = SCALE*(SCALE-x)
    lo = atan_small(numer//(SCALE+x))[0]
    hi = atan_small(ceil_div(numer,SCALE+x))[1]
    return PI_LO-4*hi, PI_HI-4*lo


def affine(a, b):
    lo, hi = sorted((b*PI_LO, b*PI_HI))
    return a*SCALE+lo, a*SCALE+hi


def main():
    values = range(-BOUND, BOUND+1)
    rhs = sorted((*affine(c,d),c,d) for c in values if c for d in values)
    assert all(left[1]<right[0] for left,right in zip(rhs,rhs[1:]))
    starts = [v[0] for v in rhs]
    best, witness, rows = None, None, 0
    for h in range(1, MAX_DEN+1):
        for a in values:
            for b in values:
                if not b:
                    continue
                lo, hi = affine(a,b)
                if hi<=0 or lo>h*SCALE:
                    continue
                assert 0<lo<=hi<=h*SCALE
                base_lo, base_hi = lo//h, ceil_div(hi,h)
                power_lo = power_hi = SCALE
                for s in range(1,MAX_POWER+1):
                    power_lo = power_lo*base_lo//SCALE
                    power_hi = ceil_div(power_hi*base_hi,SCALE)
                    left = h*atan4(power_lo)[0]
                    right = h*atan4(power_hi)[1]
                    k = bisect_right(starts,left)
                    neighbors = rhs[max(0,k-1):k+1]
                    for rlo,rhi,c,d in neighbors:
                        gap = max(rlo-right,left-rhi)
                        assert gap>0, (a,b,c,d,h,s)
                        if best is None or gap*best.denominator<best.numerator*h*SCALE:
                            best = Fraction(gap,h*SCALE)
                            witness = (a,b,c,d,h,s)
                    rows += 1
    print("rows, rhs per row, tuples:",rows,len(rhs),rows*len(rhs))
    print("certified lower bound on abs(4 atan(t^s)-(c+d*pi)/h):",best)
    print("tuple minimizing the computed lower bound (a,b,c,d,h,s):",witness)


def check_tails():
    def away_from_zero(box):
        lo,hi = box
        return min(abs(lo),abs(hi)) if lo*hi>0 else 0
    assert all(100*away_from_zero(affine(a,b))>SCALE for a in range(-20,21)
               for b in range(-20,21) if a or b)
    rhs=sorted((*affine(c,d),c,d) for c in range(-4,5) if c for d in range(-4,5))
    assert all(10*away_from_zero((lo,hi))>SCALE for lo,hi,c,d in rhs)
    assert all(left[1]<right[0] for left,right in zip(rhs,rhs[1:]))
    starts=[rec[0] for rec in rhs]
    assert 680*169**1200 < 170**1200
    checked=0
    for a in range(-4,5):
        for b in range(-4,5):
            if not b:
                continue
            lo,hi=affine(a,b)
            if hi<0: continue
            first=ceil_div(hi,SCALE)
            assert lo>0 and (first-1)*SCALE<lo and first<=17
            assert 10*(first*SCALE-hi)>SCALE
            for h in range(first,12001):
                x,y=lo//h,ceil_div(hi,h)
                u,v=x,y
                for s in range(1,1200):
                    if 40*h*v<SCALE:
                        break
                    l,r=h*atan4(u)[0],h*atan4(v)[1]
                    k=bisect_right(starts,l)
                    for rl,rh,c,d in rhs[max(0,k-1):k+1]:
                        assert r<rl or rh<l,(a,b,c,d,h,s)
                    checked+=1
                    u,v=u*x//SCALE,ceil_div(v*y,SCALE)
    print("small coefficient box passed; interval rows after tail bounds:",checked)

if __name__ == "__main__":
    main()
    check_tails()
```

</details>
