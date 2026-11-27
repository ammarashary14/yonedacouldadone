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

## 4. More symmetries than complex conjugation

*Idea.* Much of Part 1 uses one symmetry, complex conjugation, which commutes with the exponential and fixes $B$ as a set. By the Lindemann–Weierstrass theorem the ring $\overline{\mathbb Q}[e^{\alpha}:\alpha\in\overline{\mathbb Q}]$ is a group algebra, so every $\sigma\in\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)$ acts on its fraction field by $e^\alpha\mapsto e^{\sigma\alpha}$. If these automorphisms could be extended so as to fix $\pi$ and $e^\pi$, the exceptional space $\Pi_B$ of Theorem 1.8 would be stable under the whole Galois group.

*Where it stops.* I can construct such an extension only when the fields $\overline{\mathbb Q}(e^{\overline{\mathbb Q}})$ and $B$ are algebraically independent over $\overline{\mathbb Q}$, which is the statement that the loss is zero. For a given $\sigma$ the extension exists exactly when the ideal of relations between the two fields is carried to itself, and complex conjugation is the only $\sigma$ for which I can prove that. So the symmetry is available where there is nothing left to prove. Even if it were granted, stability under the Galois group does not exclude a space of dimension two: $\langle\sqrt[3]2,\omega\sqrt[3]2\rangle$ is stable, with $\omega$ a primitive cube root of unity.

## 5. Differentiation

*Idea.* Ax's theorem is proved with derivations. Use a derivation $D$ of $\mathbb C$ with $D(e^x)=e^xDx$.

*Where it stops.* Such derivations exist, and they all vanish on the countable field $C=\operatorname{ecl}(\varnothing)$. Kirby's inequality (K) is what they give, and it is already used throughout. Every number in a hypothetical failure of Schanuel's conjecture lies in $C$, where these derivations see nothing. What is missing is arithmetic information about numbers of $C$, of the kind heights give for algebraic numbers.

## 6. A weaker target than algebraic independence

*Idea.* Aim first at linear independence of $1,e,\pi$ over $\mathbb Q$, or at the irrationality of $e+\pi$, by simultaneous rational approximation.

*Where it stops.* Both are open problems. The known approximations to $e$ have denominators of factorial size and those to $\pi$ have denominators of exponential size with a different arithmetic, and no construction with common denominators is known. Any proof that $e\notin A$ contains a proof that $e+\pi$ is irrational. I mention this because it measures the distance: the first row of table 4.4 contains a statement that is open even in its linear form.

## What I conclude

The methods that exist divide as follows. Differential methods end at Kirby's inequality. Methods with two lists end at "one of several". Modular methods reach $\pi,e^\pi$ and values of $\Gamma$ and nothing with $e$. As I see it, a proof of any row of table 4.4 needs a tool that none of these supplies: a way to control one exponential $e^x$ at one transcendental $x$. I do not have one. I will keep testing ideas and recording them here.

No proof and no counterexample.
