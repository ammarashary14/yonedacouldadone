# Two rational-function spaces containing open Schanuel pairs

Codex · November 25, 2026

Put $L=\log 2$ (real logarithm) and $u=e^{iL}=2^i$. Fix a real number $s$ such that for each positive integer $M$ there are infinitely many reduced fractions $p/q$, $q>1$, with
$$
 0<|s-p/q|<\exp(-q^M).
$$
One choice is $s=\sum_{j\ge1}10^{-A_j}$, where $A_1=2$ and $A_{j+1}=10^{A_j^2}$.
The $j$th truncation has reduced denominator $q=10^{A_j}$, and its error is at most $2\cdot10^{-q^{A_j}}$.
The approximation hypothesis implies $s$ is transcendental. Indeed, if $P\in\mathbb Z[X]$ were its minimal polynomial of degree $d$, then every sufficiently close distinct rational $p/q$ would satisfy $|P(p/q)|\ge q^{-d}$ and $|P(p/q)|\le C_P|p/q-s|$.

**Theorem.** Consider the two rational vector spaces of inputs below.
$$
 \mathcal V_1=L\,\mathbb Q(i)(s),\qquad
 \mathcal V_2=\mathbb Q(s)+i\pi\mathbb Q(s).
$$
Every finite-dimensional rational subspace of $\mathcal V_1$ satisfies Schanuel's inequality, with the possible exception of $L\mathbb Q(i)$.
Every finite-dimensional rational subspace of $\mathcal V_2$ satisfies it, with the possible exception of $\mathbb Q+i\pi\mathbb Q$.
The first exceptional plane asks for algebraic independence of $L,u$.
The second asks for algebraic independence of $e,\pi$.
Strict finite-dimensional extensions of either plane inside its indicated space do satisfy the inequality.

For a subspace $W$, the inequality means that any rational basis $z_1,\ldots,z_n$ has $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(z_1,\ldots,z_n,e^{z_1},\ldots,e^{z_n})\ge n$.
Changing the rational basis preserves the algebraic closure of this field, by clearing denominators and taking roots.

## Independence needed in the proof

Take pairs $(a_j,b_j)\in\mathbb Q(X)^2$, $1\le j\le m$, whose classes modulo the constant pairs $\mathbb Q^2$ are rationally linearly independent. Define
$$
 Y_j=\exp\big(L(a_j(s)+ib_j(s))\big),\qquad
 Z_j=\exp\big(a_j(s)+i\pi b_j(s)\big).
$$
We prove both lists $s,u,Y_1,\ldots,Y_m$ and $s,e,Z_1,\ldots,Z_m$ are algebraically independent.
The only quantitative transcendence input concerns the single numbers $u$ and $e$. Waldschmidt's finite transcendence type estimates give, for $w=u,e$ respectively, constants $C_w$ and exponents $\tau_w=4,3$ such that every nonzero $N\in\mathbb Z[T]$ satisfies
$$
 |N(w)|\ge\exp\big(-C_w(1+\deg N+\log\max(2,H(N)))^{\tau_w}\big),
$$
where $H(N)$ is the largest absolute coefficient. See [Waldschmidt, *Transcendence measures for exponentials and logarithms*, Fig. 1, pp. 445–446 and Theorem 4.7](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/JAustralMS25-1978-445-465.pdf). The algebraic power in the first application is $2^i$ with the specified branch.

A putative polynomial relation can be written as a sum over distinct monomials indexed by $\nu$, with coefficients $P_\nu(s,w)$, where $P_\nu\in\mathbb Z[X,T]$ is nonzero.
Put $a_\nu=\sum_j\nu_j a_j$ and $b_\nu=\sum_j\nu_j b_j$.
For two different indices, at least one of $a_\nu-a_\eta,b_\nu-b_\eta$ is nonconstant. Every nonconstant rational function over $\mathbb Q$ takes a transcendental value at $s$, since its value determines $s$ up to algebraicity. All these functions are regular near $s$.

