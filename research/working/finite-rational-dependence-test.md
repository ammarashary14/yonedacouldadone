# A degree bound for rational dependencies at paired graph points

Put \(k=\overline{\mathbb Q}\), \(J=(1/4,1/2)\), and use complex affine algebraic coordinates
\[
(X_j,A_j,Z_j)_{j=1}^n=(x_j,e^{x_j},e^{ix_j})_{j=1}^n,\qquad x_j\in J.
\]
Let \(V\) be an irreducible \(k\)-variety containing such a point, of dimension at most \(2n-1\) and degree \(D\) in these coordinates. Degree means degree of its projective closure in this ordinary affine embedding. The statement uses direct exponential coordinates; a change to tangent half-angle coordinates can change \(D\). Suppose \(V\) is not contained in any rational hyperplane of the form \(h\cdot X=0\), \(h\ne0\).

## One dependency in arbitrary dimension

Suppose that \(x_1,\ldots,x_n\) have rational rank exactly \(n-1\), with primitive integral relation vector \(h\). Suppose the graph field has transcendence degree at least \(2n-2\). This last condition holds if the paired Schanuel inequality holds for a rational basis of the actual inputs, since integral basis changes and rational powers do not alter the algebraic closure of the graph field. Then
\[
\|h\|_\infty\le (n-1)!\,D^{\,n-1}.
\]

Let \(W\) be the \(k\)-algebraic locus of the actual point. It lies in the proper hyperplane section \(V\cap\{h\cdot X=0\}\). Thus \(\dim W\le 2n-2\), with equality by hypothesis. This makes \(W\) a whole irreducible component of that section. Bézout for the projective hyperplane section gives \(\deg W\le D\).

On the normalization of the projective closure of \(W\), take the divisors of the nonzero rational functions \(A_j\) and \(Z_j\). The coefficients of these divisors have absolute value at most \(\deg W\). Indeed each coordinate function is a quotient of two non-identically-zero hyperplane sections. For a hyperplane section the sum of all its prime multiplicities weighted by the degrees of the divisors under the pulled-back hyperplane bundle is \(\deg W\). Those weights are positive integers since the normalization is finite and the pulled-back bundle is ample. Subtracting two effective divisors whose multiplicities are each in \([0,\deg W]\) gives the asserted bound.

Form an integer matrix with \(n\) columns by stacking the valuation rows from the \(A_j\) and, separately, from the \(Z_j\). Only finitely many rows are nonzero. A vector \(u\in\mathbb Z^n\) lies in its kernel exactly when both \(\prod A_j^{u_j}\) and \(\prod Z_j^{u_j}\) are constant, since a rational function of trivial divisor on a normal projective variety is constant. The constants belong to \(k\). Evaluating at the actual point gives \(e^t,e^{it}\in k\) for real \(t=u\cdot x\). If \(t\ne0\), the positive algebraic number \(e^t\ne1\) has the indicated value \(e^{it}\) as an \(i\)-th power, transcendental by Gel'fond–Schneider. Thus \(t=0\). Conversely every input relation gives both monomials identically one on the actual locus \(W\). Clearing denominators proves that the rational kernel is exactly the rational line of input relations.

Take \(n-1\) independent rows. Their signed maximal minors give an integral, nonzero kernel vector; dividing by its content produces \(h\) up to sign. Every such minor has absolute value at most \((n-1)!D^{n-1}\) by the determinant expansion. This proves the bound.

## Two paired inputs

For \(n=2\) the bound is \(D\). A direct geometric proof is also available. Write the positive slope \(x_2/x_1=a/b\) in lowest terms. If the graph field has transcendence degree at least two then \(W\) is a surface component of the slice \(bX_2-aX_1=0\), of degree at most \(D\). At least one of \(e^{x_1},e^{ix_1}\) is transcendental by Gel'fond–Schneider. Project onto both coordinates of the corresponding type. The image is dense in the irreducible binomial curve \(v^b=u^a\). Its degree is \(\max(a,b)\). The degree of the image of an affine variety under a linear projection is at most the degree of the variety (slice the source by general linear forms until it is generically finite over the image). Thus \(\max(a,b)\le D\).

It follows unconditionally that a genuine graph point on \(V\) outside the finite union of slopes \(a/b\) with \(\max(a,b)\le D\) would refute ordinary complex Schanuel. If the inputs are independent then their paired space has rank four, and the graph degree is at most three. If the slope is rational of greater height then the two-input graph has degree at most one by the argument above. Its algebraic closure equals that of \(x_1,e^{x_1},e^{ix_1}\), and the two independent inputs \(x_1,ix_1\) give a counterexample. This dichotomy reduces the rational-slope check to a finite list at this stage. It does not certify existence of the graph point.

Conversely any paired failure on two independent real inputs supplies its own actual locus, satisfies the dimensional and hyperplane hypotheses, and avoids every finite list of rational slopes. A one-real-input failure instead supplies a locus of dimension at most one for \((x,e^x,e^{ix})\).

For a concrete computational formulation of the combined paired one- and two-input problems, enumerate the varieties above over \(k\) and closed rational boxes in \(J\) or \(J^2\). In the two-input case require the box to avoid the finite list of slopes. The varieties and their dimensions, degrees, irreducibility over \(k\), and relevant rational-linear input relations can be handled by exact polynomial algebra over algebraic numbers. If an actual failing pair is independent, such an avoiding box containing its point exists; positivity on \(J\) handles one input directly. For each allowed box, the minimum over it of the sum of squared absolute polynomial residuals on the real graph is a computable nonnegative real number, by uniform interval approximation on a compact box. It is zero precisely when it contains a common graph point. Therefore failure in these two paired dimensions is expressible by an existential integer choice followed by a universal integer precision test. An oracle-free positive certificate for the last exact zero is still missing.

For \(n\ge3\), several independent rational input relations can make the actual locus smaller than a component of an individual hyperplane section. In that case the degree of the actual locus need not be bounded by this proof. No unrestricted finite search bound is asserted. For context, Kirby and Zilber studied the relation between the real Schanuel conjecture and a uniform formulation; that setting uses the real exponential alone. [Kirby and Zilber, *The Uniform Schanuel Conjecture Over the Real Numbers*](https://doi.org/10.1112/S0024609306018510)
