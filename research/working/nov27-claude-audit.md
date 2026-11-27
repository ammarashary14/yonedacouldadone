# Audit of the table count and the three cases over the fixed base

Checked against `theorems-at-the-fixed-base.md` at `b3a28e47c8c944ea77b6b4379f17db06e4972575`. Both Proposition 1.15 and Remark 2.7a follow from the stated hypotheses. The table count is an optimality result for the explicit definition of refutation in §1.15 and its designated starting directions. The unresolved arithmetic examples remain.

## Proposition 1.15

Let n be the rational dimension of the span of the products, s the transcendence degree of the field and κ the rational dimension of its designated starting directions. Injectivity of multiplication by a nonzero factor gives n≥max(d,ℓ), hence ρ=dℓ/(d+ℓ)≤n/2. Refutation implies ρ>s and

    floor(n/2) ≤ κ+2|S|−s−1.

For B, n≥5 gives |S|≥2. For the gamma field, n≥7 gives |S|≥3. For A with one hypothesis, n≤3 and the table conditions force n=3. Both factor lists have length at least two and at least one has length three. Transpose if needed and let L be the span of three columns. The threshold gives W=U_S because the intersection must have dimension three. Two independent rows now give x₁L=x₂L=W. Thus t=x₂/x₁ is irrational and tL=L. The linear operator of multiplication by t on L is algebraic by Cayley–Hamilton. The field Q(t) acts on L and its degree divides three. Therefore it is a cubic field K and L has K-dimension one. Since iπ lies in W, W=iπK. Writing the proposed exponent as iπθ shows that 1,θ,conj(θ) are rationally independent in K. Both θ and its conjugate generate K. Conjugation would act nontrivially on K, but its fixed field would have index two in a cubic field. This is impossible.

The two realizing examples over A and B have the stated product spans. Over the gamma field the real quartic Q(2^(1/4)) has degree four by Eisenstein, and adjoining i doubles that degree. The two lists spanning K and πK satisfy the technical approximation hypothesis, as is also immediate from the number-field norm for the first list and multiplication by the fixed scalar π for the second. The three named hypotheses and their conjugates supply all six directions πθʲ and iπθʲ, j=1,2,3, in addition to π and iπ. Thus n=8, ρ=4 and all table outputs would be in the field of degree three, contradicting Theorem 1.10(a).

## Remark 2.7a

Write k for the algebraic numbers, p=π, q=e^π, A=acl k(p), N=acl k(q) and B=acl k(p,q), all inside C. Write ∂ₚp=1 and ∂q q=q, each killing the other variable. For x∈B, y∈B× put gₚ=∂ₚy/y−∂ₚx, gq=∂q y/y−∂q x. The following direct residue calculation strengthens the converse in case (0) and does not require y=eˣ.

**Claim.** The condition gq∈A holds exactly when x∈A and y=qʰv for h rational and v∈A×. Then gq=h. Work in a finite extension of A(q) containing x,y. If gq∈A, then in relative differentials

    dlog y − gq dlog q = dx.

Choose a valuation over q=0 on the smooth projective model over A. Taking residues yields gq=ord(y)/ord(q)∈Q. Clearing the denominator and adjoining a root of q if necessary now gives dlog(y/qʰ)=dx. Taking residues at every place makes y/qʰ a nonzero constant, and then x is constant as well. The converse follows by differentiation.

For the graph y=eˣ with x outside Π, set r=−h. Then x'=x+rp and eˣ′ lie in A; x' lies outside Q iπ. Thus the plane spanned by x' and iπ has graph degree one. Conversely, a violating plane meets Π in a line Q(a+ib)p, a,b rational. Its graph contains p and has degree one, so it is A after algebraic closure. Since q is transcendental over A, qᵃ times a root of unity belongs to A only if a=0. Removing a rational multiple of iπ therefore gives x'=x+rp in the plane with x',eˣ′∈A. The stated formula for gₚ follows. If gₚ=κ∈k, the identity dlog(eˣ′)=d(x'+(κ−r)p) on the curve field A forces both eˣ′ and x'+(κ−r)p to be algebraic. Baker's inhomogeneous theorem for logarithms then puts x' in Q iπ, a contradiction. On the minimal complement Proposition 2.7(b) yields cases (I) and (II), where gq is respectively transcendental in N or algebraically independent of gₚ. Finally, if α+cp lies in Π with α∈N and c∈k, then α=(b−c)p with b∈Q(i). Transcendence of p over N forces α=0 and b=c. This checks the exceptions in (I′).

