# Power savings from sparse counts

[All topics](../main.md) · [Node index](index-records.md)

## Target

Obtain a power saving for reset time from one word with few directed cycles, then remove the cycle hypothesis. Here $k$ counts cycles including fixed points, with arbitrary incoming trees.

## Current Result

The [Theorem XLI draft](thm-few-cycles.md) gives $\operatorname{rt}\le n^{3-\nu/1000}$ when $|g|\le n^{1-\eta}$ for fixed $0<\eta\le1$, and $k$ is fixed or $k^2\log(2k)=o(\log\log n)$. See [the explicit $\nu$](def-count-exponent.md). Independently [Theorem L](thm-exceptional-cycles.md) allows arbitrarily many other cycles on at most $n^{1-\eta}$ points in total off one main cycle and gives $n^{3-\eta^2/10000}$. Established special cases include [three cycles](thm-small-gcd-power.md) and [small common divisors on long cycles](thm-long-periods.md).

## Proof Routes

- **Direct draft argument.** Use [incidence](lem-incidence.md), [the quantitative target](lem-quantitative-fibre.md) and [suffix comparison](lem-suffix-domination.md). [First visits](lem-first-records.md) and [correcting counts](lem-fit-counts.md) feed [iteration](lem-record-iteration.md) → [the integer-cone statement](thm-integer-cone.md) → [the cycle and sink reduction](thm-few-cycles.md). Earlier period separation and numerical integration are independent.
- **Small exceptional support.** [One main cycle](thm-exceptional-cycles.md) → [the reference rank test for several cycles](prop-clean-references.md).
- **No cycle hypothesis.** [One sparse word image](thm-universal-records.md) is available. The [single-row obstruction](thm-row-obstruction.md) specifies what an adaptive replacement would require.
  The [inverse moment draft](../drafts/pr-persistent-images.md#55-one-inverse-moment-on-an-actual-image)
  reduces (AA4) to $O(\log n)$ at arbitrary diameter and
  gives one row bounded below by $1-o(1)$ on an image
  when the length budget dominates $n\Delta\log n$.

## Obstructions

Sparse records do not return an average to a small cone. A signed error on a full count does not control the change on every subcolumn. [The finite examples](calc-count-transport.md) test these distinctions.

## Next Steps

Review the first round and later rounds separately in [L-RECORD-ITERATION](lem-record-iteration.md). Keep the prefix law independent of the test and each correction independent of the sampled suffix. For the unrestricted problem try [adaptive averaging](note-adaptive-averaging.md) with a controlled number of generators.
