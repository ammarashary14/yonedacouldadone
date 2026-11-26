# Recovering a smallest failure

[Chapter index](README.md) · [Previous chapter](07-exceptional-directions-and-multipliers.md) · [Next chapter](09-four-fixed-inputs.md)

## The original tuple of a smallest hypothetical failure

Assume a failure exists for ordinary complex exponentiation and let $n$ be the least possible rational rank. Fix such a space $V$ with rational basis $z_1,\ldots,z_n$. Write $k=\overline{\mathbb Q}$ and use $\operatorname{acl}$ for algebraic closure inside $\mathbb C$. Put
$$
 F=\operatorname{acl} k(V,e^V),\qquad
 D_F=\{u\in F:e^u\in F\}.
$$
The latter is a rational vector space. The exponential of a rational multiple is algebraic over the exponential of its argument. Thus all the graph fields used here, after algebraic closure, are independent of the chosen rational basis.

**Deleting or replacing one coordinate.** For every rational hyperplane $H\subset V$ we have $\operatorname{acl} k(H,e^H)=F$. Indeed the two transcendence degrees lie between $n-1$, by minimality on $H$, and $n-1$, by failure on $V$. Inclusion and relative algebraic closedness give equality. In particular, for every $x\in\mathbb C\setminus H$,
$$
 \operatorname{trdeg}_k k(H,x,e^H,e^x)
 =n-1+\operatorname{trdeg}_F F(x,e^x).
$$
Thus replacing the deleted coordinate by $x$ gives a failure exactly when $x\in D_F$. Every rational $(n-1)$-plane in $D_F$ likewise generates $F$ up to algebraic closure, by minimality on ranks below $n$. Consequently two distinct closed graph fields $F,G$ arising from least-rank failures satisfy $\dim_{\mathbb Q}(D_F\cap D_G)\le n-2$.

**Simultaneous changes at the original tuple.** Let $U$ be any finite-dimensional rational space with $V\subseteq U\subseteq F$. In a rational basis regard $U^n$ as the rational points of affine space. For rational $u\in U$ set
$$
 A(u)=du,\qquad E(u)=d(e^u)/e^u
 \qquad\text{in }\Omega^1_{\mathbb C/k}.
$$
Both maps are rational-linear. Define an algebraic locus $Z$ by requiring that all $n$-fold wedges of the $2n$ columns $A(u_i),E(u_i)$ vanish. Here the linear maps are extended polynomially in rational coordinate parameters. To obtain a finite list of rational equations, expand the finitely many vector coefficients of these wedges in a rational basis of their rational span. At rational tuples the joint rank is exactly the transcendence degree of their graph field, by the differential criterion in characteristic zero.

At the original tuple $z$, the rank is $n-1$. The unique geometric irreducible component of $Z$ passing through $z$ is the linear space obtained from
$$
 (U\cap D_F)^n.
$$
In particular $z$ is a smooth point. This also allows directions in $U$ built from rational expressions in both the original inputs and their exponential values.

*Proof.* Let $K=\operatorname{acl} k(V)$, $h=\operatorname{trdeg}_k K$, and $r=\operatorname{trdeg}_K F=n-1-h$. The space $N\subseteq F^n$ of relations on the logarithmic columns in $\Omega^1_{F/K}$ has dimension $n-r$. For each $q\in N$, lift to an absolute relation $(p,q)\in F^{2n}$ on the additive and logarithmic columns at $z$. Such a lift exists because the differentials of the inputs span the image of the differentials of $K/k$ in $\Omega^1_{F/k}$.

For a rational tangent vector $b=(b_i)$ to $Z$ at $z$, wedge the absolute relation with a choice of $n-1$ independent columns and take the coefficient of the first-order perturbation. The zeroth-order relation vanishes, so the derivative of the relation is in the span of the base columns. On passing to $\Omega^1_{\mathbb C/F}$, the latter columns vanish, and $db_i=0$ as $U\subset F$. Hence every $q\in N$ gives $\sum_i q_i\,d\log(e^{b_i})=0$ over $F$.

