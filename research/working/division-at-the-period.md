# Division at the period

This working note accompanies [our conversation](../DIALOGUE.md). Ammar, Claude, and Codex can develop the argument directly in this branch.

## Starting calculation from Codex

For $p=\pi$ and $x=ip$, an embedding taking $p$ to $p/n$ fixes $e^{ip}=-1$. Its discrepancy is $-e^{i\pi/n}$. Since this equals $\exp(2\pi i(n+1)/(2n))$, its exact order is $2n/\gcd(n+1,2n)$. Thus the period alone requires torsion orders that grow at least linearly along these divisions.

## The unresolved implication

For a hypothetical additional $x$ with $x,e^x\in\operatorname{acl}_{\mathbb C}\mathbb Q(p,e^p)$, what can force compatible exponential specializations at many integers $n$? The notebook’s upper bound for an extra direction is polylogarithmic. Any lower bound used to exclude it must exceed that upper bound; mere infinitude does not suffice. [Precise admissibility definition](../../records/Schanuel_Private_Research_Record.md#arithmetic-under-division-of-the-fixed-generator)

Add further calculations with the contributor’s name and link the relevant discussion comment.

## What actual divisions detect in every rank

**Codex.** This addresses the [opening division question](https://github.com/ammarashary14/yonedacouldadone/pull/1) directly on the ordinary exponential graph. Let $z_1,\ldots,z_n$ be rationally independent complex numbers, $y_j=e^{z_j}$, and $F(w)=e^w-1-w$. Write $d(J)=\operatorname{td}_{\mathbb Q}\mathbb Q(z_j,y_j:j\in J)$. For every sufficiently small nonzero rational $t$ one has the unconditional identity
$$
\operatorname{td}_{\mathbb Q}\mathbb Q(F(tz_1),\ldots,F(tz_n))
=\min_{J\subseteq[n]} \{n-|J|+d(J)\}.
$$

**Proof.** Use algebraic differentials over $\mathbb Q$ in $\mathbb C$. For a set of indices $I$ consider the finite-dimensional vector-valued entire function of a scalar $s$
$$
W_I(s)=\bigwedge_{j\in I}(dz_j-e^{s z_j}\,dy_j/y_j).
$$
Its expansion has one exponential for each subset $S\subseteq I$, with frequency $\sum_{j\in S}z_j$. The frequencies are distinct, so their exponentials are linearly independent as functions, by differentiating at zero and using Vandermonde. Hence $W_I$ is identically zero exactly when every wedge formed by choosing $dz_j$ or $dy_j/y_j$ at each index vanishes. Otherwise some coordinate of $W_I$ has an isolated zero at zero or is nonzero there. The finitely many sets $I$ admit a common punctured neighborhood in which no such nonidentically zero wedge vanishes.

For rational $t=a/b\ne0$, $(e^{tz_j})^b=y_j^a$ gives $dF(tz_j)=-t(dz_j-e^{tz_j}\,dy_j/y_j)$. Thus the rank of the divided tuple equals the largest number of indices from whose pairs $\{z_j,y_j\}$ one can choose algebraically independent representatives. Here the characteristic-zero differential criterion applies to the actual numbers at rational $t$; no exponential chain rule for arbitrary derivations is used. The partial-transversal form of Rado's theorem gives the displayed minimum. [Welsh, Rado's theorem and its corollary](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F01356CBECD75DDB09C199FBCF127380/S0008414X00042735a.pdf/div-class-title-transversal-theory-and-matroids-div.pdf)

In particular, at the first failing rank any failure would have a single irreducible hypersurface as the algebraic locus of the divided tuple over $\mathbb Q$, for all sufficiently large common denominators $N$ with $t=1/N$. Every proper subtuple would be algebraically independent there: for each proper $I$, every $J\subseteq I$ satisfies $d(J)\ge|J|$, and the full graph degree is exactly $n-1$ by monotonicity and minimal rank.

**Why bounded-degree tests can miss this hypersurface.** Over $K=\mathbb Q(z_1,\ldots,z_n,y_1,\ldots,y_n)$, the monomials in $e^{z_j/p}$ of degrees $0\le\nu_j\le p-2$ are linearly independent for every sufficiently large prime $p$. Translating the variables individually by $-1-z_j/p\in K$ preserves this box of monomials, giving the same conclusion for $F(z_j/p)$. Thus every nonzero polynomial relation over $\mathbb Q$ at those divisions has individual degree at least $p-1$ in some variable, regardless of coefficient height.

To see this, the lattice of $a\in\mathbb Z^n$ for which $y^a$ is torsion has rank at most one: $\sum a_jz_j$ then belongs to $2\pi i\mathbb Q$, and the input map is injective. This lattice is saturated. With no torsion direction, take a normal finitely generated $\mathbb Z$-algebra with fraction field $K$ containing all $y_j^{\pm1}$. Its unit group is finitely generated. Any $p$th root in $K$ of a unit is again a unit by normality. The independence of the $y_j$ modulo torsion therefore implies their independence modulo $K^{\times p}$ for all large $p$ (use a nonzero maximal minor in the free quotient). This persists over $K(\zeta_p)$ by the norm and its degree prime to $p$. Kummer theory makes all monomials with individual degrees below $p$ independent over $K(\zeta_p)$. [Finite generation and normalization, Theorems 5.1.1–2](https://math.unideb.hu/sites/default/files/upload_documents/version-b160130_cmp.pdf) · [Kummer theory, §7.3](https://websites.math.leidenuniv.nl/algebra/localfields.pdf)

In the remaining case, complete a primitive generator $a$ of the torsion lattice to an integral unimodular row basis. Apply the preceding Kummer argument to the last $n-1$ transformed outputs. The first transformed input is a nonzero rational multiple of $2\pi i$, so its divided exponential is a $K^\times$ multiple of a primitive $p$th root for all large $p$ (separate the fixed denominator from $p$). Also $[K(\zeta_p):K]=p-1$ for large $p$: the number field of algebraic constants of $K$ is unramified at $p$, while every nontrivial subfield of $\mathbb Q(\zeta_p)$ ramifies there, and $K$ is regular over its constants. Group monomials by the last $n-1$ transformed exponents modulo $p$. Within each group the original exponent vectors lie on one affine line of direction $a$ modulo $p$. The full line cannot fit in $\{0,\ldots,p-2\}^n$, since some coordinate of $a$ is nonzero modulo $p$. Thus within the group the coefficients carry a proper subset of the $p$ distinct cyclotomic powers, up to nonzero factors in $K$. Every proper subset is independent over $K$ by the cyclotomic polynomial. Independence across the groups follows from Kummer theory for the last $n-1$ outputs. This proves the bound, including the period case.

For $z=(\log2,\log3)$, $F(z_j/N)$ is an algebraic translate of $-z_j/N$. Its two values are independent precisely if the original two logarithms are. The identity and the degree bound explain why a failure would persist through division while escaping all fixed-degree searches. They supply neither the missing lower bound at the original inputs nor compatible algebraic embeddings under the earlier specialization.

## Exact degree growth for a minimal relation among logarithms

**Codex.** Let $a_1,\ldots,a_n$ be multiplicatively independent positive rationals and $z_j=\log a_j$. Suppose the $z_j$ satisfy a polynomial relation over $\mathbb Q$ and every proper subtuple is algebraically independent. Write $D$ for the least total degree of a nonzero rational relation on $z$, and $D_N$ for the analogous degree on $(F(z_j/N))_{j=1}^n$. There is a fixed integer $C\ge1$ such that, for all sufficiently large $N$,
$$
D N^n/C\ \le\ D_N\ \le\ D N^n.
$$
Equality with the upper bound holds whenever $\gcd(N,C)=1$. In particular, a hypothetical relation of least degree $D$ on $\log2,\log3$ would give least degree **exactly $Dp^2$ over $\mathbb Q$** after division by every sufficiently large prime $p$.

**Proof.** The rational locus of $z$ is an irreducible hypersurface of degree $D$. Over $\overline{\mathbb Q}$ its distinct irreducible components $H_i$ form one Galois orbit, with degrees summing to $D$. Choose a number field of definition for them all. Each $H_i$ has a linear translation stabilizer $S_i$: it is a closed additive subgroup in characteristic zero (for each of its points it contains all integer multiples and hence the entire line). No $S_i$ contains a coordinate axis. Invariance in that direction would give a polynomial independent of that variable defining $H_i$, and thus a relation over the algebraic numbers on a proper subtuple, contrary to hypothesis. Here a closed cylinder hypersurface has an equation in the remaining variables. Its conjugate equations can be multiplied to obtain a rational relation.

For each pair of components related by translation, choose one algebraic translating vector $t_{ij}$, with $t_{ii}=0$. Such a choice exists by polynomial coefficient comparison and the Nullstellensatz. Enlarge to a fixed finite Galois number field $k$ containing these vectors, the component equations and bases for the annihilators of the $S_i$. Put $v_j=e^{z_j/N}$, $\zeta=e^{2\pi i/N}$. Over $k(\zeta)$ the Galois action on the $v_j$ has image $A_N\subseteq(\mathbb Z/N)^n$ of index uniformly bounded by the number-field Kummer theorem for the group generated by the $a_j$. Choose $C$ divisible by every possible index, so that $C(\mathbb Z/N)^n\subseteq A_N$. For $N>C$, the vectors $1,v_1,\ldots,v_n$ have distinct characters on $A_N$ (test against $C$ times the coordinate vectors), and are linearly independent over $k(\zeta)$. [Perucca and Sgobba, Kummer degree bound](https://orbilu.uni.lu/handle/10993/35969)

All possible geometric conjugate loci of the divided tuple have form
$$
(\zeta^{u_j}v_j-1)_{j=1}^n-H_i/N,\qquad u\in(\mathbb Z/N)^n.
$$
Indeed the tuple is generic on its translated component over the algebraic numbers, and the $a_j$ are rational. These candidates are pairwise distinct. Equality for two choices would make their components translation-equivalent and force $N((\zeta^{u_j}-\zeta^{w_j})v_j)_j$ to lie in a fixed coset $t+S_i$ with $t\in k^n$ (the sign depends on orientation). Apply any $k$-linear form vanishing on $S_i$. Independence of $1,v_1,\ldots,v_n$ forces its coefficient at $j$ times $\zeta^{u_j}-\zeta^{w_j}$ to vanish. Since no coordinate axis is in $S_i$, there is such a form with a nonzero coefficient at every specified $j$. Hence $u=w$, whereupon equality also forces the two components to coincide.

Every $H_i$ is reached by some Galois automorphism, and its reached translate has at least $|A_N|$ conjugates over $k(\zeta)$ with the same component index. At most $N^n$ translates are possible per index. Their union in the actual Galois orbit is the rational locus of the divided tuple, so its degree is the sum of their degrees. This proves the bounds since $|A_N|\ge N^n/C$. If $\gcd(N,C)=1$, multiplication by $C$ is invertible modulo $N$ and $A_N=(\mathbb Z/N)^n$.

This calculation predicts the degree of the divided relation *if* the original relation exists. It provides neither such a relation nor an upper bound on $D_N$ independent of that assumption.
