# An invertible counterexample to Peng's zero-dimensional shadowing-extension question

Haobo Ma — ChronoAI Pte Ltd, Singapore  
Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore

The note answers Question 5.1 in Dekui Peng's *Shadowing in Dynamical Systems: Zero-dimensional Extensions and Inverse Limits*, arXiv:2606.14435v3, Section 5.1, page 21. It constructs a compact Hausdorff homeomorphism with shadowing and no compact Hausdorff zero-dimensional shadowing extension, even if that extension is allowed to be noninvertible. Time is one-sided and includes zero.

## Files and rebuilding

- `note.tex` is the complete LaTeX source; its bibliography is included in the file.
- `metadata.json` contains the title, creators, licence, problem identifier and formal-statement link.
- `verify.py` is a Python 3 standard-library checker.
- `SHA256SUMS.json` records the source-file byte counts and SHA-256 digests.
- `checks.json` gives the finite comparison results.

Build with Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, run `pdflatex note.tex` twice. No BibTeX step or external bibliography is needed. The source requires ordinary LaTeX packages listed in its preamble.

Check the finite encodings and source integrity:

```sh
python3 verify.py
```

## Mathematical coverage

The appendix gives the almost-disjoint-family construction, using maximal almost-disjoint families, connected colour supports and a transfinite pairing argument. Its formal counterpart is `exists_mad_no_threshold_partitioner` in:

https://github.com/the-omega-institute/trureturing/blob/af14598ecb20d5af09fc2c8243b391f4a31e85c1/D5/S3/Topology/AlmostDisjoint/ThresholdPartitionerElimination.lean

The note also gives written proofs of the compact open-map obstruction, the marked finite-language lemma, the Baire-category choice, the shadowing construction including the initial point, and the open-resolution implication. The main formal statement is `D5.S1.Dynamics.Shadowing.FreeFibreBoundary.result`, with the exact extension assertion defined as `claim`, in:

https://github.com/the-omega-institute/trureturing/blob/af14598ecb20d5af09fc2c8243b391f4a31e85c1/D5/S3/Topology/Shadowing/FreeFibreBoundary.lean

The checker compares marked graph-language encodings for every binary-labelled directed graph with zero, one or two vertices, both initial marker values, and word lengths zero through six. It removes prefixes with no infinite continuation. A separate exhaustive finite comparison covers the saturated-image identity on domains with at most three points. These finite comparisons concern encoding identities; they are not an enumeration of the infinite spaces in the existence theorem.

The tower and natural-extension argument for the homeomorphism, and the exclusion of Mittag--Leffler inverse limits of shifts of finite type as extensions, are written deductions.

## Licence

Copyright 2026 Haobo Ma and Wenlin Zhang. Creative Commons Attribution 4.0 International (CC BY 4.0), identifier `cc-by-4.0`.