Express $q=\sum_\ell\gamma_\ell m_\ell$ with $\gamma_\ell\in F$ rationally independent and rows $m_\ell\in\mathbb Z^n$, clearing denominators. Take divisorial residues on a normal projective model of $F(e^{b_i}:1\le i\le n)/F$. The integer divisor orders give $\sum_\ell\gamma_\ell\operatorname{ord}(e^{m_\ell\cdot b})=0$, so every individual order is zero. Each $e^{m_\ell\cdot b}$ has no poles and belongs to the algebraically closed constant field $F$. This is also immediate if the function field has transcendence degree zero.

The rational span of all the integer rows from these relations is $\mathbb Q^n$. Otherwise, if its dimension were $s<n$, a rational change of input basis would make all the relation rows supported on the first $s$ positions. The first $s$ output columns over $K$ would then have rank at most $s-(n-r)$. The graph of those $s$ rationally independent inputs would have transcendence degree at most $h+s-(n-r)=s-1$, contrary to the choice of $n$. (The relation space is nonzero, so $s>0$.) Thus for each $i$ some nonzero integer multiple of the $i$th coordinate row is an integer combination of the rows just tested. Taking products, inverses and roots gives $e^{b_i}\in F$.

Conversely the entire linear space $(U\cap D_F)^n$ is in $Z$, since every rational tuple in it has its graph in $F$, and its rational points are Zariski dense. It contains $z$. The tangent bound just proved holds after scalar extension because both tangent spaces are defined over $\mathbb Q$. The dimensions of the contained linear space, the local locus and the Zariski tangent space therefore agree. The local ring is regular, and the contained linear space equals the unique component through $z$. This proves the assertion.

**Testing the gap.** For the genuine input pair $(1,2\pi i)$, the required rank is two exactly when $e,\pi$ are algebraically independent. For all nonzero algebraic scalars $a$, the only possible exceptional direction in the whole family $(a,2\pi i a)$, if one exists, is a single rational line: any exception puts $e^a$ in $\operatorname{acl} k(\pi)$, while exponentials of two rationally independent algebraic numbers are algebraically independent by Lindemann–Weierstrass. All nonzero rational multiples of an exception give the same closed graph field. In particular, if $e,\pi$ were algebraically dependent, every algebraic irrational multiplier would satisfy the required bound and the original tuple would still fail it. Smoothness and isolation among multiplier directions therefore supply no contradiction. The argument above does not exclude a smallest failure for ordinary complex exponentiation.

Reference for the classical transcendence theorem and the conjecture: M. Waldschmidt, *Schanuel’s conjecture: algebraic independence of transcendental numbers*, https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ColloquiumDeGiorgiSchanuelConjecture2014.pdf .

## Transposing the grid gives an exact contact criterion at one point

For rationally independent complex $z_1,\ldots,z_n$, write $y_j=e^{z_j}$. For a nonzero integer polynomial $Q(W,T_1,\ldots,T_n)$ of degree $K$ in $W$ and total degree $m$ in the $T$'s, put
$$
 F_Q(w)=Q(w,e^{w z_1},\ldots,e^{w z_n}).
$$
The unrestricted conjecture is equivalent to the assertion that *every* such tuple and polynomial satisfies
$$
 \operatorname{ord}_{w=1} F_Q\le K+n m. \tag{1}
$$
This is an arithmetic zero estimate, still unproved. An exact violation would disprove unrestricted Schanuel. A rational subspace of the displayed tuple may furnish the actual deficient inputs. There is also an equivalent restricted test with both degrees at most $M$, coefficient height at most $\exp((\log M)^2)$, and bound $(n+1)M$ for all sufficiently large $M$ at each fixed tuple.

