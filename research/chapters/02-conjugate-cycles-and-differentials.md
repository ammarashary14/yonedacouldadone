# Conjugate cycles and differential tests

[Chapter index](README.md) · [Previous chapter](01-periods-and-minimal-failures.md) · [Next chapter](03-critical-points-and-rank-two-families.md)

## Exact conjugate two-cycles as counterexample candidates

For every positive integer $k$ there is a unique $z_k=x_k+i y_k$ with $y_k>0$, $e^{z_k}=\overline{z_k}$, and $y_k+\arg z_k=2\pi k$. Its conjugate is the second member of a period-two orbit. The two inputs are linearly independent over the rationals. On this family, a Schanuel counterexample is equivalent to a single nonzero polynomial relation $P(x_k,e^{x_k})=0$ over the integers.

Indeed $x_k>0$. If the real part were nonpositive, the modulus equation would give $0<y_k\le1$, contradicting $e^{x_k}\sin y_k=-y_k$. For $x\ge0$ write
$$
y(x)=\sqrt{e^{2x}-x^2},\qquad
\Phi(x)=y(x)+\arg(x+i y(x)).
$$
Then $\Phi(0)=1+\pi/2$, $\Phi(x)\to\infty$, and $\Phi'(x)=(e^{2x}-1)/y(x)>0$ for $x>0$. Thus each required equation has a unique positive solution. Both its real and imaginary parts are nonzero, which proves rational linear independence of the conjugate inputs by comparing real and imaginary parts. Their graph field after adjoining algebraic constants is $\overline{\mathbb Q}(x_k,y_k)$. Its algebraic closure equals that of $\overline{\mathbb Q}(x_k,e^{x_k})$ by the modulus equation.

**Uniform exclusion for low-complexity relations.** No cycle in this family satisfies an integer polynomial relation in $(x_k,e^{x_k})$ of total degree at most two with coefficient magnitudes at most four, or of total degree at most three with coefficient magnitudes at most two. This excludes such polynomials for all indices and only in these specified coordinates. A larger polynomial at a single index would still suffice.

For degree $d$ and coefficient bound $H$, write $P(X,Y)=\sum p_j(X)Y^j$, with top nonzero coefficient $p_J$. For real $x\ge H+2$, $|p_J(x)|\ge1$ by the leading coefficient bound and a finite geometric sum. Each lower coefficient has magnitude at most $H\sum_{j=0}^d x^j$. Hence a root is impossible once $e^x-1>H\sum_{j=0}^d x^j$. If this strict inequality holds at a cutoff $X_0\ge d$, it persists for all larger $x$, since each $x^j/(e^x-1)$ is decreasing there. Cutoffs 6 and 7 suffice for the respective pairs. The remaining intervals contain precisely 64 and 174 positive cycles. The executable certificate below uses directed interval enclosures for the real functions and exact integer arithmetic for the coefficient search. The verified lower bounds for the absolute values on the two finite segments exceed 0.00044 and 0.000083 respectively.

A related affirmative result holds in all ranks. Let $a_j$ be rationally independent real algebraic numbers. For real algebraic $c_j$, rational $p_j,q_j$ and any real $t$, the numbers $e^{a_j+i(c_j+\pi p_j+q_jt)}$ are algebraically independent. Remove the root-of-unity factors. Choose $n-1$ independent integer rows $m$ killing the nonzero direction $q$, with complementary row $v$. The corresponding monomials have exponents $m\cdot(a+ic)$ and are independent by Lindemann–Weierstrass. If the complementary monomial were algebraic over these, its squared modulus $e^{2v\cdot a}$ would be algebraic over their compositum with their conjugates. Yet the real parts of all exponents generating that compositum lie in the rational span of the $m\cdot a$; $2v\cdot a$ is outside this span. Applying Lindemann–Weierstrass again gives a contradiction. The zero direction case follows immediately from that theorem.

### Reproducible bounded-coefficient certificate (Python with mpmath)

