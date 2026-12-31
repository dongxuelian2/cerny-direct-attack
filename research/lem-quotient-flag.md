---
id: L-QUOTIENT-FLAG
status: proved
statement: "In a minimal n-state alphabet let a rooted F preserve an equivalence with t classes on which F induces a strongly connected synchronizing DFA. Then |Σ∖F|≤n−t. At equality there is exactly one F-minimum image in each class. All F-words permuting a union of such images act by commuting permutations on that union if r(F)≥2."
requires: [D-DELETION-KERNELS, T-MINIMAL-ALPHABET, L-ROOTED-FLAG]
---

# Equality in the alphabet budget of a synchronizing quotient

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[T-MINIMAL-ALPHABET](thm-minimal-alphabet.md)
and [L-ROOTED-FLAG](lem-rooted-flag.md)

A reset on the quotient maps the whole state set into one
equivalence class. Every minimum image of $F$ lies in a single
class. Indeed prepend a quotient reset to its defining word.
This keeps the full image by minimality of its size and
puts it in one class. Every class contains such an image by
strong connectivity on the quotient and postcomposition.

Thus $\dim W(F)\ge t$ by disjoint supports, giving the count.
At equality $F$ is tight and $W(F)$ is precisely the direct
sum of the indicator lines of one minimum image per class.
A second minimum image in a class would have a proportional
indicator of equal mass and hence be the very same image.

## The permutation action at equality

Let $I$ be a union of some of these minimum images. Use rows
on $I$ as rows on $Q$ by extension by zero. Grow the complete
flag from $W(F)$ to $\mathbb R^Q$ by the strict span argument.
Every stage is invariant under $F$. Intersect each stage
with $\mathbb R^I$. The first intersection is the span $L$
of the chosen image indicators and the last is $\mathbb R^I$.
Each increase is by at most one by the dimension formula.

All the intersections are invariant under each word of $F$
permuting $I$. Such a word acts by an orthogonal map there.
Consequently these permutations preserve the individual
orthogonal differences at strict steps. Each difference is
a line. On $L^\perp$ inside $\mathbb R^I$ all these actions
therefore commute.

If $r(F)\ge2$, each point $x\in I$ belongs to a chosen
minimum image with some other point $y$. The row
$\mathbf e_x-\mathbf e_y$ lies in $L^\perp$. Any permutation
of $I$ acting trivially there must fix $x$, by its positive
coordinate. Thus the action on $L^\perp$ is faithful. All
the given permutations commute on $I$ itself.

The [application](thm-rooted-two.md) finds two noncommuting
permutations on a union of four minimum images by computing
their actions on binary differences.
