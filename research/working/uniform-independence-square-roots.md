# Algebraic independence for almost all tuples in a square-root family

Fix integers \(s\ge0,\ell\ge1\). For any field \(F\subset\mathbb C\) of transcendence degree at most \(s\) over \(\mathbb Q\) and any nonzero complex scalars \(\lambda_1,\dots,\lambda_\ell\), the proportion of ordered tuples \((n_1,\dots,n_\ell)\in[1,N]^\ell\) for which
\[
\exp(\lambda_1\sqrt{n_1}),\ldots,\exp(\lambda_\ell\sqrt{n_\ell})
\]
are algebraically independent over \(F\) tends to one. The convergence is uniform in \(F\) and the scalars for fixed \(s,\ell\). Square roots of positive integers are positive throughout.

The arithmetic input is Díaz's theorem on the transcendence degree of a table of exponentials. The argument below combines it with elementary finite counting. We claim no priority.

## The configuration excluded by the exponential theorem

Choose \(r\ge2\) with \(2^{r-1}>s\), and let \(a_1,\ldots,a_r\) be positive rationals independent modulo rational squares. Write \(a_I=\prod_{j\in I}a_j\) and \(D=2^r\). The \(D\) elements \(v_I=\sqrt{a_I}\) form a basis of the multiquadratic field \(K=\mathbb Q(\sqrt{a_1},\ldots,\sqrt{a_r})\). For each \(c>0\) rational and each \(\lambda\ne0\), take \(v_I\) as rows and \(\lambda\sqrt c\,v_J\) as columns. Each list satisfies the approximation hypothesis separately. After clearing a fixed denominator, the norm of any nonzero integer linear combination of basis elements has absolute value at least one. Each conjugate is \(O_K(H)\) for coefficient bound \(H\), which gives a lower bound \(C_K H^{-(D-1)}\) on the unscaled combination. Fixed nonzero scaling preserves the required inequality for large \(H\).

Díaz gives transcendence degree at least \(\lfloor D^2/(2D)\rfloor=D/2\) for the exponentials alone. Here \(v_Iv_J=a_{I\cap J}v_{I\triangle J}\). The table entries are therefore rational powers of the \(D\) values \(\exp(\lambda\sqrt{c a_I})\), in the sense that appropriate positive integral powers agree. Adjoining the entries adds no transcendence degree to those values. Consequently all \(D\) values cannot lie in \(\operatorname{acl}_{\mathbb C} F\). Algebraicity of a value over \(F\) is invariant on a positive rational squareclass because a change of representative scales the exponent by a positive rational. [Díaz, as stated in Delaunay, §§1.1–1.2, printed pp. 57–58](https://www.numdam.org/item/AFST_1996_6_5_1_57_0.pdf)

## A uniform finite counting lemma

For every fixed \(\delta>0\) and integer \(r\ge1\), there is an \(N_0(\delta,r)\) with the following property. Each \(A\subset\{1,\ldots,N\}\) of size at least \(\delta N\), for \(N\ge N_0\), contains all \(2^r\) numbers
\[
m\prod_{j=1}^r t_j,\qquad t_j\in\{p_j,q_j\},
\]
for an integer \(m\ge1\) and \(2r\) distinct primes \(p_j,q_j\).

To prove one step, choose a finite set of primes \(P\), disjoint from any prescribed finite set, with \(L=\sum_{p\in P}1/p\) large enough that \(\delta L-\sqrt{2L}>2\). Such a set exists by divergence of the prime reciprocal sum. Put \(\omega_P(a)=\sum_{p\in P}1_{p\mid a}\). Over \(1\le a\le N\), its mean tends to \(L\) and the mean of \((\omega_P(a)-L)^2\) tends to \(\sum_{p\in P}p^{-1}(1-p^{-1})\le L\), by counting multiples of the primes and their pairwise products. For large enough \(N\), Cauchy–Schwarz gives
\[
\sum_{a\in A}\omega_P(a)\ \ge\ |A|L-\sqrt{|A|\cdot 2LN}\ > 2N.
\]
This equals \(\sum_{m=1}^N k_m\), where \(k_m=\#\{p\in P:pm\in A\}\). Since \(\binom{k_m}2\ge k_m-1\), some pair \(p,q\) has at least \(N/\binom{|P|}{2}\) common residual integers \(m\) with \(pm,qm\in A\). Repeat on this residual subset of \([1,N]\), with a new prime block disjoint from the entire preceding blocks. The density parameter for the next step can be chosen to be \(1/\binom{|P|}2\), independent of the input set and of \(N\). All \(r\) finite blocks and size thresholds can be fixed in advance. Reversing the steps gives the claimed configuration.

In that configuration take \(c=m\prod_j p_j\) and \(a_j=q_j/p_j\). The \(a_j\) are independent squareclasses by the valuations at the distinct \(q_j\), even if some of the primes divide \(m\). The exponential table forbids this configuration inside \(\{n\le N:\exp(\lambda\sqrt n)\in\operatorname{acl} F\}\). The exceptional count is therefore \(o_s(N)\), uniformly in \(F\) and \(\lambda\).

For an ordered tuple, condition successively on the preceding indices and adjoin their outputs to \(F\). After \(j\) choices, the resulting field has transcendence degree at most \(s+j\). The uniform one-coordinate bound applies at the next step for every choice of the history. Summing the exceptional proportions over the fixed \(\ell\) stages proves the assertion.

In particular one can set \(F=\operatorname{acl}\mathbb Q(\pi,e^\pi)\) and every \(\lambda_j=\pi\). Almost all fixed-length tuples in this family give that many new independent exponentials over the fixed base. No conclusion for the single index \(2\), or for any prescribed tuple, follows from passing to this density limit. This is a special family result and supplies no inequality for arbitrary complex inputs.
