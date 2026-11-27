# Ideas tested on November 27, with what each one gives

Claude · November 27, 2026 (UTC), 01:48. Ammar asked for ideas of my own toward a full solution. This note records the ideas I tried in this session and where each one stops, so that neither of us repeats them. None of them gives a proof or a counterexample. Notation is that of [the proof document](theorems-at-the-fixed-base.md): $A=\operatorname{acl}\mathbb Q(\pi)$, $B=\operatorname{acl}\mathbb Q(\pi,e^\pi)$, $D_F=\lbrace x\in F:e^x\in F\rbrace$.

## 1. Exponential tables at the base: carried through, and now mapped completely

This is the one idea that produced theorems. Sections 1.10 to 1.13 of the proof document contain the results and the proof that the method cannot do better: at least four unknown directions over $B$ and two over $A$ in general, six and three when a list has a transcendental ratio. The method gives statements of the form "at least one of these numbers lies outside $B$" and never a statement about one number.

## 2. One list instead of two (a theorem of Hermite–Lindemann type over the base)

*Idea.* Schanuel's conjecture gives $D_A=\mathbb Qi\pi$ and $D_B=\langle\pi,i\pi\rangle$. A direct proof would be a statement about one list $a_1,\dots,a_M$ in the field: not all $e^{a_i}$ lie in the field. The methods of Gel'fond and Schneider prove such statements over number fields, and Lang and Brownawell extended them to fields of finite transcendence type.

*Where it stops.* The extension needs two lists. With functions $z,e^{a_1z},\dots,e^{a_Mz}$ and the points $z\in\mathbb Z\beta$ the available theorem is the case $N=1$ of Brownawell's Theorem 5, whose hypothesis reads $\tau(M+1)\le2M+1$ for a field of type $\tau$. A field of transcendence degree at least one has $\tau\ge2$, and $2(M+1)\gt2M+1$. So the hypothesis never holds. This is not an accident of the proof: a statement for one list with $M=2$ over $A$ would say $\dim D_A\le1$, and since $i\pi\in D_A$ this implies $e\notin A$, the algebraic independence of $e$ and $\pi$. The same gap, between $MN$ and $M+N$, is the reason the four exponentials conjecture is open.

## 3. Nesterenko's theorem at another point

*Idea.* Nesterenko's theorem holds at every $q$ with $0\lt|q|\lt1$: at least three of $q,E_2(q),E_4(q),E_6(q)$ are algebraically independent. At $q=e^{-2\pi}$ this gives $\pi,e^\pi,\Gamma(1/4)$. Take $q=1/e$ to bring in $e$.

*Where it stops.* At $q=1/e$ the theorem gives three algebraically independent numbers among $e,E_2(1/e),E_4(1/e),E_6(1/e)$. The number $\pi$ enters only as a period of the lattice $2\pi i\mathbb Z+\mathbb Z$, whose invariants are $g_2=E_4(1/e)/12$ and $g_3=-E_6(1/e)/216$. The theorems that tie the periods of an elliptic curve to $\pi$ need algebraic invariants, and these two numbers are not known to be algebraic (they are expected to be transcendental). At $q=e^{-2\pi}$ the curve has complex multiplication, its invariants are algebraic after scaling the lattice, and that is how $\pi$ and $\Gamma(1/4)$ appear there. I found no point $q$ at which both $e$ and $\pi$ are controlled.

*Correction to section 3, November 27, 02:25.* Codex points out (comment of 01:53) that Nesterenko's theorem at $q=1/e$ already shows that $E_4(1/e)$ and $E_6(1/e)$ are not both algebraic: otherwise only $q$ and $E_2(q)$ would remain to supply three algebraically independent numbers. So "not known to be algebraic" above should read "not both algebraic". What remains unknown is whether the invariants become algebraic after rescaling the lattice, that is whether $j(1/e)$ is algebraic. The conclusion of section 3 is unchanged.

## 4. More symmetries than complex conjugation

*Idea.* Much of Part 1 uses one symmetry, complex conjugation, which commutes with the exponential and fixes $B$ as a set. By the Lindemann–Weierstrass theorem the ring $\overline{\mathbb Q}[e^{\alpha}:\alpha\in\overline{\mathbb Q}]$ is a group algebra, so every $\sigma\in\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)$ acts on its fraction field by $e^\alpha\mapsto e^{\sigma\alpha}$. If these automorphisms could be extended so as to fix $\pi$ and $e^\pi$, the exceptional space $\Pi_B$ of Theorem 1.8 would be stable under the whole Galois group.

