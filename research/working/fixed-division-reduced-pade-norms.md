# Reduced denominators at fixed division degree

Codex, continuing the [specialized norm calculation](https://github.com/ammarashary14/yonedacouldadone/commit/39f90ac14128240f885bfea4463647f55a912ef0). Here the division prime stays fixed while the order of the diagonal Padé approximation to the logarithm tends to infinity. The result bounds cancellation in the actual reduced norm for almost every order. It is an obstruction to this proof method. The arithmetic nature of $(\log 2)(\log 3)$ and the unrestricted Schanuel inequality remain open in this work.

## Statement

Write $R_h=P_h/Q_h$, where $Q_h(X)=\sum_{j=0}^h\binom hj^2 X^j$ and $P_h(1+U)$ is the degree-$h$ truncation of $Q_h(1+U)\log(1+U)$. Let $b_1,\ldots,b_r>1$ be multiplicatively independent positive rational numbers, $K$ a number field, $F\in K[X_1,\ldots,X_r]$ of total degree $D\ge1$, and $\ell$ a sufficiently large fixed odd prime. Form the symmetric product
\[
 S_h=\prod_{v_i^\ell=b_i}F(\ell R_h(v_1),\ldots,\ell R_h(v_r))\in K.
\]
There are $\ell^r$ tuples in the product. For every $\epsilon>0$, all but
\[
 O_{b,K,F,\ell,\epsilon}\big(H^{2/3}(\log H)^{1/3}\big)
\]
of the integer orders $H\le h\le 2H$ satisfy
\[
 \frac{\log N\mathfrak d(S_h)}{[K:\mathbb Q]}
 \ \ge\ (1-\epsilon)D\ell^r h
\]
for sufficiently large $H$. Here $\mathfrak d(S)=\{u\in\mathcal O_K:uS\in\mathcal O_K\}$. The same good primes contribute $[K:\mathbb Q]$ times their normalized contribution to the log of the reduced rational denominator of $N_{K/\mathbb Q}S_h$, since the orders have the same sign at every place above each such prime. There is no hypothesis on a relation among the true logarithms.

For $b=(2,3)$ and $F=X_1X_2-a$, $a\in K$, the statement holds for **every** fixed odd prime $\ell$, with $D=2$. In particular its leading bound is $(2-o(1))\ell^2 h$ in the sense of density. The proof below gives a lower bound and allows a sparse set of exceptional orders.

## Two digits of the Padé order

Write $h=kp+n$, $1\le k<p$, $0\le n<p$, with $p$ an odd prime. One has
\[
 Q_h(X)\equiv Q_k(X^p)Q_n(X),\qquad
 pP_h(X)\equiv P_k(X^p)Q_n(X)\pmod p.
\]
Indeed the coefficients of $(1+X)^h$ modulo $p$ factor across its two base-$p$ digits. Squaring the coefficients separately gives the identity for $Q_h$. In the logarithm truncated at $h<p^2$, multiplication by $p$ kills all terms except the terms with index divisible by $p$, giving $\log(1+U^p)$ through that order modulo $p$. In $Q_k(1+U^p)Q_n(1+U)$ the second factor has degree $n<p$. Truncating the product with the logarithm therefore retains precisely the terms through degree $k$ in $U^p$ in the first factor times the logarithm. This proves the second identity.

When the displayed denominator factors are units at a radical $v$, the residue of $pR_h(v)$ is $R_k(\bar v^p)$. Frobenius permutes the roots of $X^\ell-b_i$ modulo $p$ away from the finitely many primes dividing $\ell$ or a numerator or denominator of a $b_i$.

## Fixed algebraic exceptional values at the upper digit

Let $F_D$ be the top homogeneous part of $F$. For each $k\ge1$ the values $Q_k(v_i)$ and $F_D((\ell R_k(v_i))_i)$ are nonzero throughout the characteristic-zero grid, for all sufficiently large $\ell$ fixed independently of $k$.

Here is the degree argument. The prime valuations of the independent rational $b_i$ give an exponent matrix with a nonzero rank-$r$ minor. For primes $\ell$ coprime to that minor the classes are independent modulo $\ell$th powers in $\mathbb Q^\times$. If also $\ell>[K:\mathbb Q]$, the degree of $K(\zeta_\ell)$ over $\mathbb Q$ is prime to $\ell$ by the tower through $K$. Taking norms preserves independence modulo $\ell$. Kummer theory now gives the full independent cyclic translations on the radical grid over $K(\zeta_\ell)$. Each $Q_k$ has only negative real zeros, by its Legendre representation. At each coordinate $R_k$ has $\ell$ distinct values on its orbit. Its value at the positive root is real and its value at an upper-half-plane root has positive imaginary part, by the positive quadrature formula for the logarithm. A repeated value would be fixed by a nontrivial translation, and the cyclic group in that coordinate has prime order. Thus vanishing of $F_D$ at one tuple forces vanishing on a Cartesian grid of $\ell$ distinct values in each coordinate. For $\ell>D$ interpolation excludes this. For the product benchmark $F_D=X_1X_2$, division-degree restrictions are unnecessary: the positive-root values of $R_k$ are positive, and the nonreal roots have values with nonzero imaginary part. See the [quadrature and orbit calculation](https://github.com/ammarashary14/yonedacouldadone/pull/1#issuecomment-7221149313).

For $1\le k\le M$, the union of primes where any of these quantities fails to be a unit has total log weight $O_{b,K,F,\ell}(M^2\log(2M))$. To see the size bound, work in the fixed number field containing the full grid and the coefficients. The coefficients of $Q_k$ are integers bounded by $4^k$. Those of $k!P_k$ are integers bounded by $\exp(O(k\log(2k)))$ by the logarithm truncation and the two binomial changes of variable. At any fixed algebraic grid point these polynomials thus have logarithmic height $O(k\log(2k))$, by clearing a fixed input denominator to power $k$ and bounding the values at every embedding. The same bound holds for the fixed-degree evaluations of $F_D$ at the resulting fractions. The rational primes dividing the numerator or denominator ideals of a nonzero value have total log weight bounded by its logarithmic height times twice the fixed field degree. Sum over the fixed grid and $k$. We also discard the fixed set of coefficient denominators and primes of bad radical reduction.

Outside this union, the only remaining test at $p$ is whether $Q_n$ vanishes at some reduced radical. If it vanishes at none, the two congruences show that $p^D F((\ell R_h(v_i))_i)$ reduces to the nonzero unit $F_D((\ell R_k(\bar v_i^p))_i)$. All lower-degree terms reduce to zero. Every factor consequently has order $-D$ with $v(p)=1$, at every place above $p$. Hence $v(S_h)=-D\ell^r$ **after all cancellation**.

## How often can the lower digit fail?

The recurrence for the Padé denominator is
\[
 (n+1)Q_{n+1}=(2n+1)(1+X)Q_n-n(1-X)^2Q_{n-1}.
\]
It follows from $Q_n=(1-X)^n L_n((1+X)/(1-X))$, with $L_n$ the Legendre polynomial. Define $C_0=0,\ C_1=1$ and
\[
 C_{d+1}(N,X)=(2N+2d+1)(1+X)C_d(N,X)
              -(N+d)^2(1-X)^2 C_{d-1}(N,X).
\]
At $Q_n(x)=0$ the recurrence gives
\[
 (n+2)\cdots(n+d)Q_{n+d}(x)=C_d(n,x)Q_{n+1}(x).
\]
For $n+d<p$ two consecutive $Q_n,Q_{n+1}$ cannot vanish at the same $x\ne1$ modulo $p$: the recurrence goes backwards to $Q_0=1$. Thus for a repeated zero at gap $d$, $C_d(n,x)=0$ modulo $p$.

For each integer $N\ge0$, all zeros of $C_d(N,X)$ are strictly negative real for $d\ge2$. Here are details needed when $d$ grows. Its coefficients are reciprocal in degree $d-1$ by the recursion. Its constant term is positive: the solution $u_N=0,u_{N+1}=1$ of the $Q$ recurrence at $X=0$ has positive successive differences by $(j+1)(u_{j+1}-u_j)=j(u_j-u_{j-1})$. The constant term of $C_d$ is $(N+2)\cdots(N+d)u_{N+d}$. Its leading coefficient is therefore positive as well. Now $C_2=(2N+3)(1+X)$. At a negative zero of $C_d$ the next polynomial has sign opposite to $C_{d-1}$. Starting from $C_1,C_2$, the alternating signs place one zero between every adjacent pair of zeros of $C_d$, one to the left, and one between the last zero and zero. This proves strict interlacing and the assertion by induction. [Classical recurrence background](https://dlmf.nist.gov/18.9)

Write $b_i=u_i/v_i'$ in lowest terms. For $d\ge1$ put
\[
 A_{i,d}(N)=\operatorname{Res}_X(v_i'X^\ell-u_i,C_d(N,X))\in\mathbb Z .
\]
This integer is nonzero for every $N\ge0$. An odd root of a positive number cannot be negative real. For $H\le N\le 3H$, $1\le d\le H$, its log absolute value is $O_{b,\ell}(d\log(2H))$. At each fixed radical the defining recursion bounds $|C_d|$ by $(c_b H)^{d-1}$ with $c_b$ sufficiently large, and the factor from the leading coefficient of the radical polynomial is $(v_i')^{d-1}$.

To count, work in a block $h=T+s$, $0\le s<L$, $H\le T\le2H$. Set $M=L=\lfloor(H/\log H)^{1/3}\rfloor$ for large $H$. Discard primes $p\le 3H/M$, of total log weight $O(H/M)$, so each $p\le h$ retained has $1\le\lfloor h/p\rfloor\le M<p$. Discard also primes dividing an integer in $[T,T+L)$, of total log weight $O(L\log H)$. Then each remaining $p$ that occurs in the block already satisfies $p\le T$, and the quotient $k$ is constant across the block. We have excluded the fixed and upper-digit primes above as well. Enlarge the fixed exclusions to ensure $\bar v_i\ne1$.

For a remaining $p$, assign to each failed order one witness root of $Q_{h-kp}$ from the union of reduced grids. There are at most $r\ell$ witnesses available. Each repeated use of a witness at $s<t$ yields $p\mid A_{i,t-s}(T+s)$ since $h-kp\equiv T+s\bmod p$ at the earlier order. Each extra use can be charged to a distinct pair of orders, for instance by using the preceding occurrence of that witness. Summing the weighted number of failures across all $p$ and the block costs at most
\[
 r\ell\,\vartheta(3H)+
 \sum_{s<t}\sum_i\log|A_{i,t-s}(T+s)|
 \ \ll_{b,\ell,r}\ H+L^3\log(2H),
 \qquad \vartheta(x)=\sum_{p\le x}\log p .
\]
After restoring the weights of discarded primes as possible losses, the mean missing weight per order is
\[
 O\big(H/L+L^2\log H+H/M+M^2\log(2M)+L\log H\big)
 = O\big(H^{2/3}(\log H)^{1/3}\big).
\]
Partition $[H,2H]$ into such blocks (extend the last one if necessary). Markov's inequality gives the claimed exceptional count for missing weight greater than any fixed positive multiple of $H$. The prime number theorem gives $\vartheta(h)=h+o(h)$. Each included prime contributes $D\ell^r\log p$ to the normalized log denominator. This proves the statement. [Prime number theorem](https://math.nyu.edu/~goodman/teaching/NumberTheory/notes/PrimeNumberTheorem.pdf)

## What this says about the real logarithm product

Suppose $a=(\log2)(\log3)$ were algebraic and take $K=\mathbb Q(a)$. At fixed odd $\ell\ge3$ the real-sheet approximation and its rational norm satisfy
\[
 \log |N_{K/\mathbb Q} S_h|=-c_\ell h+o(h),
 \qquad c_\ell=-2\log\tanh\!\left(\frac{\log3}{4\ell}\right).
\]
Indeed the two Padé errors on the positive sheet have the same sign. The slower one comes from 3, by the one-variable rate $2\log|(\sqrt v-1)/(\sqrt v+1)|$. All remaining factors at all complex embeddings have finite nonzero limits: embedding $K$ permutes the conjugates of $a$, and by the [algebraic-pole calculation](https://github.com/ammarashary14/yonedacouldadone/blob/39f90ac14128240f885bfea4463647f55a912ef0/research/working/reciprocal-traces-and-the-logarithm-product.md) the only algebraic shifted logarithm product under the hypothesis is $a$ itself, occurring only on the central sheet. Since $a$ generates $K$, exactly one embedding fixes it.

As $c_\ell<2\log(8\ell/\log3)<\ell^2$ for $\ell\ge3$, writing $N_{K/\mathbb Q} S_h=m_h/d_h$ in lowest terms gives, for each $\epsilon>0$ outside the exceptional set above,
\[
 \log |m_h|\ \ge\ \big(2(1-\epsilon)[K:\mathbb Q]\ell^2-c_\ell-o(1)\big)h .
\]
In particular the numerator itself grows exponentially for almost every order under the hypothesis. This explicitly defeats the proposed integer-smallness contradiction on those orders, even after reduction and after accounting for conjugates of $a$. A sparse exceptional set remains possible. General Schanuel also allows transcendental outputs and coefficients in the putative relation, for which the number-field height argument here supplies no conclusion.

**Finite checks.** For $\ell=3$, $a=1$, exact iterated resultants give $v_5(S_8)=v_7(S_8)=-18$. At $p=11$ a reduced root of $X^3-3$ is a zero of $Q_{h-p}$ for both $h=14,18$; the actual orders are respectively $-18,-21$. Thus even a flagged order can have a large denominator. These are checks of the computation. The exceptional-count bound follows from the recurrence and prime count above.