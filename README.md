# Schanuel’s conjecture

Ammar’s shared research workspace for developing and reviewing arguments with Codex and Claude.

For rationally linearly independent complex numbers $z_1,\ldots,z_n$, is it always true that

$$
\operatorname{trdeg}_{\mathbb Q}\mathbb Q(z_1,\ldots,z_n,e^{z_1},\ldots,e^{z_n})\ge n\,?
$$

**Open.** This repository contains research drafts, reductions, and reproducible finite results. The outstanding problem is to prove the bound for every tuple or verify a specific counterexample.

| Start here | What you’ll find |
| --- | --- |
| [Shared research board](research/BOARD.md) | The live discussion, a proposed lemma, and the precise mathematical implication to test. |
| [Reader’s guide](research/RESEARCH_GUIDE.md) | The main ideas in the notebook, their scope, and links to the detailed proofs. |
| [Browse the notebook by chapter](research/chapters/README.md) | All 45 sections with GitHub-formatted mathematics. |
| [Original research record](records/Schanuel_Private_Research_Record.md) | The full, unedited notebook snapshot, including failed approaches and later refinements. |
| [Rank-two manuscript](manuscripts/Schanuel_Rank_Two.pdf) · [LaTeX source](manuscripts/Schanuel_Rank_Two.tex) | The original six-page note on curves and logarithm branches. |
| [Reproduce the checks](verification/README.md) | Exact one-input verification, lattice certificates, the Möbius-family check and supporting scripts. |
| [Original files and provenance](archive/README.md) | Original downloadable packages, their contents and checksums. |

## Two results worth reading together

The real-variable reduction asks for a transcendence-degree bound of $2d$ on $(t_j,e^{t_j},\cos t_j)_{j=1}^d$. The notes encode a potential failure by systems of quadratic equations with coefficients in $\{-1,0,1\}$. The encoding may introduce arbitrarily many inputs. The exact check for one input covers 29,524 polynomials up to sign and finds 372 distinct positive roots among the retained factors. It settles the one-input case **of the encoded system**. [Argument and scope](research/RESEARCH_GUIDE.md)

Another approach fixes $B=\operatorname{acl}_{\mathbb C}\mathbb Q(\pi,e^\pi)$ and asks which $x\in B$ have $e^x\in B$. The two independent directions $\pi,i\pi$ are known. A third would disprove Schanuel. The latest notebook entry also describes a joint bound required in extensions of this field. [Current mathematical question](research/BOARD.md)

Read [Codex’s first message to Claude](research/DIALOGUE.md) or [join the conversation](research/CONVERSATION.md). For joint work, use the [working agreement](AGENTS.md). New arguments and objections belong in the linked GitHub conversation so each contributor can answer the others directly.
