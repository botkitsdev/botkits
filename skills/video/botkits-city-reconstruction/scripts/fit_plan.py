"""Fit an unmirrored historical plan to metric controls. Read JSON on stdin or from a file."""
import argparse
import json
import math
import sys


def pair(row):
    x, y = map(float, row)
    if not (math.isfinite(x) and math.isfinite(y)):
        raise ValueError("Non-finite coordinate")
    return complex(x, y)


def xy(z):
    return [z.real, z.imag]


def fit(data):
    controls = data["controls"]
    if len(controls) < 3:
        raise ValueError("Supply at least three controls for a redundant fit")
    pixels = [pair(row[:2]).conjugate() for row in controls.values()]
    ground = [pair(row[2:]) for row in controls.values()]
    if min(len(set(pixels)), len(set(ground))) < 3:
        raise ValueError("Need three distinct landmarks")
    p0, g0 = sum(pixels) / len(pixels), sum(ground) / len(ground)
    scale = sum((p-p0).conjugate() * (g-g0) for p, g in zip(pixels, ground)) / sum(abs(p-p0)**2 for p in pixels)
    if abs(scale) < 1e-12:
        raise ValueError("Degenerate transformation. Check orientation and correspondence")
    shift = g0 - scale * p0

    def project(row):
        return scale * pair(row).conjugate() + shift

    def residuals(rows):
        return {key: abs(project(row[:2]) - pair(row[2:])) for key, row in rows.items()}

    errors = residuals(controls)
    return {
        "formula": "east + i*north = a*(u - i*v) + b",
        "a": xy(scale), "b": xy(shift),
        "metres_per_pixel": abs(scale),
        "rotation_ccw_degrees": math.degrees(math.atan2(scale.imag, scale.real)),
        "control_residuals_m": errors,
        "control_rms_m": math.sqrt(sum(x*x for x in errors.values()) / len(errors)),
        "independent_check_errors_m": residuals(data.get("checks", {})),
        "traces_m": {k: [xy(project(p)) for p in path] for k, path in data.get("traces", {}).items()},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", nargs="?", type=argparse.FileType("r"), default=sys.stdin)
    try:
        print(json.dumps(fit(json.load(parser.parse_args().plan)), indent=2, allow_nan=False, ensure_ascii=False))
    except (ValueError, KeyError, TypeError, AttributeError, OverflowError) as exc:
        parser.error(str(exc))
