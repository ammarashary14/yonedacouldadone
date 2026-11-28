# Quantitative obstruction for strong-six-exponential tables

Let $k=\overline{\mathbf Q}$, let $\mathcal L=\{z\in\mathbf C:e^z\in k^\times\}$, and put $E=k+k\mathcal L$, where $k\mathcal L$ denotes the linear span. For a finite-dimensional rational vector space $T\subset\mathbf C$ define
$$
d(T)=\dim_{\mathbf Q}T-\dim_k\langle T\rangle_k.
$$
This is the dimension of the kernel of the evaluation map $k\otimes_{\mathbf Q} T\to\mathbf C$. It is monotone under inclusion, by tensoring vector spaces over a field.

**Proposition.** Suppose $U,V$ are rational vector spaces of dimensions $2,n$ respectively, $n\ge3$, and $T=\langle uv:u\in U,v\in V\rangle_{\mathbf Q}\subset E$. Then $d(T)\ge\lceil n/2\rceil$. If $U$ has two $k$-linearly independent elements, then $d(T)\ge\lceil3n/2\rceil-3$. The general lower bound is sharp for each $n$.

**Independent rows.** Choose a basis $u_1,u_2$ and write $x=u_2/u_1$, $B=\langle V\rangle_k$, and $s=\dim_k B$. Here $x$ is transcendental over $k$. Roy's strong six exponentials theorem says that the product of two $k$-linearly independent rows and three $k$-linearly independent columns cannot be contained in $E$. Thus $s\le2$. Scaling by $u_1^{-1}$ preserves both dimensions. Set
$$
c=\dim_{\mathbf Q}(V\cap xV),\qquad t=\dim_k(B\cap xB).
$$
The dimensions of the two sums $V+xV$ and $B+xB$ give $d(T)=2n-c-2s+t$. We have $t<s$ since $B=xB$ would imply $b,xb,x^2b,\ldots\in B$ for any nonzero $b\in B$, impossible by transcendence. If $t=0$, then $c=0$ and $d(T)=2n-2s\ge2n-4\ge\lceil3n/2\rceil-3$ for $n\ge3$. The remaining possibility is $s=2$, $t=1$. Put $\ell=B\cap xB$. The lines $\ell$ and $x^{-1}\ell$ in $B$ are distinct since $x$ is transcendental. The rational spaces $V\cap xV$ and $x^{-1}(V\cap xV)$ lie in $V$ on these respective lines and have dimension $c$ each. Thus $2c\le n$ and $d(T)\ge2n-\lfloor n/2\rfloor-3=\lceil3n/2\rceil-3$. In this last case any nonzero $a\in x^{-1}\ell$ satisfies $B=a\langle1,x\rangle_k$, and the $k$-span of the table is $u_1a\langle1,x,x^2\rangle_k$.

**Dependent rows.** Write $U=u_1(\mathbf Q+\mathbf Q\beta)$ with $\beta\in k\setminus\mathbf Q$, and keep $s=\dim_k\langle V\rangle_k$. Then $\dim_k\langle T\rangle_k=s$. Put $q=\dim_{\mathbf Q}T$. We have $q\ge n$ by using the first row. Taking $s$ linearly independent columns over $k$, the corresponding $2s$ products with $u_1,u_1\beta$ are independent over $\mathbf Q$, so $q\ge2s$. Therefore $d(T)\ge\max(n-s,s)\ge\lceil n/2\rceil$.

**Sharpness.** Let $s=\lceil n/2\rceil$. Fix $s$ distinct rational primes and take their real logarithms $P_j$. These logarithms are rationally independent by unique factorization and are $k$-linearly independent by Baker's theorem. Let $U=\mathbf Q(i)$ and take any rational $n$-dimensional subspace $V\subset\sum_j\mathbf Q(i)P_j$ containing all $P_j$. The entry span is exactly $\sum_j\mathbf Q(i)P_j$, which is contained in $E$ and has defect $2s-s=s$.

**Application.** The space $S=\mathcal L+\mathbf Q+\mathbf Q\pi$ has defect exactly one. Indeed $P=i\pi$ belongs to $\mathcal L$. Extend $P$ to a rational basis of $\mathcal L$. Baker's inhomogeneous independence theorem says this basis together with $1$ is linearly independent over $k$. The additional rational generator $\pi=-iP$ introduces one independent $k$-relation. It does add rational dimension because $i$ is irrational. In particular no rationally independent $2$-by-$3$ table can have all entries in $S$. Writing $\Gamma=k^\times\exp(\mathbf Q+\mathbf Q\pi)$, one has $\exp^{-1}(\Gamma)=S$ by the definition of $\mathcal L$. The assertion concerns possible inputs of the table method for this generated subgroup. It imposes no algebraic-independence conclusion on $e,\pi,e^\pi$.

**Source.** Michel Waldschmidt, *From highly composite numbers to transcendental number theory*, printed p. 5, strong six exponentials theorem of Damien Roy. https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LegacyRamanujan2013Text.pdf#page=5