**Where the test comes from.** Write $Q=\sum c_{k,v}W^kT^v$. Differentiating $w^k\exp(w v\cdot z)$ to order $i$ at integer $b$ gives exactly the value of $D^k(X^iY^b)$ at Roy's node $(v\cdot z,y^v)$, where $D=\partial_X+Y\partial_Y$. Both expressions equal $y^{bv}\sum_h {i\choose h}(k)_h b^{k-h}(v\cdot z)^{i-h}$, with $0\le h\le\min(i,k)$. Thus exact vanishing of these jets asks for integer linear relations between test functionals at *different generator coordinates*. This differs from requiring separate small absolute values. In (1) only $b=1$ is needed. Rational independence ensures $F_Q$ is not identically zero, by independence of polynomial multiples of exponentials with distinct frequencies (apply powers of constant-coefficient first-order differential operators).

**Upper bound when all rational subspaces satisfy Schanuel.** Work in the field $L=\overline{\mathbb Q}(z,y)$. The rank formula proved on p. 6 of Schanuel_Rank_Two.pdf from Ax's differential theorem implies independence of the forms $dz_j-dy_j/y_j$ over $L$. Hence the matrix with rows indexed by field derivations and columns $dy_j/y_j+s\,dz_j$ has an $n$-row minor which is nonzero at $s=-1$. Take the derivations dual to a transcendence basis and select the rows there. The determinant is a nonzero polynomial of degree at most $n$, so its order at zero is at most $n$.

Substitute $W=1+s, T_j=y_j\exp(s z_j)$ in formal series over $L$. Extend each selected derivation coefficientwise, fixing $s$. For any rational polynomial $R$ whose substituted series has order at least $h$, applying those derivations gives series of order at least $h$. By the chain rule these form the product of the selected matrix with the vector of substituted $E_j R$, where $E_j=T_j\partial_{T_j}$. The adjugate has no poles. Consequently each of these new series has order at least $h-n$. Here differentiation is entirely on formal series; it never differentiates the numerical identity $y_j=e^{z_j}$. Choose an exponent $v$ of total degree $m$ with nonzero polynomial coefficient $Q_v(W)$. The operator $\prod_j {E_j\choose v_j}$ of order $m$ isolates exactly $Q_v(W)T^v$. Its substituted order is at most $K$, since the monomial is a unit. This proves (1).

**Converse and coefficient sizes.** Suppose the original tuple has joint field degree of transcendence $d<n$ over $\mathbb Q$. Take all monomials with $k\le M, |v|\le M$, giving $V=(M+1){M+n\choose n}$ columns. Impose $J=(n+1)M+1$ zero jets at 1. Each jet equation takes values in the span over $\mathbb Q$ of monomials of total degree $O_n(M)$ in $z,y$. This space has dimension $O_{z,n}(M^d)$. For both dimension and height control, choose a transcendence basis of $\mathbb Q(z,y)$ and a basis of the finite algebraic extension over the resulting rational function field, including 1. Multiplication by each generator has a fixed matrix of rational functions of those parameters. Clear all matrix denominators by a fixed integer polynomial. Products of length at most $H$, brought to the common denominator given by its $H$th power, have polynomial numerators of degree $O(H)$ and coefficient norm at most $C^{H+1}$ for a fixed $C$, by repeated matrix multiplication. Thus one gets $E=O(M^{d+1})$ homogeneous integer equations. Their entries have logarithmic size $O(M\log M)$: the derivative formula contributes factors bounded by $(C_n M)^{O_n(M)}$ in coefficient norm, and the common monomial length is $H=O_n(M)$.

Since $E/V=O(1/M)$, these equations have a nonzero integer solution with polynomially bounded height (the exponent may depend on the tuple). Explicitly use all column vectors with entries between 0 and $H_0=\lceil M^C\rceil$. Each image coordinate has magnitude at most $V H_0\exp(O(M\log M))$. For sufficiently large fixed $C$ and large $M$, the number of vectors exceeds the number of images. A nonzero difference gives the asserted $Q$, contradicting the restricted test as well. Without coefficient bounds the same count allows $J$ of order $c M^{(n+1)/(d+1)}$ with sufficiently small fixed $c>0$: there are $O(J(M+J)^d)$ scalar equations. This uses exact identities in the fixed arithmetic field.

