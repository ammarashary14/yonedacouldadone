# Source inventory

The import includes all six Schanuel-specific saved artifacts found at setup. The notebook snapshot is version 37. It retains the preceding research record and subsequent sections on the prescribed first generator, the two real tests, single-derivative descent, arithmetic division, and higher-rank examples. The reading edition adds navigation and GitHub math delimiters. The source record and the following originals are preserved byte for byte.

| Original | Read or run |
| --- | --- |
| [Full research record](../records/Schanuel_Private_Research_Record.md) | [Reading edition](../research/chapters/README.md) |
| [Rank-two PDF](../manuscripts/Schanuel_Rank_Two.pdf) | [LaTeX](../manuscripts/Schanuel_Rank_Two.tex) |
| [Source and Möbius checker](Schanuel_Source_and_Checker.zip) | [Runnable checker](../verification/mobius/verify_mobius.py) |
| [Arithmetic checkpoint](Schanuel_Arithmetic_Checkpoint.zip) | [Extracted checker and three certificate files](../verification/arithmetic-checkpoint/) |
| [Four-input cubic certificate](Schanuel_Cubic_Relation_Check.zip) | [Extracted certificate and interval tools](../verification/four-input/) |
| [One-input verifier](../verification/one-input/Schanuel_Rank_One_Verifier.py) | [Commands and scope](../verification/README.md) |

The [checksums](SHA256SUMS) cover the six original artifacts, using paths relative to the repository root. Run `sha256sum -c archive/SHA256SUMS` from that directory. Additional independently reproduced working calculations are described in the verification guide.