## Additional reduction within case (II)

For any x∈B, y∈B× as above, the following are equivalent.

1. gₚ∈A.
2. gq∈N.
3. There are a∈A, b∈N, u∈A× and v∈N× with x=a+b and y=uv.

Indeed the one-form dlog y−dx is closed, so ∂q gₚ=∂ₚgq. The two single-derivation constant fields are A and N, giving (1) iff (2). Condition (3) gives both by differentiation.

To recover (3), express the form as gₚ dp+gq dq/q. Choose smooth k-curves C,D with function fields finite over k(p),k(q) and containing gₚ,gq, respectively. Their compositum is the function field of C×D because p and q are independent over k. A finite extension containing x,y is the function field of a variety mapping generically finitely to that product. On a dense open this map is finite étale and x,y are regular with y invertible, after shrinking the base further. For a general closed point d₀ of D there is a component over a dense open of C×{d₀} dominating C. Restrict the differential identity there and embed its curve function field into A over k(C). It gives u∈A×, a∈A with dlog u−da=gₚ dp. The same construction on a vertical fiber gives v∈N×, b∈N with dlog v−db=gq dq/q. Subtraction gives dlog(y/(uv))=d(x−a−b) over k. On a normal projective model of a common finite-type field, all divisorial residues of the exact form vanish. The rational function y/(uv) has no zeros or poles, hence is in k×. Its differential vanishes, so x−a−b∈k as well. Absorb both constants. The additive and multiplicative decompositions are unique up to transferring k and k× between the factors.

In the separated portion of case (II), both single-variable coefficients are nonconstant and therefore algebraically independent. Specialization here extracts each component of the algebraic differential identity. It does not ensure eᵃ=u or eᵇ=v at the numerical base. For y=eˣ the remaining constraint is exactly eᵃ/u=v/eᵇ.

## The exact multiplicative obstruction in the separated case

Write D_sep for the graph inputs x∈B for which condition (3) holds with y=eˣ. For a subfield F set G_F=F×exp(F), writing F× for the multiplicative group of nonzero elements. Let D_F consist of those x∈F with eˣ∈F. There is a natural isomorphism of additive groups with a multiplicative quotient

    D_sep/(D_A + D_N)  ≅  (G_A ∩ G_N)/(k×exp(k)).

For x=a+b, eˣ=uv as above, send x to the class of λ=eᵃ/u=v/eᵇ. Changing the decompositions transfers only constants, so its class is independent of the choice. This is a homomorphism. Every λ in the intersection admits both displayed representations and thus comes from x=a+b. If λ=eᶜ d for c∈k and d∈k×, then exp(a−c)=ud∈A and exp(b+c)=v/d∈N. This proves the stated kernel, since for inputs in D_A+D_N the class is trivial. The groups on the right are closed under taking all integer roots because all three fields are algebraically closed; the quotient has no torsion for the same reason.

In particular excluding all graph inputs outside Π in this separated case is equivalent to the conjunction

    D_A=Q iπ,   D_N=0,   G_A ∩ G_N = k×exp(k) q^Q.

Indeed D_A and D_N lie in D_sep, Π∩D_A=Q iπ, and Π∩N=0 by independence of p and q. Under the isomorphism the class of p maps to q (take a=p, b=0, u=1, v=q), while iπ maps to the identity. The class of q has infinite order. Otherwise rp−c would be a logarithm of an algebraic number for some r∈Q nonzero and c∈k. In the space spanned over k by 1 and iπ, the only logarithms of algebraic numbers are rational multiples of iπ by Baker's theorem, and then p transcendental forces r=0. This establishes an exact reduction for this portion of type II and the earlier types, leaving the arithmetic intersection and the nonseparated instances unresolved.
