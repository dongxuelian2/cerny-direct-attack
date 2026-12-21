---
id: L-OUTPUT-HOLES
status: proved
statement: "If J₀⊆Sw for all |w|≤R then Q∖Qw⊆Q∖J₀ on this window. Under injectivity on J₀, retaining the common inputs entering the core and their auxiliary outputs suffices for exact hole updates."
requires: [D-AVOID-COMPRESS]
---

# Exact evolution of image holes with common outputs

[Route](main-five.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-common-output-hole-dynamics"></a>

**Analytic proof of dynamic lemma.** Suppose that all actual images of a certain slow set S of length ≤R contain a fixed set J₀; denote this by W=Q\J₀. Then, for each such word w, Qw also contains J₀ and can be uniquely expressed as Qw=Q\H_w, where H_w⊆W. If none of the letters collide during input in J₀, the process can be represented step by step using the aforementioned conventions: retain the W, κ common inputs that enter W as well as the κ auxiliary outputs; delete all other common inputs and their corresponding outputs. Given H⊆W, apply the finite input (W\H) together with all κ auxiliary inputs at the same time.

If the resulting image omits any auxiliary output, then the true full image must have omitted the state J₀; if all auxiliary outputs are still present, then the new gap corresponds precisely to the point W that is missing from the finite image. This is a precise determination: the deleted common inputs are always present in the current set and are responsible for generating all non-auxiliary common outputs, and these outputs have no other corresponding images. Therefore, as long as there is no omission of common outputs, all letters can be
**subset of gaps of W** The operation is upper continuous; it does not confuse auxiliary outputs with auxiliary inputs of the same name, nor does it iterate on any subset images. This scope of application differs from the general two-step identity matching in D rows.

For the eighteen-step candidates, J₀ is taken to be all the isolated vertices of P₁₁, and R=6. The actual short images obtained in the previous section satisfy the above conditions. For a letter f, starting from H_ε=∅, the full images of f, … ,f⁶ are calculated.
Every step must retain J₀. Also, by (RD1), a word of length ≤6 and corank d≥5 would compress S within twelve steps. A word of length ≤3 and d≥4 would compress it within seventeen.
Therefore, all retained letters must satisfy these requirements.

$$
 |H_{f^j}|\le3\ (1\le j\le3),\qquad
 |H_{f^j}|\le4\ (4\le j\le6).
$$

Successive images of Q under powers are nested. Once the cardinality stops decreasing, the image stabilizes. A letter satisfying these conditions therefore reaches a stable image by its fifth power, with stable corank at most four. This necessary test uses exact evolution of a finite set of holes and requires no arbitrary matching of anonymous output identities. The program applies it as an additional one-letter filter to all 257 types. The analogous, potentially stronger tests for mixed words have only partial coverage.

For the first two non-trivial seven-point fields (with standard designations 1 and mask=454524 ), check individually all 1680 permitted single-step mappings to ensure that their auxiliary outputs correspond one-to-one with the actual common inputs; in each case, the number of transitions involved is at most two. Applying this operation six times directly to the complete set of states yields results that match those obtained through the exhaustive gap determination method: 728 fields pass the test, while 952 do not. After applying this filtering process, the common distance check confirms that the value of this field returns to zero.
This single-domain control and exclusion procedure does not constitute a complete verification for the remaining 256 categories; a full comparison across all domains is provided later in the text.
