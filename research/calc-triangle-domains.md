---
id: C-TRIANGLE-DOMAINS
status: computer-assisted
statement: "For canonical six-vertex mask 30552 the P₉ enumeration yields 11 domains, nine with zero omitted isolate labels and two with one. Shapes 2 and 4 retain computational dependencies."
requires: [T-TRIANGLE-STAR, T-TRIANGLE-PATH, T-TRIANGLE-CAPACITY]
---

# Finite checks for triangular exchange holes

[Route](main-short-pairs.md) · Uses [T-TRIANGLE-STAR](thm-triangle-star.md), [T-TRIANGLE-PATH](thm-triangle-path.md), [T-TRIANGLE-CAPACITY](thm-triangle-capacity.md)

<a id="problem4-triangle-exchange-coverage"></a>

The above structure table identifies the common criteria that distinguish between shapes 2 and 4. These criteria have not been ruled out through analytic proof; therefore, this six-point tight core remains valid.**partial completion**.
The count of complete analytic proofs for the core still remains at seventeen categories and the 221 domain; additionally, two more domains that have been completely replaced are listed separately below.

The six-point norm graph mask=30552 is precisely the graph mentioned above. The original `later_domains` and the direct row selection methods independently reconstruct a complete set of P₉ named domains, totaling 11 domains in total. The number of isolated vertices omitted in these processes is as follows: zero tags in domain 9, one tag in domain 2, and two tags in domain 0. The two domains with one tag each become {Y_z,A_i,C_j} and {Y_z,A_i,C_j,C_k} after renaming; among them is j,k≠i.
Their complete P₈ family must necessarily contain Y_z; therefore, regardless of the values of the remaining P₈ rows, (TE-iso) can be excluded.
When globally reducing n≥11 to |J|=n−6≥5, the theorem is satisfied; the common representatives in the naming domains do not limit the actual number of isolated vertices. These two additional domains originate from another tight core, hence the total number is…**Seventeen complete core 221 domains, plus some 2 domains belonging to the eighteenth core, making a total of 223 named domains.** It was not claimed that all eighteen cores were completely closed.
The remaining nine naming domains cannot be simply included together based on (TE-path): An P₈ expansion within the same P₉ family may still belong to the category of open shapes. The single-row-deletion theorem now excludes shape 1, but this does not increase the total count for the complete P₉ domain.
The extension of P₈ within the same later layer domain may still fall under the shapes 2 and 4.
For codimensions four and five, computational dependencies still exist in the entire domain; in general, Conjecture Černý remains unproven.

`check_triangle_exchange.cpp` The following limited local controls are provided, none of which serve as any of the aforementioned n proofs:

- Traverse all 1098 labeled graphs with two to five vertices, as well as all 1658 row families that satisfy the two conditions Johnson; among them, the 100 row families still contain Z externally independent rows. Check each of the 5100918 row families individually to ensure that the / mapping input satisfies the conditions, and that the 357060 row families maintain the safety of all source rows G. After adding the condition that the later layer should have only one missing row in the image, the 548232 combinations all satisfy the requirement Z. Before applying the prefix condition, there are additionally 5100 cases where the support structure allows for exit; it is verified that this does not result in empty or false controls.
  Removing the no-isolated-row condition from the Johnson graph or the separation condition at the external boundary allows an exit in an explicit local negative control. Neither control supplies an automaton realizing the specified P_h.
- When there are zero to three isolated vertices, directly list all independent s sets from the graph definition and verify them against the (TE-rows) kernel.
  Among all 960 sub-row families, 78 of them are M insecure complete two-point closed families that fall exactly within the aforementioned five shapes.
  The five counts are 12, 12, 12, 24, and 18 in sequence. This is only a review of classification and does not involve testing of dynamic distances.
- For shape 3, select 0 to 2 isolated vertices; for shape 5, select 1 to 2 isolated vertices, and then iterate through all 35248174 label mappings.
  Among them, 11010 instances satisfy the condition that the kernel of G and the four source rows are in a safe state at step G, and 8030 instances meet the corresponding local prefix conditions.
  All 2950 combinations of shape 5 maintain property Z; for shape 3, there are additionally 2776 combinations that satisfy the square-non-edge condition, and all of them also maintain property Z. All support exits allowed by the 120 prefixes are excluded by the requirement that the original letter must be squared.
  The three explicit square inverse controls satisfy the row condition in one step, but gg does indeed merge with the original non-edge x₀x₁.
- `--coverage` Select and check the 11 domain from the 314 direct rows, and verify the identity of the rows in these two one-label domains on a domain-by-domain basis. This operation covers previous positioning history and does not require rerunning the original dynamic solver.

```sh
python3 run.py script scripts/problem4/check_triangle_exchange.cpp
python3 run.py script scripts/problem4/check_triangle_exchange.cpp --coverage
```

## Verification sources

- [check_triangle_exchange.cpp](../scripts/problem4/check_triangle_exchange.cpp)
