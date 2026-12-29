---
id: L-PART-CONFLICTS
status: proved
statement: "Let rooted B permute m≥2 parts transitively with sink K. Each point in K can be forced as the sole point of its part in Kv by a B-word through T. For a B-word u of length ℓ set U_i=Ku∩part i. Forbid pairs from distinct domains that cannot be forced together through L≥ℓ+2T. On domains of size ≥3 call choices incompatible when their implications through two-point domains yield inconsistent choices or a forbidden pair. A section of cost L exists exactly when these large domains have a compatible selection. After removing any large domain with every compatible choice on remaining domains extendible to it, the same equivalence holds. Here sections are required to take values in the U_i."
requires: [D-DELETION-KERNELS, L-PART-IMPLICATIONS]
---

# Eliminating two-point domains from pair restrictions

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-PART-IMPLICATIONS](lem-part-implications.md)

Take the label action and sink $K$ in the statement.
Forcing $x$ by a $B$-word $v$ means that $x$ is the only
point of its part in $Kv$. The cost $T$ for single points can
always be taken as $g+n-1$ if one fibre in $K$ collapses in
$g$ letters, by following that collapse with a path in $K$.
The subsequent argument permits any common bound $T$.

## Prohibitions and implications

After the fixed suffix $u$, give each label $i$ the domain
$U_i=Ku\cap K_i$, where $K_i$ is its fibre in $K$. All are
nonempty since the labels are permuted and $K$ is closed.
For $x,y$ in distinct domains, forbid $x,y$ if no word
through $L$ over $B$ forces them together. The test allows
all such words, including ones without suffix $u$.

Whenever $x,y$ is forbidden and $y$ lies in a two-point
domain, draw an implication from $x$ to the other value
$\bar y$ of that domain. Include both directions of this
rule when applicable. Let $P(x)$ consist of $x$ and all the
values reachable by implications from $x$. Say a set of values
is consistent when it contains at most one per domain and
no forbidden pair. For two choices $x,y$ of distinct domains
of size at least three, call them incompatible precisely
when $P(x)\cup P(y)$ is inconsistent. In particular this
includes direct prohibitions. These are the only tests
retained on the large domains.

## Any short suffix certifies its forced choices

Take a word $t$ ending in $u$ of length at most $L-T$.
Then $Kt\subseteq Ku$. If $t$ forces $x$ and $x,y$ is
forbidden, $y$ cannot occur in $Kt$. Otherwise take a
predecessor of $y$ under $t$ and force it by a prefix through
$T$. Since the label action is a permutation, this forces
$y$ in the resulting image. All earlier forced values persist
because the image can only shrink and must meet every part.
This contradicts the prohibition.

Thus all implications from any forced value hold in the
**same** word $t$. All its forced values, including those of
singleton domains, form a consistent set closed under implications.
Moreover for every $x\in Ku$ there is such a word forcing it.
Prepend to $u$ a word forcing a predecessor of $x$. The
bound $\ell+T\le L-T$ ensures the extra prefix for testing
a prohibition is available.

## Sufficiency of the reduced problem

A section in the domains must satisfy the implications, so
its choices at the large domains pass all the retained tests.
Conversely, suppose one has chosen values passing all those
tests. Take the union of their sets $P(x)$, together with the
sets $P(z)$ from all singleton domains. This assignment is
consistent. Each obstruction to consistency uses at most two
of the sets, and every large choice together with all singleton
values is certified by the preceding suffix argument. The
singleton values alone are certified by $u$. The union is
closed under implications.

At an unassigned two-point domain choose either value $x$.
The set $P(x)$ is consistent by the suffix argument. If it
contains a binary value $y$ whose opposite was already assigned,
reverse the path of implications from $x$ to $y$ and take
opposites throughout. All these domains have size two. This
gives an implication path from $\bar y$ to $\bar x$ and
contradicts the previous closure. A prohibition between
an old value and any value in $P(x)$ would force just such
an opposite from the old value. Thus one can adjoin $P(x)$.
Continuing assigns all domains and proves the equivalence.

## Removing further domains

A large domain can be removed if every compatible selection
on the remaining large domains extends to it. Restore deleted
domains in reverse order. One sufficient test for removing
$i$ is
$$
 \sum_{j\ne i}\ \max_{y\in U_j}
   |\{x\in U_i:x,y\text{ incompatible}\}| < |U_i| ,
$$
where $j$ runs over the other large domains still present.
Indeed any assignment forbids fewer than all choices at $i$.
Another sufficient test is a choice at $i$ compatible with
every value of every remaining domain.

The [forest argument](thm-part-conflicts.md) needs to construct
only a selection on the remaining domains. Words used along
different branches need never be combined.
