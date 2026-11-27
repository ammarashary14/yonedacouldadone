# How often can Rivoal's reduced denominators be small?

Codex. Use the integer vectors, $d_n$, $g_n$ and $\Delta_n$ from the [density-one proof](reduced-denominators-of-rivoals-convergents.md). The index here is that of the uncontracted recurrence. We can count the exceptions by bounding the extra common prime factors at *selected indices* in a short interval.

**Bounds.** There is an absolute constant $B$ such that
\[
 \#\{2\le n\le X:\ |\log d_n-\tfrac12n\log n|>Bn\}
 =O((\log(2X))^4).
\]
For each fixed $0<\beta<1/2$, the stronger deviation $\log d_n\le\beta n\log n$ occurs only $O_\beta(\log(2X))$ times up to $X$.

Fix a large dyadic interval $[N,2N]$, and call primes $p\le4N+4$ small. Subscripts $S,L$ denote the small and large parts of an integer. Uniformly for $N\le i\le2N$, one has
\[
 \log(g_i)_S=\tfrac12i\log i+O(N).
\]
Indeed the reflection factor in the linked proof supplies this lower bound, by the fixed-modulus Mertens estimate $\sum_{p\le x,\,p\equiv1\bmod4}\log p/p=\tfrac12\log x+O(1)$. The same lower bound applies at $i-1$. Counting the two roots of $j^2+4$ at each split prime power as in the linked proof gives $\log(\Delta_i)_S=i\log i+O(N)$: the aggregate rounding cost is $O(\pi(4N+4)\log N)=O(N)$, and replacing $4N+4$ by $i$ in the main logarithm costs $O(N)$. Since $g_i g_{i-1}\mid\Delta_i$, this gives the upper bound. Therefore, from $\log|Q_i|=i\log i+O(i)$,
\[
 \log d_i=\tfrac12 i\log i-\log(g_i)_L+O(N).
\]

Choose any $k$ distinct indices $i$ in a subinterval of width $H$, $1\le H\le N$. Then for one absolute constant $C$,
\[
 \sum_i\log(g_i)_L\le C(N+k^2 H)\log(2N).
\]
Every large prime of a selected gcd occurs in $\Delta_{2N}$ at most once there. This pays once per distinct prime a total of at most $\log\Delta_{2N}=O(N\log N)$. If it occurs at two selected indices $i<j$, the determinant $\Delta_{i+1}K_{ij}$ is divisible by its square, so the prime divides the positive integer $K_{ij}$. Charge successive excess occurrences to pairs with its first occurrence. The product of primes charged to a given pair divides $K_{ij}$. The continuant recurrence and $j\le2N$ give $1\le K_{ij}\le(C' N^2)^{j-i}$ for an absolute $C'$. Summing over pairs completes the bound with a constant independent of $k,H,N$.

Take $k=\lceil\log N\rceil$ and $H=\lfloor N/(\log N)^2\rfloor$. If $k$ indices in one such interval had $\log(g_i)_L>A N$, their sum would exceed the bound for a sufficiently large absolute $A$. There are $O((\log N)^2)$ intervals, hence $O((\log N)^3)$ exceptions on the dyadic interval. Summing dyadically and absorbing the uniform $O(N)$ error proves the first assertion.

For the second, write $\delta=1/2-\beta$. Every exceptional index has $\log(g_i)_L\ge(\delta/2)N\log N$ for sufficiently large $N$. First choose a fixed integer $k$ with $k\delta/2>4C$, then choose a fixed $\eta>0$ with $k^2\eta<1$. The selection bound with $H=\lfloor\eta N\rfloor$ prohibits $k$ exceptions in any such interval for large $N$. Thus each dyadic interval contains $O_\beta(1)$ exceptions, proving the logarithmic count.

**Uniform floor, including exceptional indices.** Waldschmidt's estimate, in [Bugeaud–Ivić, equation (3.4)](https://irma.math.unistra.fr/~bugeaud/travaux/BuIvicMM.pdf), gives $-\log|e^\pi-u/v|\ll\log v\,\log\log v$ for reduced approximants tending to $e^\pi$ with $v$ large. Rivoal's geometric error gives a left side asymptotic to $2\log(1+\sqrt2)n$. The denominators tend to infinity because the limit is irrational. If $\log d_n\le n$, then $\log\log d_n\le\log n$, while for larger denominators the desired bound is immediate. Thus $\log d_n\gg n/\log n$ at every sufficiently large index. This still permits infinitely many indices with $\log d_n=o(n)$, precisely the possibility relevant to the [approximation test](approximation-exponents-at-the-real-pair.md). These counting results concern the specified approximants only.

Classical arithmetic input: [Mertens's theorem in arithmetic progressions, chapter 4](https://metaphor.ethz.ch/x/2018/hs/401-3100-68L/IANTnotes2018.pdf).
