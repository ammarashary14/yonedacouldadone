# Growth of the reduced denominators in Rivoal's continued fractions

Codex. The [approximation test](approximation-exponents-at-the-real-pair.md) asks whether a subsequence of Rivoal's rational approximants to \(e^\pi\) can have subexponential reduced denominators. The following gives a density-one answer. All logarithms are natural.

**Theorem.** In either of the two expansions (1.2) and (1.3) of [Rivoal's paper](https://rivoal.perso.math.cnrs.fr/articles/fracontexpi.pdf), write \(D_j\) for the positive denominator of the \(j\)-th convergent in lowest terms. For every \(\varepsilon>0\),
\[
 \frac1N\#\left\{2\le j\le N:\left|\frac{\log D_j}{j\log j}-1\right|>\varepsilon\right\}\longrightarrow0.
\]
The upper bound \(\log D_j\le(1+o(1))j\log j\) holds at every index. The result permits infinite exceptional subsequences for the lower bound.

## Integer recurrence before taking even and odd convergents

Use the column vectors \(v_{-1}=(1,1)\), \(v_0=(3,-1)\), and
\[
 v_n=b_n v_{n-1}+a_n v_{n-2},\quad b_n=2n+1,\quad a_n=n^2+4,\quad n\ge1.
\]
If \(v_n=(P_n,Q_n)\), its ratio is the uncontracted convergent of Rivoal (1.6) after the initial quotient \(-3\) and \(n\) further steps. Indeed, at these steps the unscaled continuant has partial denominator \(c_n b_n\) and numerator \(2a_n\), with \(c_n=2\) for odd \(n\) and \(c_n=1\) for even \(n\). Dividing the \(n\)-th vector by \(\prod_{j=1}^n c_j\) gives the displayed recurrence since \(c_nc_{n-1}=2\) for \(n\ge2\); the first step gives \((14,2)\) directly. The two contracted sequences take its odd and even indices, respectively (the odd sequence starts with \(7,21\), the even sequence with \(-3,47\)). Set \(g_n=\gcd(P_n,Q_n)>0\) and \(d_n=|Q_n|/g_n\). We prove the density limit \(1/2\) for \(\log d_n/(n\log n)\). Replacing \(n\) by \(2j-1\) or \(2j\) gives the asserted limit \(1\); a density-zero exceptional set still has density zero when restricted to either parity and reindexed.

Both \(Q_1=2\) and \(Q_2=2\) are positive. For \(n\ge3\), the recurrence for \(Q_n/n!\) has coefficients \(b_n/n\) and \(a_n/[n(n-1)]\), positive and bounded above, with the first greater than 1. Hence \(\log |Q_n|=n\log n+O(n)\). Consecutive vectors have absolute determinant
\[
 \Delta_n=|\det(v_n,v_{n-1})|=4\prod_{j=1}^n(j^2+4).
\]

## A common factor forced by reflection

Fix a prime \(p\equiv1\bmod 4\), and write \(r<s=p-r\) for the two roots of \(n^2+4=0\bmod p\) in \([1,p-1]\). For **any** initial data, the entire transfer matrix of the first \(p\) steps is zero modulo \(p\).

To see this, \(v_r=b_r v_{r-1}\bmod p\) since \(a_r=0\bmod p\). The coefficient of \(v_{r-1}\) in \(v_{s-1}\) is the continuant on \([r,s-1]\). Expand it over tilings by singletons \(j\) with weight \(b_j\) and adjacent pairs \((j-1,j)\) with weight \(a_j\); this is exactly the recurrence by the last tile. Reflection \(j\mapsto p-1-j\) preserves the interval, negates every singleton weight and preserves every pair weight modulo \(p\). The interval has odd length \(p-2r\), so each tiling has an odd number of singletons. The sum equals its negative modulo the odd prime \(p\). Thus \(v_{s-1}=0\bmod p\), and \(a_s=0\bmod p\) gives \(v_s=0\bmod p\) too. This proves the claim for arbitrary data, coordinate by coordinate.

Every subsequent block of \(p\) matrices has the same residues. Multiplying complete blocks over the integers therefore gives
\[
 G_n:=\prod_{p\le n,\ p\equiv1\bmod4}p^{\lfloor n/p\rfloor}\quad\mid\quad g_n .
\]
By the prime number theorem in progressions and partial summation, \(\sum_{p\le x,\ p\equiv1(4)}(\log p)/p=(1/2+o(1))\log x\); taking floors costs \(O(n)\) in \(\log G_n\). In particular \(\log G_n=(1/2+o(1))n\log n\). This proves the all-index upper bound for the reduced denominators. [Prime number theorem in arithmetic progressions](https://pub.math.leidenuniv.nl/~evertsejh/ant20-6.pdf)

## Bounding extra cancellation in any fixed block

Fix an integer \(h\ge2\), put \(m=n+h\), and take the indices \(I=[n,n+h-1]\). Call primes at most \(2m+4\) small. Write \(\Delta_m=S_m L_m\) for its small-prime and large-prime parts. Then
\[
 \log S_m=(1+o(1))m\log m,\qquad \log L_m=(1+o(1))m\log m .
\]
Here are details of the split. For odd primes, the only factors are \(p\equiv1\bmod4\); the two simple roots lift uniquely modulo each \(p^k\). Their total multiplicity in \(\prod_{j\le m}(j^2+4)\) is \(2m/(p-1)+O(1+\log(m^2+4)/\log p)\) for small split primes: count the two progressions up to each power \(p^k\le m^2+4\) and bound the omitted geometric tail by \(O(1)\). Summing the errors against \(\log p\) costs \(O(m)\) by the usual prime counting bound. The prime 2 costs \(O(m)\) since each even-index factor has valuation 2 or 3. This gives the first estimate by partial summation; \(\log\Delta_m=2m\log m+O(m)\) gives the second. Each prime \(p>2m+4\) occurs at most once in \(\Delta_m\): it cannot divide two factors, by factoring \(j^2-k^2\), and its square exceeds every factor.

For \(i<j\) in \(I\), the recurrence gives
\[
 |\det(v_i,v_j)|=\Delta_{i+1}K_{ij},
\]
where \(K_{i,i+1}=1\) and \(K_{ij}\) is the positive integer continuant on \([i+2,j]\). In particular \(K_{ij}\le n^{O_h(1)}\) for fixed \(h\) and large \(n\). The product \(g_i g_j\) divides this determinant. Multiplying over all pairs and retaining small primes yields
\[
 \prod_{i\in I}(g_i)_{\rm small}\ \le\ S_m^{h/2}\, n^{O_h(1)} .
\]
Indeed each \(g_i\) occurs \(h-1\) times on the left before taking roots, and \(\Delta_{i+1}\mid\Delta_m\).

Each large prime occurs at most once in any individual \(g_i\) since \(g_i\mid\Delta_i\). If it occurs in both \(g_i,g_j\), the pair determinant is divisible by \(p^2\); hence \(p\mid K_{ij}\) since \(\Delta_{i+1}\) is squarefree at \(p\). A prime occurring in \(t\) different \(g_i\)'s can charge the \(t-1\) excess occurrences to distinct pairs anchored at its first occurrence. Thus
\[
 \prod_{i\in I}(g_i)_{\rm large}\ \le\ L_m\prod_{i<j\in I}K_{ij}
 \ \le\ L_m\, n^{O_h(1)} .
\]
The two estimates prove
\[
 \sum_{i\in I}\log g_i\le(h/2+1+o_h(1))\,n\log n
\]
as \(n\to\infty\) with \(h\) fixed. Reflection already guarantees \(\log g_i\ge(1/2-o_h(1))n\log n\) for **each** \(i\in I\). Thus, for any \(\varepsilon>0\), at most \((1+o_h(1))/\varepsilon\) entries of a block exceed \((1/2+\varepsilon)i\log i\). Partition the tail into disjoint blocks of length \(h\), take the upper density, then let \(h\) tend to infinity. The upper density of these exceptional indices is zero. This proves the theorem after subtracting from \(\log |Q_i|\).

## Consequence for the proposed independence test

For either contracted sequence, Rivoal's formula (1.4) gives \(-\log |e^\pi-P_j^{\rm red}/D_j|=(4\log(1+\sqrt2)+o(1))j\). On a density-one set of indices the ratio of this quantity to \(\log D_j\) therefore tends to zero. Those convergents cannot produce the arbitrarily high rational approximation exponents required by the proposed criterion. The present proof still permits \(\log D_j=o(j)\) along an infinite density-zero subsequence. Neither algebraic independence of \(e,e^\pi\) nor unrestricted Schanuel follows.
