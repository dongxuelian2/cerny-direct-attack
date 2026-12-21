---
id: N-ADAPTIVE-AVERAGING
status: blocked
statement: "Without a cycle hypothesis the marking step controls records, but the return of each averaged row to an admissible low-dimensional cone with the precision in (AA6) has no general proof."
requires: [T-ROW-OBSTRUCTION, L-FIT-COUNTS, T-UNIVERSAL-RECORDS]
---

# Return to a small cone after averaging

[Route](main-records.md) · Uses [T-ROW-OBSTRUCTION](thm-row-obstruction.md), [L-FIT-COUNTS](lem-fit-counts.md), [T-UNIVERSAL-RECORDS](thm-universal-records.md)

The question for the unrestricted bound is how to restore
a sufficiently simple row after the averaging in [(Z14)](lem-record-iteration.md).
The fixed list of $b_i$ has three uses. It supplies a region
$H$ with few hits, bounds the minors in the exact fit and
puts every averaged row back into a space of controlled
dimension. Separate these requirements.

* [(AA6)](thm-row-obstruction.md) allows signed combinations and adaptive integer
  generators. Try to build them by averaging a single
  calibrated row on a small family of word images. An
  alternative is a contraction on its inverse readings with
  error proportional to the incoming error. The initial
  accuracy required to repeat the argument depends on how
  the complexity of the generator list grows.
* For the arithmetic requirement try to bound the sensitivity
  of exact small-test equations directly on each individual
  record. A bound for their total signed error leaves open
  the changes on parts of a count. The nonnegative polytope
  in [(Z5)](lem-fit-counts.md) supplies the latter estimate for fixed $k$. With
  the coordinate unit vectors as generators the determinant
  cost can grow exponentially and the final precision
  requirement increases as well.
* Check the first round separately from all later rounds.
  Its accuracy comes from the length window, whereas later
  rounds can choose the thresholds from a larger range
  after an improvement. Always keep the distribution of $v$
  independent of the test and the correction to a record
  independent of the sampled suffix.

The next independent approaches below concern the unrestricted
problem. The fixed-cycle theorem supersedes the earlier objective
of separating two proportional counts at a common period.