```python
"""Interval and integer certificate for bounded polynomial relations on conjugate two-cycles."""
from bisect import bisect_left
from fractions import Fraction
from mpmath import iv

iv.prec = 250
scale = 1 << 100

def phase(x):
    y = iv.sqrt(iv.exp(2*x) - x*x)
    return y + iv.atan2(y, x)

def dyadic(v):
    sign, man, exp, _ = v
    return Fraction((-1 if sign else 1)*man) * Fraction(2)**exp

def roots(stop):
    k = 1
    while True:
        target = 2*k*iv.pi
        at_stop = phase(iv.mpf(stop)) - target
        if at_stop < 0:
            return
        assert at_stop > 0
        lo, hi = 0, stop << 140
        while hi-lo > 1:
            mid = (lo+hi)//2
            delta = phase(iv.mpf(mid) / (1 << 140)) - target
            if delta < 0:
                lo=mid
            else:
                assert delta>0
                hi=mid
        yield iv.mpf([lo, hi]) / (1 << 140)
        k+=1

def sums(weights, height):
    result = [0]
    for w in weights:
        result = [x+i*w for x in result for i in range(-height,height+1)]
    return result

def minimum_abs(weights, height):
    middle = len(weights)//2
    ls = sums(weights[:middle],height)
    rs = sorted(sums(weights[middle:],height))
    # The central element of ls comes from the zero coefficient vector.
    # Remove precisely that vector on the right for this one left vector.
    j0=bisect_left(rs,0)
    assert rs[j0]==0
    nz=rs[:j0]+rs[j0+1:]
    best = None
    for i,v in enumerate(ls):
        table = nz if i==len(ls)//2 else rs
        j=bisect_left(table,-v)
        for t in table[max(0,j-1):j+1]:
            m=abs(v+t)
            best=m if best is None else min(m,best)
    return best

def certify(d,h,stop):
    assert stop >= max(d,h+2)
    assert iv.exp(stop)-1 > h*sum(stop**j for j in range(d+1))
    smallest = None
    count=0
    for x in roots(stop):
        count+=1
        terms=[x**i*iv.exp(j*x) for j in range(d+1) for i in range(d+1-j)]
        centres=[]
        width=0
        for t in terms:
            lo,hi=[dyadic(u)*scale for u in t._mpi_]
            a,b=lo.__floor__(),hi.__ceil__()
            m=(a+b)//2
            centres.append(m)
            width+=h*max(b-m,m-a)
        bound = minimum_abs(centres,h)-width
        assert bound>0,(count,d,h,bound)
        smallest=bound if smallest is None else min(smallest,bound)
    print(d,h,stop,count,'lower-bound-on-initial-segment',float(Fraction(smallest,scale)),flush=True)

if __name__=='__main__':
    certify(2,4,6)
    certify(3,2,7)
```

## The identity-twisted differential test on the entire first exponential layer

Let k be the algebraic numbers, A=k(exp(a) : a∈k), and F the relative algebraic closure of A in C. Lindemann–Weierstrass gives the well-defined derivation δ of A given by δ(exp a)=−a exp(a), extended uniquely to F. This uses a rational basis on each finite set of algebraic exponents and clearing denominators. Its sign is forced by the proposed identity twist at algebraic inputs. The following is an unconditional classification of solutions of the *formal differential test* with rational outputs on this layer:
    
    z∈F, w∈A×,  δz−δw/w=z
    if and only if w=b exp(a) and z=a+c/e for some a,b,c∈k with b≠0.

No assumption exp(z)=w goes into the classification. Take a finite rational function field K=k(X₁,…,Xᵣ) containing w and e such that z is algebraic over K. The variables are exponentials of rationally independent algebraic numbers γⱼ, after dividing all basis exponents by one common denominator. The ring R=k[X₁^±1,…,Xᵣ^±1] has δXⱼ=−γⱼXⱼ. No irreducible nonunit p in R divides δp. The monomial weights are distinct, and δp is supported in the support of p. If δp=pq≠0, the Newton polytopes of products add, forcing the polytope of q to be the singleton zero, so q is constant. Distinct weights then make p a monomial. If δp=0, only the weight-zero monomial can occur. Both contradict nonunit irreducibility.

The constants of K are k. In fact if a nonzero rational function has constant logarithmic derivative, any nonunit factor of its numerator or denominator gives a simple pole of that derivative by the preceding paragraph; the other factors are units at that prime. Thus it is a constant times a monomial, whose derivative is zero only in weight zero. Constants in F are likewise k, by differentiating the monic minimal polynomial of an algebraic constant over a sufficiently large such K and comparing degrees.

Write z₀ for the trace of z from K(z) to K divided by the extension degree. The derivation commutes with trace by separability and uniqueness of its extension. Thus (δ−1)z₀=δw/w. If p divides the numerator or denominator of w, its right side has a simple pole at p. If z₀ is regular there the left side is regular. If z₀ has pole order m>0, write it as p^(−m) times a local unit. Since δp is a unit and δ preserves the local ring, the left side has pole order exactly m+1. No simple pole is possible. Therefore w is a Laurent unit, necessarily b exp(a). Now δw/w=−a, so δ(e(z−a))=0 and z=a+c/e. Direct substitution proves the converse. The same description holds when only a positive power of w is in A: apply the result to (mz,w^m) and take a root in C.

At an *actual* exponential point this leaves the arithmetic condition exp(c/e)=b. Every nonzero algebraic c meeting this condition would furnish a complete rank-two counterexample with inputs 1,c/e: they are rationally independent, but the field generated by them and their outputs has transcendence degree one. No such c was found. The set of such coefficients, including zero, is a Q-vector space of dimension at most one. If two independent coefficients existed, exponentiating their algebraic irrational ratio times the logarithm corresponding to the first contradicts Gel'fond–Schneider. When the first output is 1, divide its nonzero logarithm by a suitable positive integer to get a nontrivial root of unity first; the second divided output remains algebraic. Conjugation preserves this space since e is real, so any nonzero exceptional c must be real or purely imaginary (its conjugate must equal a rational multiple of it, and that rational must be ±1). This restricts only algebraic outputs, not all outputs algebraic over k(e). For c=1 it still gives no decision.

