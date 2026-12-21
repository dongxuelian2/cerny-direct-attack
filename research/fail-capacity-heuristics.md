---
id: F-CAPACITY-HEURISTICS
status: proved
statement: "For a constant letter and a 3-cycle on Q={0,1,2}, let X={0,1} and Y={1,2}. The reachable-image capacity satisfies ρ(X)+ρ(Y)=2<4=ρ(X∪Y)+ρ(X∩Y), violating submodularity."
requires: [D-IMAGE-EXTENSION]
---

# Reachable-image capacity and extension heuristics

[Route](main-extension.md) · Uses [D-IMAGE-EXTENSION](def-image-extension.md)

| ID | Proposed statement | Status and saved obstruction |
|---|---|---|
| I1 | Every proper reachable image S has image-extension cost e(S)<=ceil(3n/2) | **REFUTED**, binary-minimal n=5: a=[0,0,2,2,4], b=[1,2,3,4,0], S={3,4}, exact cost 10. The inverse preimage must contain a larger reachable image, not merely have larger cardinality. |
| I2 | The reachable-image capacity rho is submodular | **REFUTED**, n=3 constant-plus-cycle automaton: X={0,1},Y={1,2}, rho(X)+rho(Y)=2<4=rho(X union Y)+rho(X intersect Y). |
| I3 | Every reachable image has G(S)<=n(n-\|S\|) | **REFUTED**, binary-minimal n=5: S={2,3,4}, e=8 and G=11>10; a six-state example has G=19>18. The global policy square bound remains OPEN. |
| I4 | A proper reachable-image extension of S union T image-extends S or T | **REFUTED**, state-minimal n=3 over any alphabet: a=[0,0,0],b=[1,2,1],S={1},T={2}, preimage capacities 1,1,3. |
| I5 | Averaging singleton image-policy costs gives sum_q G({q})<=n(n-1)^2 | **REFUTED**, state-minimal n=2; on every C_n the exact sum is n(n-1)^2+n(n-1)/2. Fixed-q best/worst extension policies coincide. |
| I6 | Every state-edge has G({q x})<=G({q})+1 | **REFUTED**, binary-minimal n=4: a=[0,0,1,1],b=[1,2,3,0], G(0)=2,G(1)=4, but aab resets to 1 in length 3. |
| I7 | Every nonempty subset of a proper reachable image is reachable | **REFUTED**, state-minimal n=4 over any alphabet AND in the binary permutation/unit-defect class: a=[1,0,3,2],b=[1,2,1,3], reachable {0,2,3} contains unreachable {0,3}. A separate constant-letter four-state witness is retained. An infinite binary permutation/unit-defect family has reachable Q\\{0} but unreachable Q\\{0,n-1} at every n>=6. |
| I8 | Adding a letter cannot increase the global best image policy P | **REFUTED**, state-minimal n4 over any alphabet: base a=[0,0,2,2],b=[1,3,0,2], add c=[0,0,2,1]; P=3 becomes 4, while rt=3 stays fixed. |
| I9 | Adding a unit-cost shortcut for an existing word cannot increase P | **REFUTED**, state-minimal n4 over any alphabet: a=[1,0,0,2],b=[1,2,3,0],c=b^2 a b^3 a; same 176-element monoid and all 15 images, P=4 becomes 5. The parameter family proves P_base=rt=n and P_aug>=n+1 for every n>=6, with the same length-seven word. |
| I10 | The valid anchored profile U_kappa=1+sum_(k=kappa)^(n-1) E_k is always <=the square | **REFUTED**, state-minimal n4 over any alphabet: a=[0,2,1,1],b=[2,1,3,0], kappa=2,E_2=6,E_3=3, U_kappa=10>9 but P=rt=8. |
| I11 | Complete reachability repairs e(S union T)>=min(e(S),e(T)) for a proper union | **REFUTED**, state-minimal n4 over any alphabet, already binary: a=[2,0,0,1],b=[1,2,3,0],S={0,3},T={2,3},U={0,2,3}; costs 3,3,2. All nonempty images are reachable and rho is modular. The shortest union extension aa omits state 3, so it is not a proper onto extension. |
| I12 | A uniform image-extension bound e(S)<=Cn+d with C<2 and fixed additive d can hold | **REFUTED for every C<2 and every fixed d**, by parameter families with exact maxima 2n-4 (all n>=4), 2n-2 (all n>=6) and 2n-1 (all n>=8). The same holds with o(n) additive slack. No minimal-state claim. The former C=2 OPEN status is superseded by I27/I28: EVERY fixed C,d is now REFUTED, even for binary SC irreducibly synchronizing inputs. |
