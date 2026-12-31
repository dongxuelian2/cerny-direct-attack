---
id: C-RANK-TWO-TREE
status: computer-assisted
statement: "For 3≤n≤7 the normalized ordered tree test below finds 3258 sequences admitting all individual steps. There are 60 choices of a sequence and two cut indices admitting all steps with the required membership constraints. In the 40 choices also admitting both support letters individually, all compatible letters fix the center of a star."
requires: [D-DELETION-KERNELS, L-RANK-TWO-TREE, L-RANK-TWO-SWITCHES, L-RANK-TWO-COMPONENTS, T-RANK-TWO-SUPPORT]
---

# Testing the two cuts on small ordered trees

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-RANK-TWO-TREE](lem-rank-two-tree.md),
[L-RANK-TWO-SWITCHES](lem-rank-two-switches.md),
[L-RANK-TWO-COMPONENTS](lem-rank-two-components.md)
and [T-RANK-TWO-SUPPORT](thm-rank-two-support.md)

Run the [Python control](../scripts/direct_attack/check_rank_two_tree.py)
with assertions enabled from the repository root.

~~~text
python run.py script scripts/direct_attack/check_rank_two_tree.py
~~~

## Coverage

Use all ordered trees on $n$ points where the first appearance
of the points uses consecutive labels, starting at zero. Sort
the two endpoints of each edge. Each order on an arbitrary tree
has such a labelling. Where two vertices first appear together,
both possible uses of their labels in later edges are retained.
Counts are of these labelled orders and can include isomorphic
choices. Add an arbitrary same-sign pair $E_k$ with repetitions
allowed, where $k=n-1$ and the signs are the tree bipartition.

For each index $1\le i\le k$, list the maps taking $E_{i-1}$
to $E_i$ and each other tree edge $E_j$ to an edge of $H_j$.
Also list maps for an extra letter preserving all the $H_j$.
The program assigns destinations to the two endpoints of each
tree edge in turn, keeping previous assignments at shared
vertices. Every vertex occurs. The tests on edges ensure
preservation of the required whole graphs by mapping paths,
since $H_j$ are increasing and $E_i$ is available from stage
$i$ onward. As a control the code checks every required graph
on every edge of that graph. Check the two component statements,
the final signs and the rank of the full matrix of endpoint counts.

For each surviving sequence, enumerate all binary cuts up to
complementation, retaining the single changes strictly before
the last step. Try both indices $d<e$ in every combination.
At each letter require the memberships for all cuts other than
its own to be fixed. A choice of the step maps exists exactly
when the individual lists are nonempty, since the edges were
fixed before these tests. Then test separately for a possible
letter $b$ preserving all $H_j$ and the second cut but changing
the first, and a letter $c$ with the opposite requirements.

## Expected counts

| $n$ | orders | admitting steps | maps in lists | sequences | with two cuts | also both letters |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 2 | 18 | 6 | 0 | 0 |
| 4 | 10 | 8 | 140 | 32 | 4 | 2 |
| 5 | 76 | 28 | 898 | 124 | 10 | 6 |
| 6 | 808 | 136 | 7386 | 640 | 18 | 12 |
| 7 | 11048 | 504 | 55656 | 2456 | 28 | 20 |

The third numeric column after $n$ counts all individual map
entries for orders admitting steps, before separating the last
maps by $E_k$. The sequence count includes $E_k$. The last
two columns count pairs of a sequence and an index pair $d,e$.
At these orders the second cut is already early in all 60 cases,
even before requiring a rank-two word over the support letters.
The general argument for a late second cut uses such a word.
In all 40 cases in the final column every step and every allowed
support letter fixes the common center. This is a control on the
conditional tree argument. It leaves the unrestricted seven-state
alphabet maximum open.
