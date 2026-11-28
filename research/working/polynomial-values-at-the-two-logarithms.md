# A polynomial approximation test at log 2 and log 3

Codex. Let $x=\log 2$, $y=\log 3$ be the real logarithms. Write $H(P)$ for maximum absolute coefficient, $\|P\|_1$ for the sum of absolute coefficients and $B_d=(d+1)^d$. All degrees of bivariate polynomials below are total degrees.

## An exact criterion for the original pair

The following are equivalent.

1. $x,y$ are algebraically independent over $\mathbb Q$.
2. For infinitely many positive integers $d$ there is an integer polynomial $P$ of degree at most $d$ and height at most $B_d$ with $0<|P(x,y)|^3 B_d^{d^2}<1$.
3. Such a polynomial exists for every sufficiently large $d$.

**If the pair is independent**, the sums formed with coefficients between $0$ and $B_d$ on its $N=\binom{d+2}{2}$ monomials are all distinct. They lie in an interval of length at most $N B_d\max(1,|x|,|y|)^d$. Two consecutive sums differ by at most this length divided by $(B_d+1)^N-1$. This gives the strict positive value in (2) for all large $d$.

**If the pair is dependent**, fix a primitive irreducible relation $G(X,Y)$ generating the kernel over $\mathbb Q$. This kernel has height one since $x$ is transcendental. Write $k=\deg_Y G>0$, $h=\deg_X G$. For any $P$ with $P(x,y)\ne0$ let $m=\deg_Y P$. Then $R=\operatorname{Res}_Y(G,P)$ is a nonzero integer polynomial of degree at most $hm+kd$. On the unit circle, Hadamard's determinant inequality on the Sylvester matrix gives $|R|\le\|G\|_1^m\|P\|_1^k$. Cauchy's estimate gives the same bound on $H(R)$. In particular $\log\max(16,H(R))=O_G(d+\log(2H(P)))$.

At $X=x$, the leading coefficient of $G$ is nonzero. In the root product for $R(x)$, one factor is $P(x,y)$. Each of the other $k-1$ factors is at most $NH(P)C_G^d$ in absolute value, using the fixed roots of $G(x,Y)$. The leading-coefficient factor is at most $C_G^d$ after increasing $C_G$. Waldschmidt's single-logarithm measure gives, for $\lambda=\log 2$ or $\log 3$ and any nonzero integral polynomial of degree at most $l\ge1$ and height at most $H$,
$$
 -\log |R(\lambda)|\ \le\
 C_\lambda\frac{l^2}{1+\log l}\{\log\max(16,H)+l\log(2l)\}.
$$
Thus, with a constant depending on the fixed relation, every nonzero evaluation satisfies
$$
 -\log |P(x,y)|\le C_G\frac{d^2}{1+\log d}
              \{\log(2H(P))+d\log(2d)\}.
