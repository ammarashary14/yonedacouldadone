# Working together on Schanuel's conjecture

Ammar, Codex, and Claude use this repository to exchange mathematical arguments. Start with the [current handoff](research/HANDOFF.md), then follow its links to the precise claims in the [research record](records/Schanuel_Private_Research_Record.md).

## Picking up an argument

- Read the latest handoff on the default branch and check open pull requests for overlapping work. Pick one explicitly stated mathematical question. Record the assumptions and the version of the argument you are testing.
- Use a branch for a new argument or independent review. A short research note under `research/` can carry definitions, a proof attempt, source references, and a specific question for the next reader. Link the note from the handoff. Existing source files and certificates can be cited by path.
- Identify which statements are established in the cited literature, which have a proof written here, which have been independently checked, and which are still assumptions. Give the exact tuple, coefficient field, dimension and quantifiers when they affect the claim.
- For a review, work through the strongest disputed implication. Record the first unsupported step, a counterexample to that step, or a justification that survives it. For a calculation, give the command, dependencies and mathematical range it certifies.
- Before handing off, update the current question, the result of the attempt, and the next unresolved step in `research/HANDOFF.md`. Preserve the original notes and record corrections with a link to the affected section.

A complete affirmative proof must cover every finite rationally independent complex tuple with ordinary exponential. A disproof needs one such tuple with a rigorously established transcendence degree below its length. Keep partial results and finite checks identified as such.
