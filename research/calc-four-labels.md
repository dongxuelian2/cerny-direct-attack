---
id: C-FOUR-LABELS
status: computer-assisted
statement: "With the two signs in L-FOUR-LABELS coded by bits, the multiplier test passes in 43688 normalized cases and the quotient word of L-FOUR-QUOTIENT collapses 15808 signed star actions for 2≤s≤8. Through s=7 each of 5295 labelled trees containing edge 01 has only two proper bit colourings. For blocks of size two or three the two zero-translation return permutations fail to commute on block differences for all 256 and 1679616 pairs of bijective lifts respectively."
requires: [L-FOUR-LABELS, L-FOUR-QUOTIENT]
---

# Controls on signed components

[Map](main-deletion.md) · Uses [L-FOUR-LABELS](lem-four-labels.md)
and [L-FOUR-QUOTIENT](lem-four-quotient.md)

Run the [program](../scripts/direct_attack/check_four_labels.py)
from the repository root.

```text
python run.py script scripts/direct_attack/check_four_labels.py
```

## Coverage

* For $2\le s\le8$ let components 0 and 1 be the first joined
  pair. Normalize their $y$-bits to $0,1$ by exchanging the
  signs. Try all other $y$-bits and all $s$ multiplier bits.
  The candidate first return sends the point $(j,q)$ to
  $(h_j+q,q+b)$ with both choices of $b$, using arithmetic
  modulo two. In the multiplier argument the test function
  on the output component can be normalized to values $0,1$.
  Subtracting a constant only adds a multiple of the second
  sign to its signed pullback. Sum the pullback over both
  input signs for each $j$. The vector is proportional to
  $((-1)^{y_j})_j$ exactly for $h=y$ or its complement.
* Through $s=7$ try every choice of $s-2$ other edges among
  the unordered pairs, discard cycles, and test all $2^s$
  bit assignments. Every tree has exactly two proper ones,
  complementary to each other. Fixing edge $01$ suffices
  by relabelling. No step actions are prescribed in this test.
* On stars with edges $(0,i)$ in increasing order, give the
  center bit zero and the leaves bit one. For $2\le i<s$ the
  step $a_i$ sends component $i-1$ to $i$, preserving signs
  and fixing all other components. The last step returns to
  components $0,1$ according to the first bit and flips the
  second bit just on component $s-1$, allowing translations
  in both bits. For $a_1$ allow both translations of the
  first shear. For $a$ try all component maps into $0,1$
  except the two proper colourings and both uniform changes
  of the second bit. Select the first failed edge and run
  $a_1 L P L$ literally. Also test reachability after adding
  the two single-bit translations into components $0,1$.
  These are synthetic quotient actions. No assertion that
  they lift to minimal alphabets is needed.
* On the four outputs labelled $00,01,10,11$, the two
  permutations with zero translations have rows $0321,0312$.
  Give each output a block of $h$ copies. For each permutation
  choose the bijection from each block to its target block
  independently. For all $(h!)^8$ pairs at $h=2,3$ compare
  both products on the difference of the first two unit rows
  within the second block. They disagree in every test.
* On the [four-state sharp example](thm-rooted-two.md), check
  the two-letter sink, the explicit reset, and the shortest
  reset lengths in the full alphabet and every deletion.

## Expected output

The numeric columns are $s$, multiplier cases, trees, bit
assignments across those trees, star actions and largest
literal length used on a star. The dashes omit the tree
enumeration at $s=8$.

```text
2 8 1 4 64 7
3 32 2 16 192 10
4 128 8 128 448 13
5 512 50 1600 960 16
6 2048 432 27648 1984 19
7 8192 4802 614656 4032 22
8 32768 - - 8128 25
lifts 256 1679616
four-state threshold 7
```

The [alphabet bound](thm-rooted-two.md) is analytic. In
particular a length printed for the quotient word gives
no lower bound on the shortest reset length of that quotient.
