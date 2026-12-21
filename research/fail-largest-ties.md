---
id: F-LARGEST-TIES
status: computer-assisted
statement: "For a=[0,1,2,4,3,3], b=[1,3,5,0,2,4], the largest reachable images collapsed by one letter all collapse to 3. Here P=rt=25 but W({3})=26. Six states are binary-minimal for exceeding (n−1)² this way."
requires: [T-FIBRE-ANCHOR, D-IMAGE-EXTENSION]
---

# Largest seeds, shortest ties and restricted alphabets

[Route](main-policy.md) · Uses [T-FIBRE-ANCHOR](thm-fibre-anchor.md), [D-IMAGE-EXTENSION](def-image-extension.md)

| ID | Proposed statement | Status and saved obstruction |
|---|---|---|
| I13 | A maximum-cardinality actual one-letter merge source always attains P | **REFUTED**, arbitrary-alphabet state minimum n4: P=rt=2,F_kappa=4. Binary minimum n5: P=rt=2,F_kappa=3. Full words and arrays retained. |
| I14 | All future shortest-phase ties from largest one-letter seeds stay within the square | **REFUTED**, binary minimum n6: a=[0,1,2,4,3,3],b=[1,3,5,0,2,4], only seed target 3, P=rt=25 but worst cost 26. Concrete best/worst chains checked; arbitrary-alphabet minimum not claimed. |
| I15 | Largest-seed best budget F_kappa is a fixed-factor or fixed-additive approximation to P | **REFUTED for every fixed factor/slack**, by n=6h family with P=rt=2,F_kappa=n-2. No asymptotic state-minimality claim; F_kappa<=the square remains OPEN. |
| I16 | Actual-image policy tail G decreases under inclusion | **REFUTED**, arbitrary-alphabet state minimum n4: a=[1,2,0,0],b=[3,2,0,1],G({0})=5<G({0,3})=6. |
| I17 | Allowing all inclusion-maximal images in each individual one-letter fiber preserves P | **REFUTED**, arbitrary-alphabet state minimum n5: a=[0,3,1,4,2],b=[0,1,0,4,3],c=[1,3,3,1,1],P=rt=3,F_max=4. A second n5 has 5 versus 7. Binary covers through n5 have none; binary minimum OPEN. |
| I18 | The GLOBAL best shortest-image policy P is a fixed-factor or fixed-additive approximation to rt | **REFUTED for every fixed factor/slack**, by every even n>=6 with rt=3,P=n, local max e=n-1. One transition modification restores P=3 with identical complete R and rt. No state-minimality claim; P<=the square remains OPEN. |
| I19 | Binary irreducible synchronization rescues a fixed-factor/additive approximation by global P | **REFUTED for every fixed factor/slack**: every n>=7 has two individually nonsynchronizing letters, SC,rt=3,P=n-2,max e=n-1. General parameter range 4<=j<=n-3 has P=j+1. Precise state minimum OPEN; no square failure. |
| I20 | Some reset word's rank-trajectory budget B(w) always certifies the square | **REFUTED**, arbitrary-alphabet state minimum n3: C3 has min area4,min B6>4. Every C_n,n>=3 fails, with optimal area (1/2)n^3+O(n^2) PROVED. Exact polynomial remains CONJECTURED beyond n14. |
| I21 | The last a^h can be deleted from the unit-letter cyclic-tail reset construction | **REFUTED**: already the n3,j1,h1 trimmed word ab does not reset (another length2 word does). At n4,j2,h3, proposed trimmed length3 is below exact rt5, so the numerical bound also fails. Pure cycle j0 trimming remains valid. |
| I22 | Arbitrary numbers of permutation and unitary letters preserve P=rt | **REFUTED**, PU-class state minimum n4, alphabet minimum3: a=[0,1,3,2],b=[1,2,0,3],c=[2,1,2,3],rt6,P7. Published immediate-letter greediness still holds. Full PU alphabet covers n2/3 and ordinary arrays certify the class minimum. One permutation plus arbitrary units has G=W=d(Q,S), PROVED. |
| I23 | Replacing unitary letters by arbitrary idempotents preserves e<=n-c+1 and exact all-tie policy | **REFUTED**, binary permutation/idempotent state minimum n5: a=[1,0,3,4,2],b=[0,2,2,0,0],c=2,max e5>4, with G({0,3})4<exact reaching5 and singleton G4<W5. A full-cycle/idempotent n5 has e({3,4})10>5: all unrestricted larger preimages at cost5 are unreachable. Covers n2..5 are complete for this binary class only. |
| I24 | Mutually commuting permutation letters rescue GLOBAL P=rt for PU automata | **REFUTED**, n6 with TWO commuting permutations plus two units has rt8,P9. State minimum6 ONLY for two permutations plus <=3 units, using complete labeled covers n2..5. No unrestricted commuting-class or alphabet minimum claim. The sole shortest parent of {0,1,4} costs 2+5=7 versus true reaching6. |
| I25 | Every SC synchronizing PU automaton has e(S)<=n for all proper nonempty S | **REFUTED**, state minimum5 within ALL PU alphabets. a=[1,0,3,4,2],b=[0,2,1,3,4],u=[4,1,2,3,4], S={0,3},e6,rt=P10,all31 images reachable. The odd-state family proves max e=n+1 for every odd n>=5. A finite group-basis/cut cover exhausts all alphabets n2..4. No unrestricted DFA state-minimum claim. |
| I26 | The binary signed-component stagnation lemma remains valid for three colors and rank-three initial images | **REFUTED**, SC synchronizing n6: a=[5,3,1,2,0,4],c=[2,0,3,5,4,1],b=[0,2,4,0,2,4]. For B=Qb, rainbow layers 1 and 2 have the same single component, but B a a c is the first non-rainbow triple at depth 3. Complete two-permutation/one-rank-three covers n4/5 contain no such failure; arbitrary-alphabet state minimum OPEN. The separate incidence-span lemma proves T<=n-r+1 and is unaffected. |