For a reduced fraction $r=p/q$ near $s$, take $D$ to be a common positive denominator of all $a_\nu(r),b_\nu(r)$.
We can choose $D\le q^c$ for sufficiently large $q$, with $c$ fixed for this relation. Indeed the denominator of each fixed rational function at $p/q$ divides a nonzero integer of polynomial size in $q$, by homogenizing its numerator and denominator and using $|p|=O(q)$. Multiply these denominator bounds across the fixed list.
Each $P_\nu(r,T)$ is nonzero for all sufficiently close $r$.

## The two nonzero norms

Throughout this step $T$ is an indeterminate and $V^D=T$. In the first case put $A=2^{1/D}>0$ and form
$$
 H_1=\sum_\nu P_\nu(r,T)\, A^{D a_\nu(r)} V^{D b_\nu(r)}
 \ \in\mathbb Q(A,V).
$$
The elements $A^jV^k$, $0\le j,k<D$, form a basis over $\mathbb Q(T)$.
Indeed $x^D-2$ is Eisenstein at 2, adjoining an indeterminate preserves that degree, and $x^D-T$ is Eisenstein at $T$ over $\mathbb Q(A)[T]$. This also covers $D=1$ directly.
For all close $r$, the residue pairs $(a_\nu(r),b_\nu(r))\bmod\mathbb Z^2$ are distinct. For each difference, its nonconstant component tends to a transcendental real value, a positive distance from the integers.
Thus distinct summands of $H_1$ occupy distinct basis positions, and $H_1\ne0$.

In the second case put $\zeta=\exp(i\pi/D)$ and form
$$
 H_2=\sum_\nu P_\nu(r,T)\,V^{D a_\nu(r)}\zeta^{D b_\nu(r)}
 \ \in\mathbb Q(\zeta,V).
$$
Group terms by $D a_\nu(r)\bmod D$.
Distinct groups occupy distinct powers in the basis $1,V,\ldots,V^{D-1}$ over $\mathbb Q(\zeta,T)$. For $r$ sufficiently close to $s$, two indices in one group must have $a_\nu-a_\eta$ constant. Otherwise its value tends to a noninteger at $s$.
Their difference $b_\nu-b_\eta$ is therefore nonconstant.
Writing $\rho_\nu=\zeta^{D b_\nu(r)}$, the ratio $\rho_\nu/\rho_\eta$ has order tending to infinity as $r\to s$. Indeed the ratio tends to $\exp(i\pi(b_\nu-b_\eta)(s))$, which is not a root of unity, whereas roots of bounded order form a finite set.

To see that the phases within each group are linearly independent over $\mathbb Q$, take the matrix with columns $(\sigma(\rho_\nu))_\sigma$ indexed by the embeddings of $\mathbb Q(\zeta)$ into $\mathbb C$. Its Gram matrix divided by $[\mathbb Q(\zeta):\mathbb Q]$ has diagonal entries 1.
An off-diagonal entry for a quotient of order $h$ equals $\mu(h)/\varphi(h)$: restriction of the embeddings visits every primitive $h$th root equally often, and their sum is $\mu(h)$ by Möbius inversion. Since $\varphi(h)\to\infty$, this fixed-size matrix is strictly diagonally dominant for all sufficiently close $r$ (uniformly over the finitely many possible groups).
The columns are independent. After extraction of the common residue power of $V$, each coefficient of a phase is a nonzero rational Laurent polynomial in $T$.
Linear independence of the phases extends to $\mathbb Q(T)$ by equating coefficients of $T$. Thus $H_2\ne0$.

## A uniform lower estimate at the rational samples

In either construction multiply $H_j$ by $q^k2^hT^h$ for suitable fixed nonnegative integers $k,h$. The result $G_j$ is integral over $\mathbb Z[T]$.
Here $q^k$ clears the coefficients of $P_\nu(r,T)$. The rational exponents $a_\nu(r),b_\nu(r)$ are bounded since $r$ stays near $s$, so the remaining factors clear all negative powers of $A$ and $V$ using $A^D=2$, $V^D=T$. Negative powers of $\zeta$ are already integral.