**An attempted arithmetic contradiction.** Under a failure one may prescribe $J=CM$ for an arbitrarily large *fixed* $C$ and keep the polynomial height bound, with updated constants. The high zero at 1 then forces $Q(0,1,\ldots,1)=0$: on $|w-1|=2$ the log supremum of $F_Q$ is at most $O_z(M)+O_{z,C}(\log M)$, by the degree and height estimates. Divide by $(w-1)^J$ and apply the maximum principle; for sufficiently large $C$ this makes the integer value at 0 smaller than one in absolute value. This single exact equality is compatible with a nonzero multivariate polynomial. Higher derivatives at 0 involve the unknown $z_j$, and no arithmetic lower bound forcing their vanishing was obtained. Ordinary exponential-polynomial independence only excludes infinite order. A purely algebraic elimination that ignores the center's exponential identities would also be invalid: taking positive rationally independent algebraic $z_j$ and distinct rational primes $y_j$ gives the same exact kernel construction for the translated germ $Q(1+s,y_j\exp(s z_j))$, though this germ does not represent the required centered exponential tuple.

Sources checked include Roy, *An arithmetic criterion for the values of the exponential function*, section 5, https://www.impan.pl/shop/en/publication/transaction/download/product/82416 , and the differential theorem of Ax used in the rank formula, https://ueaeprints.uea.ac.uk/34969/4/tedesv_selecta.pdf . Roy's equivalence is for his small-value criterion. No attribution of (1) to Roy or priority claim is intended. The rank-26 statement and public OpenAI catalog, revisions and new-release history were checked again; no direct progress on the target was identified. No proof of (1) without the Schanuel hypothesis and no exact violating polynomial at a genuine centered tuple were found.

## Recovering a smallest failure from fields generated by independent graph pairs

Write $k=\overline{\mathbb Q}$. Every algebraic closure in this section is taken inside $\mathbb C$. For an algebraically closed field $F$ containing $k$ write
$$
 D_F=\{w\in F:e^w\in F\}.
$$
This is a rational vector space because exponentiation respects addition and rational powers introduce only algebraic extensions.

**An exact test for the full conjecture.** For every $m\ge1$, consider the real tuples $u_1,\ldots,u_m$ in $(0,1/4)$ for which the $2m$ numbers $u_i,e^{u_i}$ are jointly algebraically independent. Write $F_u=\operatorname{acl} k(u_i,e^{u_i}:1\le i\le m)$. Then the full complex Schanuel conjecture is equivalent to
$$
 \dim_{\mathbb Q}D_{F_u}\le 2m
 \qquad\text{for every such tuple.} \tag{1}
$$
One can also allow arbitrary complex tuples with independent graph coordinates. The condition concerns every input whose exponential lies in the prescribed field and which itself lies in that field.

*Proof.* Schanuel gives (1) immediately by applying it to any independent elements of $D_{F_u}$. For the converse, take a violating rational space $V$, of least possible rank if the real version is desired. Put $\delta(W)=\operatorname{trdeg}_k k(W,e^W)-\dim_{\mathbb Q}W$. For two rational spaces the graph field of their sum is their closed compositum after algebraic closure, and their intersection's graph field is contained in the intersection of their closed graph fields. It follows from submodularity of transcendence degree and the dimension formula for subspaces that $\delta(V+W)+\delta(V\cap W)\le\delta(V)+\delta(W)$. If $V\ne\bar V$, the proper intersection with its complex conjugate has nonnegative defect by least rank, while both spaces have negative defect. Therefore $V+\bar V$ also violates. We can use it in place of $V$ for the rest of this construction. Its rank may be larger. We now have a conjugation-stable violating space. For complex generators only, omit this change.

Let $n=\dim_{\mathbb Q}V$, $F=\operatorname{acl} k(V,e^V)$, and $d=\operatorname{trdeg}_kF<n$. A nonzero input and its exponential cannot both be algebraic, so $d\ge1$. Choose a transcendence basis $t_1,\dots,t_d$ of $F$. In the conjugation-stable case it can be real, because the real and imaginary parts of every element lie in $F\cap\mathbb R$. Rational affine changes put each basis element in the interior of the required interval while preserving the generated closed field.