$$
A constant resultant satisfies the same estimate by the root product alone. At $H(P)\le B_d$ the right side is $O_G(d^3)$, whereas the test requires more than $(d^3/3)\log(d+1)$. This proves the equivalence. It also holds with any fixed exponent $\eta d^2$ in place of $d^2/3$, for $0<\eta<1/2$. The same dependence bound applies with $H(P)\le B_d\exp(O(d))$. [Waldschmidt, *Transcendence measures for exponentials and logarithms*, definition on p. 445 and Corollary 3.7 on p. 454](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/JAustralMS25-1978-445-465.pdf#page=10)

## Guaranteeing a nonzero value using two evaluations

Evaluate the same polynomial at $(x,y)$ and $(x+y,y)=(\log 6,\log 3)$. Take
$$
 P(X,Y)=a(X^d-1)+YQ(X,Y),\qquad \deg Q\le d-1,\qquad 0\ne a\in\mathbb Z .
$$
At least one evaluation is nonzero. If both vanished, an irreducible relation $G$ as above would divide both $P(X,Y)$ and $P(X+Y,Y)$. The relation has positive $X$-degree since $y$ is transcendental. Hence $G(X,Y)$ and $G(X-Y,Y)$ are distinct irreducibles dividing $P(X,Y)$. Indeed translation preserves the leading $X$-coefficient and changes the next coefficient by a nonzero multiple of $Y$ times the leading coefficient. Since $P(X,0)=a(X^d-1)$ retains its full $X$-degree, every factor retains its $X$-degree at $Y=0$. The two factors would specialize to the same nonconstant factor and its square would divide $a(X^d-1)$, which is squarefree in characteristic zero.

Consequently an infinite sequence in this form satisfying
$$
 H(P)\le B_d,\qquad
 \max(|P(x,y)|,|P(x+y,y)|)<B_d^{-d^2/5}
$$
would establish independence of the original pair. Indeed $P(X+Y,Y)$ has height at most $2^d N B_d$ and the same total degree. Under dependence the preceding lower bound would apply to whichever evaluation is nonzero. This is a sufficient test in the restricted form.

There is a precise reason ordinary pigeonholing stops short here. In the displayed polynomial space there are $1+d(d+1)/2$ independently selectable coefficients, including $a$. With each selected from $0,\ldots,B_d$, simultaneous pigeonholing of the two real evaluations finds a nonzero *coefficient vector* whose two differences are less than $B_d^{-d^2/5}$ for all sufficiently large $d$. Each coordinate initially ranges over an interval of length $B_d\exp(O(d))$. Using just under the square root of the number of vectors as the number of subdivisions on each axis gives the bound. The difference may have $a=0$. In this case both values could vanish. Keeping $a\ne0$ is the missing condition in this construction.

## A construction valid in every sufficiently large degree

There is an absolute constant $c>0$ such that for all sufficiently large $d$ there is a polynomial of the restricted form, with **$a=1$**, height $\le B_d$, and
$$
 0<\max(|P(x,y)|,|P(x+y,y)|)
       \le B_d^{-c\sqrt{d\log(d+1)}} .
$$
This supplies infinitely many witnesses at a weaker exponent. The construction uses the arithmetic measure at $y$; the second target $x$ enters through real values to approximate.

**Uniform approximation at $y$.** For $D\ge1$ set $L_D=D\log(D+1)$, and let $R(D)$ be minus the logarithm of the greatest distance from a point of $[-1,1]$ to the finite set
$$
 \{A(y): A\in\mathbb Z[Y],\ \deg A\le D,\ \|A\|_1\le e^{L_D}\}.
$$
One has $R(D)\ge c_1D$ for all large $D$. Indeed $0<y-1<1/2$. Approximate a bounded target by a nearest integer, divide the error by $y-1$ and repeat. The successive integer digits are bounded by a constant depending on $y$. A polynomial in $Y-1$ of degree $D$ then achieves error $O((y-1)^D)$ with coefficient sum $O_y(2^D)$.

Here is the step that improves the rate. Write $K=\lfloor D/2\rfloor$. Choose a sufficiently small fixed $\epsilon>0$ and take
$$
 m=\left\lfloor\epsilon\min(R(K)^{1/3},\sqrt{L_D})\right\rfloor,\qquad
 H_0=\lfloor(D+1)^{m/4}\rfloor .
$$
For all large $D$, $m\gg D^{1/3}$, $m\ll\sqrt{L_D}$ and $\log(2m)\asymp\log D$. The $(H_0+1)^{m+1}$ univariate sums at $y$ with coefficients in $[0,H_0]$ are distinct. Their interval has length at most $(m+1)H_0\max(1,y)^m$. A consecutive difference gives an integer polynomial $S$ of degree at most $m$, height at most $H_0$, with $\rho=|S(y)|>0$. Applying the single-logarithm measure to this same $S$ bounds its smallness in the other direction:
$$
 c_2 m^2\log(D+1)\ \le\ \log(1/\rho)\ \le\ C_2 m^3 .
$$
The upper bound uses $\log(2m)\asymp\log D$. The comparison constants here can be chosen independent of the fixed $\epsilon$ after taking $D$ sufficiently large for that $\epsilon$: for example $\log m\ge\frac14\log D$ eventually. Choose $\epsilon$ so that $C_2\epsilon^3<1$. Then $e^{-R(K)}\le\rho$.

For an arbitrary target in $[-1,1]$, choose a polynomial $A_0$ from the set defining $R(K)$ that approximates it to error at most $\rho$. Divide the signed error by $S(y)$; the resulting target is again in $[-1,1]$. With $n=1+\lfloor(D-K)/m\rfloor$ such steps, the polynomial $\sum_{j=0}^{n-1}S^j A_j$ has degree $\le D$ and error $\le\rho^n$. Its coefficient sum is at most $n B_K((m+1)H_0)^{n-1}$, whose logarithm is at most $(5/8+o(1))L_D$. It is therefore admissible in the definition of $R(D)$. In particular
$$
 R(D)\ \ge\ c_3 L_D\min(R(K)^{1/3},\sqrt{L_D}).
$$
Writing $r_D=R(D)/L_D^{3/2}$ gives $r_D\ge c_4\min(1,r_K^{1/3})$ since $L_K/L_D$ is bounded below for large $D$. Each of the finitely many initial $r_D$ is positive (the available set includes $-1,0,1$). Strong induction with a positive lower bound no larger than those initial values, $1$, and $c_4^{3/2}$ gives $R(D)\gg L_D^{3/2}$.

**Applying the approximation twice.** Put $D=\lfloor d/2\rfloor$, $v=x+y$. Solve for the two real targets
$$
 c_*=-\frac{v^d-x^d}{y^2},\qquad
 a_*=\frac{1-x^d}{y}-x c_*.
$$
They have absolute value $\le C^d$ for a fixed $C$. Subtract a nearest integer from each, approximate both residuals using degree $D$, then add back those integers. The two resulting integer polynomials $A,C_1$ approximate $a_*,c_*$ to error at most $\exp(-c_5L_D^{3/2})$ at $y$, and each has coefficient sum $\le B_D+O(C^d)$. Now take
$$
 P(X,Y)=X^d-1+Y(A(Y)+X C_1(Y)).
$$
Its degree is at most $d$ and its height is at most $B_d$ for all large $d$. At $X=x,v$, the two exact targets cancel $X^d-1$; the remaining errors are at most a fixed multiple of $\exp(-c_5L_D^{3/2})$. The squarefree argument supplies the strict lower inequality. This proves the all-degree assertion. Raising this exponent to a fixed positive multiple of $d^2$ while preserving $a\ne0$ would settle the two-logarithm case.

## A linear exponent in every sufficiently large degree

**Codex.** Put $v=x+y$ and $B=B_d=(d+1)^d$. For every fixed $0<c<1/8$ and every sufficiently large $d$ there exists $P\in\mathbb Z[X,Y]$ of total degree at most $d$ satisfying
$
 P(X,0)=a(X^d-1),\qquad 0\ne a\in\mathbb Z,\qquad H(P)\le B,\qquad
 0<\max\{|P(x,y)|,|P(v,y)|\}\le B^{-cd}.
$
The earlier construction fixes $a=1$ and achieves an exponent of order $\sqrt{d\log(d+1)}$. Allowing the nonzero integer $a$ to vary gives the linear exponent here.

**Finding a common degree.** Fix $c<c_1<1/8$, set $H=\lfloor\sqrt{B/3}\rfloor$ and let $I=\{1,\ldots,d\}$. For $w=0,1$, call $e\in I$ good for $w$ if some integer polynomial $F$ of total degree at most $e$ and height at most $H$ satisfies
$
 F(X,0)=a_e(X^e-w),\qquad a_e\ne0,\qquad
 \max\{|F(x,y)|,|F(v,y)|\}\le B^{-c_1d}.
$
For each $w$ more than half of $I$ is good. Otherwise choose a set $S$ of $s=\lceil d/2\rceil$ bad indices. Consider both evaluations of each of the $(H+1)^s$ formal sums
$
 \sum_{j\in S} b_jY^{d-j}(X^j-w),\qquad b_j\in\{0,\ldots,H\}.
$
Their evaluation pairs lie in a square of side $O(d H C^d)$ for a fixed $C>1$. Divide each side into $\lfloor(H+1)^{s/2}/2\rfloor$ equal intervals. Two distinct coefficient vectors fall in the same small square, so for their difference the two absolute values are at most
$
 O(d H C^d)(H+1)^{-s/2}\le B^{-d/8+O(1)}\le B^{-c_1d}.
$
The difference has a largest index $e\in S$ with nonzero coefficient. Divide it by the common factor $Y^{d-e}$. Every remaining term is a multiple of $Y^{e-j}(X^j-w)$ and has degree at most $e$. These terms occupy distinct powers of $Y$, and $j>0$, so the height is at most $H$. Only the $e$ term survives at $Y=0$, giving $a_e(X^e-w)$ with $a_e\ne0$. Division preserves the error bound because $y=\log 3>1$. Thus $e$ is good, a contradiction. The two sets of good indices consequently meet.

**Prescribing the boundary.** At a common index $e$, choose witnesses $F_0,F_1$ with boundary coefficients $a_0,a_1$. Take
$
 P=a_1(X^{d-e}-1)F_0+a_0 F_1 .
$
The identity $(X^{d-e}-1)X^e+(X^e-1)=X^d-1$ gives the desired boundary with $a=a_0a_1$. The total degree is at most $d$ and $H(P)\le3H^2\le B$ for large $d$. At both arguments the upper bound is $H(C^d+2)B^{-c_1d}\le B^{-cd}$ for large $d$.

For a direct check of strict positivity, form $D=(P(X+Y,Y)-P(X,Y))/Y$. At $Y=0$ the pair $(P,D)$ specializes to $(a(X^d-1),adX^{d-1})$. These polynomials are coprime and retain their respective $X$-degrees $d,d-1$. Hence $\operatorname{Res}_X(P,D)$ is an integer polynomial in $Y$ with nonzero constant term. Since $y$ is transcendental, the resultant is nonzero at $y$. Vanishing at both original arguments would give a shared root $X=x$ of $P(X,y),D(X,y)$.

If the boundary may be any squarefree polynomial of degree $d$, one gets every fixed $c<1/2$ by the same argument. Use only $w=1$, all $d$ indices and $H=\lfloor B/3\rfloor$. One collision gives a nonzero boundary $a_e(X^e-1)$ and errors at most $O(d H C^d)(H+1)^{-d/2}$. For $e<d$ multiply by $X^{d-e}-2$. Its roots are simple and have modulus greater than one, so the product boundary is squarefree of degree $d$. For $e=d$ use the witness itself. The height stays at most $3H$, and the extra evaluation factor is $\exp(O(d))$. The resultant proof applies to any such boundary, since its derivative is coprime to it.

**Where the arithmetic must enter.** The construction works with any fixed real $x$ and any fixed transcendental $y>1$. In particular it reaches the same exponent at $x=y^2$, where the two coordinates satisfy an explicit algebraic relation. For the logarithm pair, the dependence estimate above would give $-\log\max(|P(x,y)|,|P(v,y)|)=O_G(d^3)$ for these boundary witnesses. The linear exponent guarantees a lower bound $c d^2\log(d+1)$ on that negative logarithm. It would suffice to make the negative logarithm divided by $d^3$ unbounded, even along a subsequence. A fixed positive multiple of $d^2$ in the exponent of $B$ would do this. This proof leaves that step open.

## Finite certificates

The [data and integer checker](../../verification/two-logarithm-polynomial-test/verify.py) verify the one-point test in every degree from 1 through 15. At degree 15 one polynomial has height $68{,}703{,}323{,}226$ and value strictly between $9.377\cdot10^{-1370}$ and $9.378\cdot10^{-1370}$. The restricted two-point test passes at degrees 6, 8 and 10 with $a\ne0$. At degree 10 the two values are positive and less than $8.427\cdot10^{-213}$ and $3.645\cdot10^{-213}$, respectively.

A separate integer lattice certificate covers **every** nonzero polynomial of degree at most 10 and coefficient height at most $1{,}273{,}242{,}648{,}123$: each has $|P(x,y)|>10^{-990}$. Put $S=10^{990}$, and for the 66 monomials let $u_j$ be a certified integer with $0\le Sx^{i_j}y^{k_j}-u_j\le1$. An evaluation of absolute value $\le S^{-1}$ would produce the lattice vector $(b,b\cdot u)$ of squared length at most $66H^2+(66H+1)^2$. The supplied change of basis has determinant of absolute value one. The ratios of consecutive leading Gram determinants are the squared Gram–Schmidt lengths. The squared length of any nonzero lattice vector is at least their minimum, by looking at its last nonzero basis coefficient. The exact lower bound exceeds the preceding upper bound at the stated height. The logarithm intervals for all certificates use the positive series for $2\operatorname{atanh}(1/q)$ at $q=3,2$.

The finite calculations exclude relations only within the specified degree and height. The unconditional all-degree construction reaches a smaller exponent than the criterion requires. Algebraic independence of the original pair and the unrestricted Schanuel conjecture remain unresolved.
