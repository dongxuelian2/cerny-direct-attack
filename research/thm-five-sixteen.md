---
id: T-FIVE-SIXTEEN
status: computer-assisted
statement: "In strongly connected synchronizing DFAs with n≥11 every (n−5)-set compresses within 16."
requires: [C-SEVENTEEN-CORES, L-OUTPUT-HOLES]
---

# Sixteen steps at codimension five

[Route](main-five.md) · Uses [C-SEVENTEEN-CORES](calc-seventeen-cores.md), [L-OUTPUT-HOLES](lem-output-holes.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-five-global-sixteen"></a>

**Computational auxiliary theorem; all valid parameters, any finite alphabet.** For the strongly connected synchronizing automaton of n≥11, each set (n−5)- satisfies c(S)≤16; it is not required that S be reachable. Therefore

$$
 \boxed{F_{\rm bin}(n,n-5,r)\le F(n,n-5,r)\le\min\{n-r,16\}.}\tag{G16}
$$

Suppose c(S)≥17. The preceding reduction places every candidate among the 1,994 core types and every actual letter in its complete one-step domain. Necessary conditions include the first five full-image powers, row ranks at each layer, actual row-exit distances, pair distances through layer eleven and exit from the proper core. The actual letters project into a common signature pool. Adding all compatible signatures preserves the upper bounds and witnesses for equality of distances, so the actual distances yield one of the program's joint vectors.

The synchronizing automaton with coverage specification number 0–1993 was executed in a unified manner and completed successfully in 2401.088 seconds.
For the 17 class, since the entire set of permitted letters already contains a non-empty closed set of the tight core, these cases can be directly excluded; for the remaining 1977 class, a common distance search is performed. The total number of joint vectors that require filtering based on the early-stage tight core exit criteria is zero.
All kernels satisfy N≤10<n; therefore, the misjudgment that enclosing the entire Q implies strongly connectedness does not constitute a contradiction.
Another unified execution of `--sat-distances` also completely covered all 1994 classes and ended normally, taking 1391.929 seconds. Similarly, for the 17 closed pools, zero joint vectors were excluded. This execution shared the same letter generation, row-layer enumeration, and rank filtering techniques as the main execution; only the distance calculation between pairs of points used SAT. Therefore, it cannot be considered a completely independent implementation.

The same program assigns values to the distance between each complete row and simultaneously performs the propagation within the main interval and the rechecking of independent vertex pairs.
For the fifteen-sided domain, SAT is used; for smaller domains, variable-by-variable assignment is employed, and the counting process is performed item by item to ensure consistency.
This complete execution does not rely on the prefix used for splicing interruptions, nor is there a fixed size for the alphabet.

The complete set of single letters is used to generate a comparison covering all 1994 classes. The signatures are compared item by item with the kernel arrows to ensure consistency.
The actual output identification power control for all small step sizes has also been completed; the details of the counting and range can be found in the previous section.
The nonzero vectors for the eighteen-step candidates and positive controls from actual Černý automata ensure that an implementation which always rejects cannot pass as exclusion evidence. The next step gives the equivalent external SAT encoding and small-domain controls.
The nature of the conclusion lies in the combination of analytic reduction and the exclusion of complete finite fields; there is no formalization in the Lean framework or any independent certification.

In the case of n≤10, the original problem q=n−r≤9 and the original avoidance bound ac≤q are sufficient to complement (G16); however, this does not justify claiming that these small n possess a pure compression bound. A binary construction has already been provided to give a lower bound min(q,14):
When q≥12, [normative two-block construction](thm-two-block.md#problem4-two-block-proof) takes t=4 and p'=r+q−9≥r+3; whereas its n=r+q, s=n−5, and ac=min(q,14) are
Within the remaining valid range q=6, … ,11, q=6,7 utilizes both the single-motion point family and the double-motion point family of [construction of the first two faces](thm-first-faces.md#direct-attack-avoid-compress-sharp-faces); q=8,9,10,11 uses [construction of cocurrent intervals](thm-cofinal.md#problem4-cofinal-proof), selects g=q−6 and M=q−1, satisfies g≥2 and M≥2g, and also meets the condition of s=r+g+1=n−5.
All of them remain strongly connected, synchronized, binary, and S -reachable. Therefore, when m=5 is obtained solely using the methods discussed in this section, it follows that q≤14 is exact, q=15 is contained within [14,15], and q≥16 is contained within [14,16].
In the following text, all intervals of q≥15 are first reduced to [14,15], and then [complete fifteen-step elimination](thm-five-exact.md#problem4-five-exact-fourteen) is used to close all parameters with codimension five; the remaining exact formulas for m≥6 and q≥3m have not yet been determined.