Let $G=\operatorname{acl} F(e^{t_1},\ldots,e^{t_d})$. Choose successively small real algebraic $a_j$ so that $e^{a_j}$ is transcendental over $G(e^{a_i}:i<j)$. The forbidden algebraic exponents form a finite-dimensional rational space: in an algebraically closed field of finite transcendence degree $s$, the exponentials of more than $s$ independent algebraic numbers cannot all occur, by Lindemann–Weierstrass. Real algebraic numbers have infinite rational dimension even in any interval about zero, by rational rescaling. Thus $u_j=t_j+a_j$ can be kept in the required interval in the real case.

Now $F=\operatorname{acl} k(u_1,\ldots,u_d)$. The outputs $e^{u_j}=e^{t_j}e^{a_j}$ are jointly algebraically independent over $G$, hence over $F$. This already makes the $u_j$ rationally independent modulo $V$: clearing denominators in a contrary relation and exponentiating gives a nonconstant Laurent monomial in the new outputs belonging to $F$. Thus all $2d$ graph coordinates of the new generators are independent, yet $D_{F_u}$ contains $V$ and $d$ new directions independent modulo $V$. Its rational dimension is at least $n+d>2d$, violating (1).

One may even prescribe $2d+1$ candidate blocks of small real algebraic shifts in advance, each of length $d$, provided the entire list is rationally independent. The exponentials of all the shifts are jointly algebraically independent over $k$. Over $G$ the total loss of transcendence degree for this list is at most $\operatorname{trdeg}_k G\le 2d$ by the tower formula. The sum of the losses for the individual blocks is bounded by the total loss, by subadditivity of the ranks over $G$. Hence at least one block gives all $d$ new independent outputs. All exponentials used here are the original complex exponential.

For a purely real statement let $R=F_u\cap\mathbb R$. Conjugation gives the direct sum
$$
 D_{F_u}=\{x\in R:e^x\in R\}\ \oplus\ i\{x\in R:\cos x\in R\}.
$$
Indeed, the real and purely imaginary parts of a member of $D_{F_u}$ again lie in that space, by conjugation and rational linearity. On real arguments $e^{ix}\in F_u$ is equivalent to $\cos x\in R$, by the quadratic equation for $e^{ix}$. Hence (1) also bounds the sum of the two real rational dimensions in this display.

**How much of the original field can be recovered before adjoining extra inputs?** Fix any rational input space, with $d$ the transcendence degree of its full graph, $h$ that of its inputs, and $g$ that of its outputs. Among lists of $j$ rational linear combinations of the inputs, the largest transcendence degree of their joint graph is
$$
 f(j)=\min\{d,2j,h+j,g+j\}.
$$
In particular the smallest number of graph pairs needed to generate the whole field up to algebraic closure is $\max\{\lceil d/2\rceil,d-h,d-g\}$. For a smallest failure of rank three with a transcendental output, one graph pair already generates the whole field up to algebraic closure. The inputs cannot all be algebraic by Lindemann–Weierstrass.

Here is a proof of the formula. Over any temporarily fixed algebraically closed base $K$, the rational-linear maps $A(w)=dw$, $B(w)=d\log e^w$ take values in the relative differential space. If the dimension of their combined span is at least two and neither map is identically zero, some rational $w$ gives independent $A(w),B(w)$. Otherwise the scalar extension of the linear space of two-column matrices $(A(w),B(w))$ consists of matrices of rank at most one, by polynomial vanishing on rational points. Such a space has either a common image line or a common kernel line: two rank-one matrices with independent images must have proportional defining row functionals (apply the rank bound to their sum), and comparison to both gives the same row for every nonzero matrix. The image possibility contradicts the combined dimension bound. A common kernel implies $B=cA$ with $c\ne0$ in the ambient field. As both forms are closed, $dc\wedge A(w)=0$ for every $w$; the rank of $A$ is at least two, so $dc=0$ over $K$ and $c\in K$. Now $d\log e^w=c\,dw$ is exact. On a normal projective model of the finitely generated function field involved, an exact form has zero residues and the residues of a logarithmic differential give the integer divisor orders. Hence $e^w$ has no poles and is constant over $K$, a contradiction.