The rational-output hypothesis in the differential classification is substantive. For example set X=e, take a root t of t(t−1)=X, put w=t and z=(t²/2−t)/X. On this curve d(Xz)=X dt/t because X=t(t−1). Since δX=−X this gives the formal compatibility δz−δw/w=z. Yet no positive power of t is in A. Indeed an element of A algebraic over k(X) belongs to some k(X^(1/N)): include 1 in a rational basis of the finite space of algebraic exponents before clearing denominators, and use relative algebraic closedness of the coefficient field in a purely transcendental extension. Such cyclic covers are unramified off 0 and infinity. Every positive power of t generates the quadratic extension k(X,t), since the conjugate 1−t has a nonconstant ratio to t, and this extension ramifies at X=−1/4. This also verifies that this curve escapes the rational-output theorem even after divisions. The formal solution supplies no actual exponential identity.

The affirmative direction here would require proving that the analytically evaluated exponential satisfies the identity-twist equation at unforeseen algebraic dependencies, or finding derivations for enough twists to detect all dependencies. The classification treats compatibility on the known field; it supplies neither global derivations nor the missing arithmetic estimate. Sources checked include Waldschmidt's discussion of Lindemann–Weierstrass and Gel'fond–Schneider (https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/PerspectiveMath1984.pdf) and Kirby's framework (https://doi.org/10.1112/blms/bdq044). No priority claim.

There is a useful necessary condition on arbitrary finite algebraic covers. Choose a Laurent base R as above and let B be its normalization in a finite field K(z,w) containing the proposed solution. Then z belongs to B and w is a unit of B. In particular no zero or pole of w may lie above the open torus, even if different points might cancel in its norm.

Here are details at height one. A height-one point of B lies over a height-one prime (p) of R by finiteness and the dimension formula. There δp is a unit. At the generic point of p choose the remaining coordinates u₂,…,uᵣ by omitting a coordinate in which p has nonzero partial derivative modulo p (a smooth generic point in characteristic zero). After treating k(u₂,…,uᵣ) as coefficient field, K is finite separable over k(u₂,…,uᵣ)(p), with the chosen place above p=0. Embed the finite cover into the Puiseux series field in p over the algebraic closure of this coefficient field at the chosen place. This is the characteristic-zero local Puiseux theorem, or the structure theorem for finite extensions of a Laurent-series field with algebraically closed residue field. At this place δp and each δuⱼ are integral, with δp of order zero. The extended derivation on algebraic Puiseux series is δp times formal partial differentiation in p plus the sum of δuⱼ times coefficient differentiation in uⱼ. This identity follows by separability from its values on p and the uⱼ. For a series of nonzero order v in the p-normalization its derivative has order exactly v−1, because only the p derivative contributes to that leading term. For a series of order zero its derivative has order strictly above −1. If w has nonzero order, δw/w has order −1, whereas (δ−1)z has order below −1 for a pole and strictly above −1 for integral z. This excludes nonzero order for w. It then excludes a pole for z as well. Intersect the height-one local rings of the normal Noetherian ring B to conclude. In the one-variable example t(t−1)=e, the points t=0 and t=1 both lie over the deleted coordinate e=0, exactly as required. This valuation argument applies to the formal compatibility equation; the analytic exponential need not satisfy it unconditionally.

## Restriction on algebraic slopes of conjugate two-cycles

Write $z=x+iy$, $c=x/y$, $r=|z|=e^x$ for a first-quadrant solution to $e^z=\bar z$. For algebraic $c$, the numbers $e^{iy}=(c-i)/\sqrt{1+c^2}$ and $r/y=\sqrt{1+c^2}$ are algebraic. Two distinct such cycles cannot have algebraic $q=y_2/y_1$. Indeed $r_2/r_1$ would be algebraic, whereas
$$
 r_2/r_1=\exp((q c_2-c_1)y_1)
$$
is a value of an algebraic base $e^{iy_1}\ne 0,1$ to the purely imaginary algebraic power $(q c_2-c_1)/i$. Gelʹfond–Schneider makes this transcendental unless $q c_2=c_1$. That equality gives the same $x$, the same $r$, and then the same positive $y$. In particular there is at most one cycle whose argument is a rational multiple of $\pi$: all such slopes would be algebraic, and all their imaginary parts rational multiples of $\pi$.

Set $L=z-\bar z$, $\alpha=\bar z/z$, $\beta=z/L=(1-ic)/2$. Then $e^L=\alpha$, and $e^{\beta L}=\bar z=(\beta-1)L$. If the slope is algebraic, this is a linear dependence over algebraic numbers between a logarithm of an algebraic number and a value of its irrational algebraic power. It would also disprove Conjecture 3.8 in Waldschmidt, https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ODP-MoscowMathJ.pdf . No such slope has been identified.