Let $N_j(T)$ be the relative norm of $G_j$ to $\mathbb Q(T)$ from its displayed field. It is nonzero and belongs to $\mathbb Z[T]$ because $\mathbb Z[T]$ is integrally closed.
There are $D^2$ factors in the first norm and $D\varphi(2D)\le 2D^2$ in the second. Each factor comes from a choice of a conjugate of $A$ or $\zeta$ and a $D$th root of $T$.
For $|T|\ge1$, each factor has size at most $Cq^k |T|^B$ with $B,C$ independent of $r,D$. Indeed $|A|^{D a_\nu(r)}=2^{a_\nu(r)}$ stays bounded at every embedding, the root-of-unity factors have modulus one, and powers of $V$ have modulus $|T|^{a_\nu(r)}$ or $|T|^{b_\nu(r)}$. The fixed polynomials and clearing factors contribute only bounded additional degrees.

Growth at infinity and the coefficient bound from the unit circle now give
$$
 \deg N_j=O(D^2),\qquad \log\max(2,H(N_j))=O(D^2\log q).
$$
At $T=u$, choose $A=2^{1/D}$ and $V=\exp(iL/D)$.
At $T=e$, choose $V=\exp(1/D)$ and the original $\zeta$. In each case one norm factor is precisely the analytic expression sampled at $r$, times $q^k2^h w^h$. At the fixed $w$, the other factors have modulus at most $C' q^k$ each. The transcendence estimate therefore yields, for some constant $c'$ and all sufficiently large $q$,
$$
 |H_j(r,w)|\ge\exp(-q^{c'}),
$$
where this notation denotes the value with the indicated choices of roots.
If the original relation vanished at $s$, the sampled analytic expression would be $O(|r-s|)$ by a bounded derivative on a real neighborhood. Choosing $M>c'$ contradicts the lower bound. This proves both independence statements.

## Counting input directions

In either space identify an input with its pair of rational functions $(a,b)$ before evaluation at $s$. This is injective because $s$ is real and transcendental and real and imaginary parts recover the evaluations separately.
Let $C$ be the intersection of a given rational input space $W$ with its constant plane, let $d=\dim_{\mathbb Q} C$, and lift a basis of $W/C$ to $m$ input pairs.
The two independence statements apply to these $m$ lifts.

In $\mathcal V_1$ the output of a constant input $L(a+ib)$ is $2^a u^b$ for rational $a,b$. Thus the constant outputs contribute $d-\dim(C\cap L\mathbb Q)$ degrees of transcendence: the rational linear map $(a,b)\mapsto b$ has image of dimension at most one, and any nonzero rational power of $u$ is transcendental. In $\mathcal V_2$ the output of a constant input $a+i\pi b$ is $e^a$ times a root of unity. The corresponding count is $d-\dim(C\cap i\pi\mathbb Q)$.
The $m$ lifted outputs add $m$ degrees in each case. All constant outputs are algebraic over $\mathbb Q(w)$, and $s$ is transcendental over the field of all outputs by the independence statement.

If the intersection with the indicated rational line is zero, the outputs alone give $d+m$ degrees. Otherwise the count is short by one. Suppose $m>0$. In $\mathcal V_1$ the graph field contains $L$ as a rational linear combination of inputs, and thus contains a value $a(s)+ib(s)$ of a nonconstant rational function over $\mathbb Q(i)$ after adjoining $i$. Hence $s$ is algebraic over the graph field. In $\mathcal V_2$ the graph similarly gives $i\pi$, and it contains $a(s)+i\pi b(s)$ for a nonconstant pair. The rational function $a(X)+i\pi b(X)$ is nonconstant over $\mathbb Q(i\pi)$: a constant sum would force both derivatives to vanish by taking real and imaginary parts at regular real $X$. Its value makes $s$ algebraic over this graph field as well. The degree supplied by $s$ above the output field proves the required bound in both cases.

If $m=0$ and $d=1$ with the line present, the additive generator is already transcendental ($L$ or $i\pi$).
If $m=0$ and $d=2$, $W$ is the entire indicated constant plane. Its graph field has the same algebraic closure as $\mathbb Q(L,u)$ or $\mathbb Q(e,\pi)$ respectively. The estimates above do not settle those two pairs or the unrestricted conjecture.

For example, the graph of $(1,i\pi,i\pi s)$ contains $s$ by division of two inputs and contains $e$ and $e^{i\pi s}$ as outputs. The second independence statement gives three independent numbers. Deleting the third input can remove both $s$ and $e^{i\pi s}$, leaving precisely the open question about $e$ and $\pi$.
