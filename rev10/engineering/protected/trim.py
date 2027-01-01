#!/usr/bin/env -S uv run python
"""Select R112 from U1 feedback and J6 shunts from untrimmed regulator voltages."""

import csv
from itertools import pairwise, product
from pathlib import Path

TARGET = 3.371
J5_BINS = (9880, 10000, 10100, 10200)
J5_TARGET = 5.070


def j5_setting(
    vref: float, top_error: float = 0, lower_error: float = 0, meter: float = 0
) -> tuple[int, float, float]:
    """Select R112 for 5.070 V given U1 feedback and the 75 kΩ R113."""
    if not 0.5909 <= vref + meter <= 0.6091:
        raise ValueError("U1 feedback outside the selection range.")
    lower = min(
        J5_BINS, key=lambda r: abs((vref + meter) * (1 + 75000 / r) - J5_TARGET)
    )
    top = 75000 * (1 + top_error)
    actual = lower * (1 + lower_error)
    return lower, vref * (1 + top / actual), top + actual


def j5_bounds(path: Path) -> None:
    """Bound the calibrated U1 setpoint with 0.1% parts and 100 µV reading error."""
    error = 0.0001
    cuts = [0.591 - error]
    for upper, lower in pairwise(J5_BINS):
        cuts.append(2 * J5_TARGET / (2 + 75000 / upper + 75000 / lower))
    cuts.append(0.609 + error)
    with path.open("w", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(
            [
                "R112_ohm",
                "measured_min_V",
                "measured_max_V",
                "lower_bound_V",
                "upper_bound_V",
            ]
        )
        for r, left, right in zip(J5_BINS, cuts[:-1], cuts[1:], strict=True):
            assert j5_setting((left + right) / 2)[0] == r
            low = max(0.591, left - error) * (1 + 75000 * 0.999 / (r * 1.001))
            high = min(0.609, right + error) * (1 + 75000 * 1.001 / (r * 0.999))
            assert 5.025 <= low <= high <= 5.115
            out.writerow([r, *(round(v, 9) for v in (left, right, low, high))])
    print(f"Saved {path}")


# E96 values let the supplier populate one resistor per channel
VALUES = (
    100,
    102,
    105,
    107,
    110,
    113,
    115,
    118,
    121,
    124,
    127,
    130,
    133,
    137,
    140,
    143,
    147,
    150,
    154,
    158,
    162,
    165,
    169,
    174,
    178,
    182,
    187,
    191,
    196,
    200,
    205,
    210,
    215,
    221,
    226,
    232,
    237,
    243,
    249,
    255,
    261,
    267,
    274,
    280,
    287,
    294,
    301,
    309,
    316,
    324,
    332,
    340,
    348,
    357,
    365,
    374,
    383,
    392,
    402,
    412,
    422,
    432,
    442,
    453,
    464,
    475,
    487,
    499,
    511,
    523,
    536,
    549,
    562,
    576,
    590,
    604,
    619,
    634,
    649,
    665,
    681,
    698,
    715,
    732,
    750,
    768,
    787,
    806,
    825,
    845,
    866,
    887,
    909,
    931,
    953,
    976,
)
DIVIDERS = {"R710": (22600, 5050), "R711": (174, 39)}
OPTIONS = tuple(
    mantissa * decade for decade in (1, 10, 100, 1000, 10000) for mantissa in VALUES
)


def select_shunt(ref: str, measured: float) -> float:
    """Return the nominal shunt in ohms for a measured pretrim voltage magnitude."""
    upper, _ = DIVIDERS[ref]
    if not 3.21 <= measured <= 3.35:
        raise ValueError(
            "Check the untrimmed divider and reference before selecting a shunt."
        )
    return min(OPTIONS, key=lambda r: abs(measured + 0.600 * upper / r - TARGET))


def selection_bounds(path: Path) -> None:
    """Bound each E96 selection interval over continuous component and meter errors."""
    with path.open("w", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(
            [
                "site",
                "select_ohm",
                "measured_min_V",
                "measured_max_V",
                "lower_bound_V",
                "upper_bound_V",
            ]
        )
        for ref, (upper, lower) in DIVIDERS.items():
            v_min = 0.591 * (1 + upper * 0.999 / (lower * 1.001))
            v_max = 0.609 * (1 + upper * 1.001 / (lower * 0.999))
            meter = 0.001
            first, last = v_min - meter, v_max + meter
            assert 3.21 <= first < last <= 3.35
            covered = first
            for i, value in enumerate(OPTIONS[1:-1], 1):
                # Selection changes halfway between adjacent predicted voltages
                left = TARGET - 0.300 * upper * (1 / value + 1 / OPTIONS[i - 1])
                right = TARGET - 0.300 * upper * (1 / value + 1 / OPTIONS[i + 1])
                start, end = max(left, first), min(right, last)
                if end < start:
                    continue
                assert start == covered
                covered = end
                assert select_shunt(ref, (start + end) / 2) == value
                # Combine independent bounds conservatively within this bin
                low = max(v_min, start - meter) + 0.591 * upper * 0.999 / (
                    value * 1.001
                )
                high = min(v_max, end + meter) + 0.609 * upper * 1.001 / (value * 0.999)
                assert 3.355 <= low <= high <= 3.380
                out.writerow(
                    [ref, value, *(round(v, 9) for v in (start, end, low, high))]
                )
            assert covered == last
    print(f"Saved {path}")


def setting(
    ref: str,
    vref: float,
    top_error: float,
    bottom_error: float,
    trim_error: float = 0,
    meter: float = 0,
) -> tuple[float, float, float, float]:
    """Return pretrim magnitude, nominal shunt, actual magnitude and divider resistance."""
    upper, lower = DIVIDERS[ref]
    top = upper * (1 + top_error)
    bottom = lower * (1 + bottom_error)
    raw = vref * (1 + top / bottom)
    shunt = select_shunt(ref, raw + meter)
    parallel = 1 / (1 / bottom + 1 / (shunt * (1 + trim_error)))
    return raw, shunt, vref * (1 + top / parallel), top + parallel


def main() -> None:
    """Sweep reference, resistor and measurement errors at the time of calibration."""
    path = Path(__file__).resolve().parent / "verification/trim.csv"
    with path.open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(
            [
                "site",
                "reference_V",
                "upper_error",
                "lower_error",
                "shunt_error",
                "meter_error_V",
                "untrimmed_abs_V",
                "select_ohm",
                "trimmed_abs_V",
            ]
        )
        for ref in DIVIDERS:
            for v in (0.591, 0.600, 0.609):
                for errors in [(0, 0, 0, 0), *product((-0.001, 0.001), repeat=4)]:
                    before, resistance, after, _ = setting(ref, v, *errors)
                    writer.writerow(
                        [ref, v, *errors, round(before, 7), resistance, round(after, 7)]
                    )
    print(f"Saved {path}")
    selection_bounds(path.with_name("trim_limits.csv"))
    j5_bounds(path.with_name("j5_limits.csv"))


if __name__ == "__main__":
    main()