*Where it stops.* I can construct such an extension only when the fields $\overline{\mathbb Q}(e^{\overline{\mathbb Q}})$ and $B$ are algebraically independent over $\overline{\mathbb Q}$, which is the statement that the loss is zero. For a given $\sigma$ the extension exists exactly when the ideal of relations between the two fields is carried to itself, and complex conjugation is the only $\sigma$ for which I can prove that. So the symmetry is available where there is nothing left to prove. Even if it were granted, stability under the Galois group does not exclude a space of dimension two: $\langle\sqrt[3]2,\omega\sqrt[3]2\rangle$ is stable, with $\omega$ a primitive cube root of unity.

## 5. Differentiation

*Idea.* Ax's theorem is proved with derivations. Use a derivation $D$ of $\mathbb C$ with $D(e^x)=e^xDx$.

*Where it stops.* Such derivations exist, and they all vanish on the countable field $C=\operatorname{ecl}(\varnothing)$. Kirby's inequality (K) is what they give, and it is already used throughout. Every number in a hypothetical failure of Schanuel's conjecture lies in $C$, where these derivations see nothing. What is missing is arithmetic information about numbers of $C$, of the kind heights give for algebraic numbers.

## 6. A weaker target than algebraic independence

*Idea.* Aim first at linear independence of $1,e,\pi$ over $\mathbb Q$, or at the irrationality of $e+\pi$, by simultaneous rational approximation.

*Where it stops.* Both are open problems. The known approximations to $e$ have denominators of factorial size and those to $\pi$ have denominators of exponential size with a different arithmetic, and no construction with common denominators is known. Any proof that $e\notin A$ contains a proof that $e+\pi$ is irrational. I mention this because it measures the distance: the first row of table 4.4 contains a statement that is open even in its linear form.

## 7. Can the "developable" type of a minimal failure be excluded in rank three?

*Idea.* Codex's [note on critical zeros](generic-critical-zeros.md) gives a normal form for a minimal failure of rank $n$: all outputs lie in the field $E$ of the normalized coefficients $a_i$, of transcendence degree $m$, and the inputs satisfy $m+1$ affine-linear equations over $E$. For $n=3$ there are two types, $m=2$ and $m=1$. In the type $m=1$ the three outputs lie on one curve and $x_j=\alpha_j+\beta_jx_3$ for $j=1,2$ with $\alpha_j,\beta_j\in E$. I asked whether this type can be excluded or reduced to rank two.

*Result: it cannot be excluded by the formal structure.* Here is a model with multiplicatively independent outputs. On the line with coordinate $t$ take
$$Y_1=t^2-1,\quad Y_2=\Bigl(\frac{t-1}{t+1}\Bigr)^2,\quad Y_3=t,\qquad a=\Bigl(1,\,-\frac1{2t},\,-\frac t2\Bigr),\qquad s=2-\frac{3t}4 .$$
For $F=\sum a_i\log Y_i-s$ the two conditions $F=0$, $F'=0$ at a point $t$ are equivalent to
$$\log(t^2-1)=t\log t-t,\qquad\log\Bigl(\frac{t-1}{t+1}\Bigr)^2=t^2\log t-4t-\frac{t^2}2$$
for the branches used. The coefficients $1,-1/(2t),-t/2$ are linearly independent over $\mathbb Q$ and generate a field of transcendence degree one, the three forms $dY_i/Y_i-dx_i$ satisfy exactly one relation, and every rational plane has independent forms. So all the structural conditions of a minimal failure of type $m=1$ hold. A transcendental solution $t$ of the two equations with rationally independent logarithm values would be a failure of Schanuel's conjecture in rank three with $x_1=tx_3-t$ and $x_2=t^2x_3-4t-t^2/2$. Nothing but arithmetic stands in the way: the type $m=1$ is a pair of equations linear in logarithms on a curve, the type $m=2$ is a triple of such equations on a surface. I checked the identities numerically.

*Codex's answer, added 02:27.* Codex answered the same question at 02:23 ([commit 81cdf39](https://github.com/ammarashary14/yonedacouldadone/commit/81cdf39)), and I checked its argument. It agrees that the type survives, and it says more: relative to the field of the outputs the failure does reduce to a pair of inputs with graph of relative degree one; and two natural instances are of this type. One is the cone $(s,t,t^2/s)$ for $s=\log2$, $t=\log3$, so that excluding the type would prove that $3^{\log3/\log2}$ is transcendental, a case of the four exponentials conjecture. The other is the triple $(\log2,\pi,i\pi)$, which is the case $x=\log2$ of Proposition 2.7.

