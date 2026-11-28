# Which subspaces can violate Schanuel in a sum of independent curve fields?

Private research note. Let $k=\overline{\mathbb Q}$ and use the ordinary complex exponential. For a finite-dimensional rational input space $U\subseteq\mathbb C$, set $G(U)=\operatorname{acl}_{\mathbb C} k(U,e^U)$, where rational powers do not affect algebraic closure. Let $V_i$ be nonzero finite rational spaces, $1\le i\le m$, such that each $G(V_i)$ has transcendence degree one and their compositum has transcendence degree $m$. Put $V=\bigoplus_i V_i$, $V_I=\bigoplus_{i\in I}V_i$. Directness follows in fact from the field independence: an element common to one summand and the sum of the others and its exponential would both belong to $k$, which forces the element to be zero.

**Theorem.** For $W\subseteq V$ of rational dimension $r$,
\[
 \operatorname{trdeg}_k G(W)\ \ge\
 \min_{I\subseteq[m]}\bigl\{|I|+r-\dim_{\mathbb Q}(W\cap V_I)\bigr\}.
\]
Every rational subspace of $W$ satisfies Schanuel's inequality if and only if
\[
 \dim_{\mathbb Q}(W\cap V_I)\le |I|
 \qquad (I\subseteq[m]).
\]

**Proof.** Choose a basis $w_j=\sum_i a_{ij}$ of $W$ with $a_{ij}\in V_i$, and write $b_{ij}=e^{a_{ij}}$. Ignore any identically zero row of $a_{ij}$ until the final dimension formula. The finitely generated field $F_i=k(a_{ij},b_{ij}:1\le j\le r)$ is then a function field of one variable over $k$. Indeed it lies in $G(V_i)$ and the graph of a nonzero element has degree at least one by Hermite–Lindemann. Distinct fields $F_i$ remain mutually independent.

For each nonzero row choose a nonzero $k$-derivation $\partial_i$ on $F_i$. Form
\[
 v_i=\bigl(\partial_i a_{ij}+\partial_i b_{ij}/b_{ij}\bigr)_{j=1}^r\in F_i^r.
\]
Let $S_i$ be the smallest $k$-vector subspace of $k^r$ whose scalar extension contains this row, or zero for an ignored row. Its annihilator consists of those $c\in k^r$ with $c\cdot v_i=0$. We claim $S_i$ is the scalar extension of the rational row space of the coordinate matrix of the map $\phi_i:\mathbb Q^r\to V_i$ taking $(q_j)$ to $\sum_j q_j a_{ij}$.

To verify the claim, suppose $c\cdot v_i=0$. Since $\Omega_{F_i/k}$ is one-dimensional, $df=-\sum_j c_j d\log b_{ij}$ for $f=\sum_j c_j a_{ij}$. On a smooth complete model the right hand side has at most simple poles. Any pole of a nonconstant $f$ would give a pole of $df$ of order at least two in characteristic zero; a function with no poles on this model lies in $k$. Thus $f\in k$. Taking residues shows that $c$ is in the kernel of the integer matrix $(\operatorname{ord}_P b_{ij})_{P,j}$. This matrix has finitely many nonzero rows. Its $k$-kernel is the scalar extension of its rational kernel: the latter consists, on clearing denominators, of multiplicative relations among the $b_{ij}$ modulo $k^\times$ by completeness of the model. Equivalently it is $H_i=\{q\in\mathbb Q^r:e^{\phi_i(q)}\in k\}$. A rational basis of $\phi_i(H_i)$ consists of rationally linearly independent logarithms of algebraic numbers. By Baker's inhomogeneous theorem those logarithms and 1 are linearly independent over $k$. Consequently, on $k\otimes H_i$, $\sum_j c_j a_{ij}\in k$ forces $c$ to be in $k\otimes \ker\phi_i$. Conversely the rational linear relations among the $a_{ij}$ annihilate both differential terms, since clearing denominators gives an exact multiplicative relation for the $b_{ij}$. This identifies $S_i$.

In the compositum of the $F_i$, each $\partial_i$ extends while vanishing on all other factors. This follows by working on the tensor product and its fraction field; the tensor product embeds by independence over the algebraically closed base $k$. Evaluating the $r$ forms $dw_j+d\log(e^{w_j})$ on these derivations gives the matrix with rows $v_i$. Hence the transcendence degree of the graph field of $W$ bounds the rank of this matrix from below, by characteristic-zero differential calculus.

That rank equals the maximum dimension obtainable as the span of one representative from each $S_i$. Indeed, expand each $v_i$ in a $k$-linearly independent list of coefficient functions in $F_i$ and constant vectors spanning $S_i$. Distinct products of one coefficient per selected field are linearly independent over $k$ by the tensor embedding. Multilinearity of minors now shows that some minor is nonzero exactly when the corresponding independent representatives exist. The linear-matroid independent-representatives formula (Rado's theorem) gives this maximum as
\[
 \min_{J\subseteq[m]}\bigl(m-|J|+\dim_k \sum_{i\in J} S_i\bigr).
\]
For completeness, the formula follows from the ordinary condition for representatives from all $m$ spaces by adjoining a common auxiliary space of dimension $m-t$: independent representatives in that augmentation project to at least $t$ independent original representatives; conversely $t$ independent original choices can be completed using distinct auxiliary basis vectors. The condition for $t$ is exactly that every $J$ contribute dimension at least $t-(m-|J|)$.

The common kernel of the maps $\phi_i$ for $i\in J$ is the subspace $W\cap V_{J^c}$ in the chosen basis. Therefore $\dim_k\sum_{i\in J}S_i=r-\dim_{\mathbb Q}(W\cap V_{J^c})$. Substitution proves the degree inequality. If all stated bounds hold, they persist in any $W'\subseteq W$, and the inequality gives $\operatorname{trdeg}G(W')\ge\dim W'$. If some bound fails, the actual subspace $W\cap V_I$ has graph contained in a field of degree $|I|$ and itself violates Schanuel. This proves the equivalence.

**Minimal violations.** Let $S$ be the coordinate support of $W$. A space $W$ is inclusion-minimal among violations precisely when $r=|S|+1$ and $\dim(W\cap V_I)\le|I|$ for every proper subset $I\subsetneq S$. In that case $G(W)=\operatorname{acl}_{\mathbb C}\prod_{i\in S}G(V_i)$, where the product denotes the compositum. Indeed a minimal violation must be a violating coordinate intersection by the theorem. A hyperplane would itself violate if $r>|S|+1$. On the converse hypotheses the formula gives the lower bound $|S|$ for the graph degree while its containment in the supporting field gives the same upper bound; every proper subspace satisfies every Hall bound. Equality of algebraically closed fields follows from equality of degrees and containment.

This argument requires the initial curve fields already to be mutually independent. It does not decide the transcendence degree of the graph of a general tuple, or exclude a violating tuple in a single one-dimensional field. It makes no claim of priority.