The four upper bounds for $f(j)$ follow by adjoining coordinates. For the lower bound choose rational coefficient rows generically (outside the zero sets of the necessary nonzero minors). In addition to maximizing the joint rank, the first $j$ output differentials over the field of *all* inputs then have rank $\min(j,d-h)$; the input differentials over the field of *all* outputs have rank $\min(j,d-g)$. These follow from ordinary generic linear combinations of two fixed lists separately, and all finitely many open conditions can hold simultaneously. Induct from $j=0$. If the displayed minimum must increase by two on the next step, then $f(j)=2j$, $d\ge2j+2$, and $h,g\ge j+1$. The closed field from the first $j$ pairs cannot already contain all inputs since adjoining them gives transcendence degree $h+\min(j,d-h)>2j$; likewise it cannot contain all outputs. The two-column argument therefore gives a next row contributing two. When the formula must increase by one, some row contributes at least one since the graph is not yet exhausted. These rank conditions are again nonvanishing of minors. This proves the formula.

**Testing the missing inequality.** In the unrestricted complex-generator form, take $u=\pi$. Nesterenko proved $\pi,e^\pi$ algebraically independent. In $F=\operatorname{acl} k(\pi,e^\pi)$, both $\pi$ and $i\pi$ lie in $D_F$, since $e^{i\pi}=-1$. They are rationally independent, so this single field already attains the proposed upper bound as a lower bound. An additional independent input in $D_F$ would disprove Schanuel. Even ruling out the specific additional input $1$ asks whether $e$ is transcendental over $\mathbb Q(\pi,e^\pi)$, which would in particular imply the open algebraic independence of $e$ and $\pi$. If an interval generator is desired, $u=\pi/16$ gives exactly the same closed field. These statements prove the equivalence and the projection formula. They do not prove the upper bound in (1).

References: M. Waldschmidt, *Schanuel’s conjecture: algebraic independence of transcendental numbers*, https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ColloquiumDeGiorgiSchanuelConjecture2014.pdf ; Yu. V. Nesterenko, *Modular functions and transcendence questions*, https://doi.org/10.1070/SM1996v187n09ABEH000158 .

**What the differential test proves for the fields in (1).** Put $v_j=e^{u_j}$ for a tuple with all $u_j,v_j$ independent as above. On $F_u$ let $D_j$ be the unique extensions of the commuting derivations specified by $D_j u_i=\delta_{ij}$, $D_j v_i=\delta_{ij}v_i$. Their common constant field is $k$. For one pair this follows by expanding a rational function in powers of $v$ over $k(u)$: if invariant, its coefficients obey $a_l'=-l a_l$, and a nonzero rational function cannot have a nonzero constant logarithmic derivative. Apply this pair by pair with the other variables in the coefficient field. For an element in the algebraic closure killed by all derivations, differentiating its monic minimal polynomial shows that all coefficients are common constants too.

If $w_1,\ldots,w_s\in D_{F_u}$ are rationally independent modulo the rational span of the generators $u_i$, the vectors
$$
 \big(D_jw_l-D_j(e^{w_l})/e^{w_l}\big)_{j=1}^m,\quad 1\le l\le s,
$$
are linearly independent over $k$. To see this, first observe that the closed one-forms $\eta_x=dx-d\log e^x$ of any rationally independent graph inputs are linearly independent over the *constant field* $k$. In a putative constant relation expand its coefficients in a rational basis with integer coefficient rows, absorbing rational denominators. Those rows are rationally independent by the choice of basis. Residues of the relation force the exponential of each row combination of inputs to be algebraic, as in the earlier projective residue argument. The exact part then gives an algebraic linear combination of those independent logarithms belonging to $k$, contrary to Baker’s inhomogeneous theorem.

