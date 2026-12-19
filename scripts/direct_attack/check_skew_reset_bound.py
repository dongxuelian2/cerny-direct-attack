"""Exact rational comparisons for the explicit reset bound in PROOF.md."""

from fractions import Fraction as F


def check() -> None:
    """Check the integration margins and all nine applications of (S10)."""
    saving = F(1, 100000)
    c0 = F(1, 10000)
    for c in [c0, F("0.3")]:
        assert c * (1 - 2 * c) * (1 - 3 * c) / 8 > saving
    assert F("0.7") ** 2 * F("0.4") / 8 > saving
    assert F("0.3") ** 2 - 2 * F("0.3") + F("0.5") < 0
    width = F("0.005")
    assert 2 * width <= F("0.3") / 16
    assert 2 * width * F("0.7") < F("0.084") ** 2
    for c in [F("0.3"), F("0.5"), F("0.7")]:
        assert min(c**2, c / 2) - (c + F("0.084")) ** 2 / 2 > F("0.016")
    assert width * F("0.016") > saving
    assert F("0.494") + width < (1 - c0) / 2
    assert width**2 / 2 > saving + c0**2 / 4

    # Bounds on the first neighbourhood comparison.
    assert c0**2 / 2 < F("6e-9") < F("8e-9") < F("9.5e-9")
    assert 2 * F("8e-9") < F("0.002") * F("0.001")
    assert 2 * F("0.092") - (1 - (1 - c0) ** 2) > F("0.183")
    assert F("0.183") / 2 - F("0.001") > F("0.090")

    # Each entry except the sample count j is given in thousandths.
    rows = [
        (90, 28, 1, 1, 1500, 6),
        (118, 38, 1, 1, 1500, 6),
        (156, 49, 1, 1, 1500, 6),
        (205, 54, 1, 1, 1500, 6),
        (259, 56, 2, 2, 1100, 7),
        (315, 56, 2, 2, 1100, 7),
        (371, 55, 3, 3, 900, 8),
        (426, 53, 3, 3, 900, 8),
        (479, 45, 6, 4, 500, 12),
    ]
    lower = F("0.090")
    upper = F("0.506")
    for i, (a, step, x, window, j, err) in enumerate(rows):
        assert F(a, 1000) == lower
        xi, w, eta, e0 = (F(y, 1000) for y in (x, window, err, step))
        h = e0 + eta
        length = F("1e-8") * F("2.01") ** i
        assert 0 < length < w
        delta = length * (w + width + 5 * length) / (w - length)
        assert 2 * xi - (j - 1) * delta > (1 - eta) ** j
        for d in [lower, upper]:
            b = 1 - d
            s = b / 2 + xi
            assert F("0.24") <= s <= F("0.494")
            assert eta < b and 2 * h + b / 8 < b
            t = d / 2 - xi - width - w - 4 * length
            assert t > (d + b / 8 + 2 * h) ** 2 / 2 > c0**2 / 2
        lower += e0
    assert lower == F("0.524") > upper
    assert F("1e-8") * F("2.01") ** len(rows) < F("0.001")
    print("Exact comparisons passed for integration, initial growth and all 9 rows.")


if __name__ == "__main__":
    check()