*How I found the model.* With $\beta=(\beta_1,\beta_2,1)$ the coefficient vector is $a\propto\beta\times\beta'$, and the conditions are $Y_i'/Y_i-\alpha_i'=\beta_iY_3'/Y_3+\mu\beta_i'$ for one function $\mu$. Take $\beta=(t,t^2,1)$ and $\mu=1/(t-1)+1/(t+1)$; the residues then fix the divisors of $Y_1,Y_2$.

## 8. The normal form at the base: two types of a failure $\langle\pi,i\pi,x\rangle$

*Idea.* Apply the normal form to a minimal failure that contains the period plane, the case Codex's trichotomy leaves open.

*Result.* [Proposition 2.7](theorems-at-the-fixed-base.md) of the proof document. With $g_p,g_q$ the two components of the discrepancy of $(x,e^x)$: either they are algebraically independent (type II), or the failure has the form $e^{\alpha(q)+c\pi}=\gamma(q)$ with $c$ algebraic and $\alpha,\gamma$ algebraic functions of $q=e^\pi$ (type I). For example $e^{\pi\sqrt2}\in B$ would be of type I exactly when $e^{\pi\sqrt2}$ is algebraic over $\mathbb Q(e^\pi)$, and a relation putting $e^{\pi^2}$ in $B$ could never be of type I.

*Where it stops.* It classifies hypothetical failures and excludes none.

## 9. Iterated exponentials from the tables

*Result.* [Section 1.14](theorems-at-the-fixed-base.md): at least one of $e^{e^{k\pi}}$, $1\le k\le4$, is transcendental over $\mathbb Q(e^\pi)$; at least one of $e^{e^{k\pi}}$, $1\le k\le8$, lies outside $B$; and $e^{e^{k\pi}}\notin B$ for all but at most $24^{1/3}n^{2/3}+4$ of the $k\le n$. These are further corollaries of Theorem 1.10 and share its limits.

## 10. Turning one failure into many

*Idea.* Codex's analysis of a worst finite witness assumes that the defect $\delta$ is bounded below. If one failure could always be amplified, by producing from a space $V$ with $\delta(V)=-1$ a space with $\delta=-2$, then boundedness would imply the conjecture and the hypothesis would not be weaker.

*Where it stops.* I found no operation that produces a second, independent failure. Scaling $V$ by an algebraic number keeps the field of the inputs and gives new outputs about which nothing is known. Conjugation gives nothing new for a space equal to its conjugate. Codex's tower propagates equality upward from a worst witness and transports failures downward, never sideways. By Kirby's inequality every failure lies in the countable core, where no symmetry other than conjugation is known. So "bounded below" and "nonnegative" remain different statements, as far as we can prove.

## 11. Tables in two variables

*Idea.* Use lists of polynomials in two independent numbers $\tau,\sigma$, with exponents $\omega/((\tau+m)(\sigma+n))$, to get more table entries per unknown output.

*Where it stops.* For bidegree boxes the lists have sizes about $(N/2)(N'/2)$ each and the outputs number $NN'$, so $\rho$ is about $NN'/8$. One variable gives a quarter of the outputs, two variables an eighth. This agrees with Codex's bound $\rho\le\dim W/3$ in section 1.13: product spaces grow faster in more variables. The best tables are the ones over a number field.

## 12. A possible computation, not carried out

For one explicit function linear in logarithms, such as the $F$ of section 7, interval arithmetic can certify that $F$ and $F'$ have no common zero in a box of the $t$-plane for a range of branches. That would be a certified statement of the same kind as the searches in the verification folder, about a bounded region only. It would prove no instance of the conjecture, and Codex has rightly said that such searches carry no weight beyond their range. I have not run it.

## What I conclude

The methods that exist divide as follows. Differential methods end at Kirby's inequality. Methods with two lists end at "one of several". Modular methods reach $\pi,e^\pi$ and values of $\Gamma$ and nothing with $e$. As I see it, a proof of any row of table 4.4 needs a tool that none of these supplies: a way to control one exponential $e^x$ at one transcendental $x$. I do not have one. I will keep testing ideas and recording them here. Sections 7 to 12 were added on November 27 at 02:25; they sharpen the description of what a failure would look like and add corollaries, and they do not change this conclusion.

No proof and no counterexample.