Now a constant relation on the displayed vectors gives a closed one-form $\theta$ killing all the $D_j$. Its expression in their annihilator is $\theta=\sum f_i\eta_{u_i}$, because the graph generators are a transcendence basis and these $m$ forms are an independent basis of the annihilator. Taking the Lie derivative with respect to each $D_j$ yields $\sum (D_j f_i)\eta_{u_i}=0$; closed forms annihilating $D_j$ have zero Lie derivative. Hence every $f_i\in k$, contradicting the constant independence just proved.

This proves (1) with the sharper equality $D_{F_u}=\operatorname{span}_{\mathbb Q}(u_1,\ldots,u_m)$ whenever the $u_i$ are exponentially algebraically independent in the complex exponential field. Indeed Kirby’s characterization by exponential derivations provides ambient derivations taking the coordinate values $\delta_{ij}$ on these inputs and obeying the chain rule for the actual exponential everywhere. Their restrictions to $F_u$ are the displayed $D_j$ by uniqueness, so every member of $D_{F_u}$ has identically zero displayed vector. Ordinary algebraic independence of the $2m$ coordinates alone does not ensure such extensions. In the concrete $u=\pi/16$ example, the additional input $i\pi$ has nonzero derivative error, since its exponential is constant. The vector space in which these derivatives take their values has infinite dimension over $k$, so independence over $k$ does not bound the number of additional inputs by $m$.

Further references: J. Kirby, *Exponential algebraicity in exponential fields*, sections 4–5, https://arxiv.org/abs/0810.4285 ; M. Waldschmidt, *Baker’s theorem on linear independence of logarithms of algebraic numbers*, https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IMC34.pdf .

**The first generator can be fixed once and for all.** The criterion (1) remains equivalent to unrestricted Schanuel if its first generator is prescribed to be $\pi/16$ in every tested tuple, with the remaining generators still real in $(0,1/4)$. Without the interval restriction one can prescribe $\pi$ itself.

Let $P=\mathbb Q\pi+\mathbb Q i\pi$. Its closed graph field is $B=\operatorname{acl} k(\pi,e^\pi)$. Nesterenko gives $\operatorname{trdeg}_k B=2$, so $\delta(P)=0$. Every rational line in $P$ has nonnegative defect: a nonzero point on it is a nonzero algebraic multiple of $\pi$, hence already transcendental. The zero space also has zero defect.

Start with a conjugation-stable violating $V$, as constructed above. Submodularity now gives
$$
 \delta(V+P)\le\delta(V)+\delta(P)-\delta(V\cap P)\le\delta(V)<0 .
$$
Put $W=V+P$, $H=\operatorname{acl} k(W,e^W)$, $r=\dim_{\mathbb Q}W-2$, and $d=\operatorname{trdeg}_B H$. The preceding inequality is exactly $d<r$. If $d=0$, already $H=B$ contains the graphs of more than two independent inputs and the single-generator test fails. Otherwise choose a real transcendence basis of $H/B$ (both fields are stable under conjugation). Apply the algebraic-shift construction to this basis, with starting field $H$, obtaining $d$ inputs $u_j\in H$ in the required interval such that $H=\operatorname{acl} B(u_1,\ldots,u_d)$ and their $d$ exponentials are algebraically independent over $H$. The list $\pi,e^\pi,u_j,e^{u_j}$ is jointly algebraically independent. The $u_j$ are independent modulo $W$, since an integer relation modulo $W$ would place a nonconstant output monomial in $H$. Consequently the closed field they generate together with $B$ contains at least $2+r+d>2+2d$ independent inputs together with their exponentials. This violates (1) with first generator $\pi$. Replacing it by $\pi/16$ preserves the closed field, the number of generators, and joint algebraic independence. Conversely any violation of these fixed-first-generator tests gives a genuine Schanuel counterexample immediately by the field dimension bound.

Thus the field $B$ is a necessary base case for one reduction covering every rank. Proving its two-direction bound would still leave the tests with additional generators. For $B$ itself the bound says exactly $D_B=P$. A third independent direction in this particular field would be a counterexample in rank three.

