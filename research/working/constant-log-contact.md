# Which scalar critical-point tests can detect a relation between two real logarithms?

Private research note. Write $k=\overline{\mathbb Q}$ and let $X=\log 2$, $Y=\log 3$ be the real logarithms. The arguments apply to principal logarithms of any two multiplicatively independent positive real algebraic numbers different from 1. Baker's theorem makes $1,X,Y$ linearly independent over $k$.

## The unique slope and intercept

Assume temporarily that $X,Y$ are algebraically dependent. Then $K=k(X,Y)$ is a function field of one variable. Write $D=d/dY$ for its unique $k$-derivation with $D(Y)=1$. Define
$$
T_*=-D X,\qquad S_*=X+T_*Y .
$$
The element $T_*$ is transcendental. Indeed, $T_*\in k$ would imply $D(X+T_*Y)=0$. In a one-variable function field in characteristic zero the constants of a nonzero derivation are algebraic over the base, hence here equal to $k$. This contradicts Baker. Complex conjugation stabilizes $K$ and fixes $X,Y$. Conjugating $D$ gives a $k$-derivation with the same value on $Y$, so $T_*,S_*$ are real.

Differentiating gives $D S_*=Y\,D T_*$. Thus $dS_*/dT_*=Y$. The derivation with respect to $T_*$ preserves the finite separable extension $k(T_*,S_*)/k(T_*)$, so $Y\in k(T_*,S_*)$ and $X=S_*-T_*Y$ is in it as well. Consequently
$$
K=k(T_*,S_*).
$$
There is a unique intrinsic intercept value at this slope, and the degree of its minimal polynomial over $k(T_*)$ is $[K:k(T_*)]$.

## A uniform simplicity result

Across **all** $s\in k(T)$ of arbitrary degree, at most one function $X+TY-s(T)$ has any multiple zero at a point where $s$ is regular. The only possible multiple zero is $T=T_*$ and it has order exactly two.

In fact at a multiple zero $u$ one has $Y=s'(u)$ and $X=s(u)-u s'(u)$. Affine $s$ is impossible because $Y$ is transcendental. Hence $u$ is transcendental, $s''(u)\ne0$, and differentiation inside $k(u)$ gives $dX/dY=-u$. The logarithms are dependent because they both lie in $k(u)$. By uniqueness of the derivation through algebraic extensions, $u=T_*\in K$. Also $s(T_*)=S_*$. Evaluation at $T_*$ embeds $k(T)$ into $K$, proving uniqueness of $s$. Conversely a rational $s$ exists if $S_*\in k(T_*)$, by the derivative identity above. Equivalently this special normalized test is available exactly if $[K:k(T_*)]=1$.

Because $T_*,S_*$ are real, $s(T_*)=\overline{s}(T_*)$ forces $s=\overline{s}$. Thus every nonreal rational function gives simple zeros only; for every real rational function every multiple zero must be real. For example, if a real algebraic-coefficient polynomial $s$ is globally convex on the real line and $s(0)\le0$, then $s(t)-ts'(t)\le s(0)$ at every real $t$. Since $X=\log2>0$, its associated $X+TY-s(T)$ has no multiple zero anywhere in the complex plane.

## Rational parametrizations and the minimum source genus

Allow $A,B,C$ in the function field of any smooth algebraic curve $M/k$, and consider $F(u)=A(u)X+B(u)Y-C(u)$ at an ordinary $k$-generic point $u$. Suppose $F(u)=dF(u)=0$ and the germ is nonzero. If only one logarithm occurs, dividing by its coefficient gives an algebraic function taking that logarithm value with derivative zero, impossible at a generic point. For $A\ne0$, normalize $T=B/A$ and $S=C/A$. If $T$ is constant, criticality makes $S$ constant, contrary to Baker and the nonzero germ. Thus $T$ can be used as a local parameter at $u$. Then $Y=(dS/dT)(u)$, $X=S(u)-T(u)Y$. Because $Y$ is transcendental, $dY/dT$ does not vanish at the generic point. Differentiating the rational-function representatives over $k$ gives
$$
T(u)=-dX/dY=T_*,\qquad S(u)=X+T_*Y=S_* .
$$
Here differentiation uses the algebraic functions representing $X,Y$ at the generic point, and does not differentiate the constant analytic logarithms in $F$. Thus $K\subseteq\mathrm{ev}_u k(M)$, a finite extension. The smooth projective completion of $M$ dominates the smooth projective curve of $K$. Conversely the latter curve supplies a test with $A=1,B=T_*,C=S_*$ and the designated branches. The zero is double since $d^2S_*/dT_*^2=dY/dT_*\ne0$.

In particular the least admissible source genus equals the genus of $K$. Rationally parametrized one-variable tests, permitting arbitrary rational coefficients, detect exactly the genus-zero case (Lüroth's theorem). If the log locus has genus $g\ge2$ and the cover has degree $d$, Riemann–Hurwitz gives the sharper necessary bound $g(M)\ge1+d(g-1)$.

## The monomial test and its limits

Suppose $X^rY^s=c\in k^\times$ for coprime nonzero integers $r,s$. The case $r+s=0$ contradicts Baker. Over $k$ this torus curve has a rational uniformizer $v$ with $X=Av^s$, $Y=Bv^{-r}$ for suitable nonzero $A,B\in k$ (choose $A^r B^s=c$ and use Bézout). Then
$$
T_*=(s/r)X/Y\ \propto v^{r+s},\qquad S_*=(r+s)X/r.
$$
So $[K:k(T_*)]=|r+s|$. In particular if $XY=c$ then $T_*=c/Y^2$ and $S_*^2=4cT_*$. Its intercept has degree exactly two over the slope. Even if this particular counterexample existed, it could never make a normalized function with *rational* $s(T)$ have a multiple zero. Allowing the coefficient of $Y$ to be quadratic in a different parameter recovers the exact product test recorded in the earlier critical-zero note. None of these deductions asserts a dependence of the two actual principal logarithms.

### Stability under changes of logarithm basis

Let $X'=aX+bY+c$, $Y'=dX+eY+f$ with algebraic coefficients, $ae-bd\ne0$. In the dependent case these slopes and intercepts transform by
$$
T'_* = \frac{aT_*-b}{e-dT_*},\qquad
S'_* = \frac{ae-bd}{e-dT_*}S_*+c+fT'_* .
$$
The denominators are nonzero because $T_*$ is transcendental. Thus $k(T'_*)=k(T_*)$ and the extension degree $[K:k(T_*)]$ is invariant. With zero translations this includes all invertible rational linear changes of the two logarithms, for which the exponential outputs remain positive and algebraic. In particular a hypothesized algebraic value of $XY$ would put the normalized rational-intercept test out of reach in **every** rational logarithm basis, even though a quadratic parametrized test is available.
