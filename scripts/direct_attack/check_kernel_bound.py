"""Exact comparisons for Theorems VIII and XVII in PROOF.md."""

from fractions import Fraction as F

ONE = F(1)
THIRD = F(1, 3)
FOURTH = F(1, 4)
SIXTH = F(1, 6)
MARGIN = F(1, 9000)


def thin(b, f):
    """The increasing map b -> b - P_1(b, f) in (M4)."""
    if 2 * b <= 1 - f:
        return b
    if 2 * b >= 1 + f:
        return b - f * (2 * b - 1) / b
    return b - (2 * b + f - 1)**2 / (4 * b)


def certify(box, steps, margin):
    """Use lower endpoints for the two loss bounds and upper endpoints for costs."""
    (c, d), (r, R), (t, T) = box
    k = d**2 / 2
    a = (1 + r) / 3
    g = d**2 + (1 - c**2) * (1 - 2 * a) / 2
    if t > 2 * k + g:
        return True
    # Lower bound on the saving up to m/3, without the fourth threshold.
    base = c * (1 + c) / 18 + c * (THIRD - 5 * d / 6)**2 / 2
    # Two integrated upper bounds on [m/3, alpha].
    extra = (1 - c) * R / 3 * min(T, (1 + 5 * d**2 - (1 - d**2) * R) / 6)
    fourth = 2 * T + g
    b = ONE
    for i in range(steps + 1):
        if b < a or 4 * r * max(0, t - (i + 3) * k)**3 > 3 * k * (b - a):
            return True
        if b < 2 * a:
            fourth = min(fourth, T + i * k + g)
        saved = (1 - d) * (max(0, FOURTH - fourth)**2
                           - max(0, SIXTH - fourth)**2) / 2
        if base + saved > extra + margin:
            return True
        f = 2 * (t - (i + 3) * k)
        if i == steps or f <= 0:
            break
        b = thin(b, f)
    return False


def check(left, steps, margin):
    root = ((left, F(1, 5)), (F(0), F(1, 2)), (F(0), FOURTH))
    stack = [root]
    leaves = 0
    while stack:
        box = stack.pop()
        if certify(box, steps, margin):
            leaves += 1
            continue
        widths = [w * (hi - lo) for w, (lo, hi) in zip((3, 1, 4), box)]
        axis = widths.index(max(widths))
        lo, hi = box[axis]
        mid = (lo + hi) / 2
        if hi - lo < F(1, 10**10):
            raise ArithmeticError(f"unresolved box {box}")
        for interval in ((lo, mid), (mid, hi)):
            stack.append(box[:axis] + (interval,) + box[axis + 1:])
    print(f"Verified {leaves} rational boxes with at most {steps} removals each.")


def check_doubling():
    """Check the two initial updates and the five time doublings."""
    for count, f, limit in ((10, 518, 664), (8, 1318, 501)):
        b = ONE
        for _ in range(count):
            b = thin(b, F(f, 10000))
        assert b < F(limit, 1000)
    # Each row gives the next defect lower bound, eta in thousandths and j.
    rows = ((549, 5, 500), (594, 5, 500), (632, 6, 344),
            (662, 8, 214), (671, 9, 154))
    a = F(499, 1000)
    time = F(902, 10**8)
    for target, eta, j in rows:
        eta = F(eta, 1000)
        target = F(target, 1000)
        q = 2 * (target - a + eta) + (1 - a) / 8
        assert a < target and q < 1 - a
        cap = (a + q)**2 / 2 + 2 * time
        r = a / 2 - cap
        p = (j - 1) * time + (1 - a) * (1 - eta / (1 - a))**j
        assert cap > SIXTH and 2 * r > p
        assert (r**2 - p * r - (j - 1) * time**2) / 2 > F(16, 100000)
        a = target
        time *= 2
    assert a > F(668, 1000)
    print(f"Verified both initial bounds and {len(rows)} time doublings.")


if __name__ == "__main__":
    check(F(3, 10000), 5, F(0))
    check(F(15, 10000), 8, MARGIN)
    check_doubling()
