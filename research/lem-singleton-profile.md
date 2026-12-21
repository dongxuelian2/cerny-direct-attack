---
id: L-SINGLETON-PROFILE
status: proved
statement: "At (13,9,1) equality 12 the intersection of all nine-rows containing the mark and meeting the known B,C,D once is mandatory through four and isolated in P₇."
requires: [L-MANDATORY-CORE]
---

# Complete current singleton-C profile cuts

[Route](main-short-pairs.md) · Uses [L-MANDATORY-CORE](lem-mandatory-core.md)

<a id="problem4-common-block-singleton-c-profiles"></a>
<a id="problem4-common-block-singleton-c-profiles--complete-current-singleton-c-profile-cuts"></a>

At(13,9,1), ac=12, H={0,1,2} covers P5. The literal nine-set family
contains3 and meets known B,C,D once; it contains every actual image
through eight. Its intersection J is therefore mandatory through four
and isolated in P7. Removing J from H leaves K=H-J covering P5 and P2.
For singleton C={c}, each supplying preC=D is an exact preimage.
If c is outside D, |D|>=2, and K is contained in D, the common collapsing
block lemma forbids an alphabet in which every letter has preC=D.

On the full146-orbit/744-pair binary admission remaining after checkpoint
_06, the new obstruction applies to exactly these five geometric types:

|type|B|C|D|K|removed binary pairs|
|---|---|---|---|---|---|
|b1_out_c1_third5|4|5|012|012|five|
|b1_out_c2_third3|4|0|12|12|five|
|b1_out_c2_third5|4|0|125|12|five|
|b1_in_c1_third3|0|4|12|12|five|
|b1_in_c1_third5|0|4|125|12|five|

In each type the removed zero-based parent pairs are(1,7),(3,5),(3,7),
(5,7),(7,7), exactly those in which both preC columns are D. Every type
retains nine other parent pairs; no whole third geometry is removed.
Thus the binary admission falls146/744 to146/719, joint22 unchanged.
For larger alphabets the same all-letters condition is forbidden by
the uniform lemma, but a further letter with another preC column is
not excluded. All unrestricted geometric counts therefore stay fixed;
no extrema or alphabet separation follow.

The separate complete B0/C4 fourth classification admits20 geometries/
131 labels before cuts, allBoolean companions (none in these domains),
536445 outside3 masks and5757 augmented ranks. Five old all-alphabet
cuts leave15 geometries/111 labels/359 binary fourth pairs. The common
block lemma additionally removes the current binary fourth pairs whose
parent tuple has both preC=D, including all already missing D125 tuples.
An independent checker lists every survivor and exact removal count.
This does not exhaust actual transformation rows or exclude the joint.
