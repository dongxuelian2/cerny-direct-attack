---
id: F-ROOTED-COUNTS
status: proved
statement: "On states 0 to 4 take a=01320, b=23142, f=21234 as image rows. The alphabet is minimal and strongly connected. B={a,b} has common minimum-image set C={1,2,3}. For transport 2→1 by b and 1→2 by ba, on the common domain in C the two tests for distance at least four from state 1 after forward and inverse transport have counts zero and one."
requires: [D-DELETION-KERNELS]
---

# Equal disagreement counts fail on the common domain

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

Both $a$ and $b$ have the same kernel identifying $0,4$ alone.
They induce permutations of these four classes, with $b$ a
four-cycle. Each maps one representative of every class onto its
own image. The two images are $\{0,1,2,3\}$ and $\{1,2,3,4\}$.
Thus $B$ is strongly connected, has minimum rank four and has the
stated common set $C$. Deleting $a$ leaves two permutations on
$\{1,2,3,4\}$, while deleting $b$ leaves state $1$ isolated from
the rest. Deleting $f$ leaves $B$.

The full matrix of merging lengths is

$$
 \begin{pmatrix}
 0&5&1&2&1\\
 5&0&4&3&6\\
 1&4&0&7&3\\
 2&3&7&0&2\\
 1&6&3&2&0
 \end{pmatrix}.
$$

Indeed at each off-diagonal pair the entry exceeds the minimum
of the three successor entries by one. Following a minimizing
successor reaches the diagonal in that many steps, and no step
can decrease the entry by more than one. Thus every pair merges,
proving synchronization and hence minimality.

The shortest chosen transports $b$ and $ba$ take $2$ to $1$ and
$1$ to $2$. On $C$, $b$ takes $1,2,3$ to $3,1,4$, while $ba$
takes them to $2,1,0$. The points admitting both a forward image
in $C$ and a reverse preimage in $C$ are $1,2$. From $1$ the
two outputs are $3$ and $2$, with distances three and four
from the target state $1$. From $2$ both outputs are $1$.
Thus exactly one disagreement occurs at threshold four.

The equal-count step of the [permutation proof](lem-permutation-bands.md)
would fail even on this minimal alphabet. The
[maximum over minimum images](lem-rooted-bands.md) bounds
both orientations without requiring equality.
