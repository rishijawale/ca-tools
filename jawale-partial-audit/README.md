# Partial doubling at strength three

Computational note by Rushikesh Jawale with OpenAI Codex assistance. 30 December 2026. CC BY 4.0 for the note and computed results. The included check.py may be used and redistributed freely.

This is a request for review of derived bounds. The underlying method is established. See [Dohyeon Kim's partial Chateauneuf–Kreher recipe](https://github.com/chrispbsmolen/ca-tools/blob/a69e849b189ca7b1b1d25ebf9ed9e2aa7c239810/submissions/kimdohyeon-t3-partial-doubling-2026-12/HOW.md). The comparator is [Christopher Smolen's ca-tools](https://doi.org/10.5281/zenodo.24168008) at [revision a69e849b](https://github.com/chrispbsmolen/ca-tools/tree/a69e849b189ca7b1b1d25ebf9ed9e2aa7c239810). All published ingredients and methods retain their original authorship, recorded in the referenced table rows. This note claims no first discovery or optimality.

## Evidence

Run Python 3.10 or later with assertions enabled. Use an unmodified checkout of ca-tools at the pinned revision, with table files, arrays and certificates present.

    python check.py /path/to/ca-tools

The script reads scan.csv and writes audit.csv. All 500 candidate widths came from one partial doubling step on an earlier snapshot, e5ee0d821a17989d03fc57a8ec11738f61ae6d20, excluding the three sizes of PR 497. The scan is not exhaustive over all possible widths or constructions. At each candidate width use the smallest applicable size from ca_table.csv (counted rows), derived.csv and ca_frame.csv, including wider entries. Definitions in audit.csv:

- no_gain (308): exclude at the comparison revision, including ties.
- explicit_inputs (43): both inputs verified. Actual arrays covered by [516](https://github.com/chrispbsmolen/ca-tools/pull/516), [517](https://github.com/chrispbsmolen/ca-tools/pull/517) and [518](https://github.com/chrispbsmolen/ca-tools/pull/518). Those submissions additionally include two different widths at v=6 (225 and 10919) from a 104-column verified pair array. Output verification and priority are for the upstream repository to decide.
- affine_extension (32): verified Arhan Canli affine families (see [Canli 2026](https://doi.org/10.5281/zenodo.23839216) and the individual family records) and verified pair arrays. The script verifies the canonical family digests, dimensions, affine condition and expansion sizes. It verifies the exact pair input files, exhaustively checks their pair projections and checks the new unequal-pair requirements on the added rows. It relies on the table's previous exact checks of the original families. These are proposed derived bounds, not full arrays submitted to the normal array checker. See affine.csv for individual credits and sources.
- bound_only (117): arithmetic implications using published bounds, including cited or derived ingredients. No output arrays claimed. We have not independently checked the original literature or produced every input.

## Reproducible construction

Read v as the number of symbols, h and A as the width and size of the strength-three base, b and B as the width and size of the strength-two ingredient. The output has k columns and N rows. The prior column in scan.csv is historical; use best in audit.csv for comparison.

Set d=k-h. Require 1 ≤ d ≤ h and b ≥ d+1 if d<h, or b ≥ d if d=h. Use the first h columns of any eligible base and the required prefix of the pair array.

1. Append copies of the first d base columns, in order, to every original row. In the affine cases use the standard smc-1-affine expansion of the hashed family. Its size is the number of family rows times (v³−v), plus v shared constant rows.
2. For each pair-array row and each nonzero shift s modulo v, write its first d values. Fill any remaining original columns with its (d+1)st value. Append its first d values shifted by s modulo v.
3. Every triple from three distinct source columns is covered by the inherited rows. Those rows also cover equal values on a column and its copy together with any third value. For unequal values the difference fixes the shift. Subtract this shift from the third value if it is on another copy. The original requested value and adjusted third value are a pair on distinct coordinates of the pair array. Its coverage supplies the required row.

This proves N = A + (v−1)B suffices. All unduplicated positions coincide in the new rows, so checking one representative suffices for that part of the construction. The script uses this reduction only in the new rows. The 32 affine examples need about 51.5 GB as uncompressed text even if every symbol took just one digit. Reusing the already verified family identifiers avoids another expansion of the same base for each width.
