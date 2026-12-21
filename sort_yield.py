#!/usr/bin/env python3
"""Mass-balance and recovery yield calculator for plastic sorting lines."""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
from typing import Sequence


def compute_yield(input_kg: float, outputs: dict[str, float]) -> dict[str, object]:
    if input_kg <= 0:
        raise ValueError("Input mass must be positive.")
    recovered = sum(v for k, v in outputs.items() if k.lower() != "reject")
    rejected = outputs.get("reject", 0.0)
    accounted = recovered + rejected
    unaccounted = round(input_kg - accounted, 3)
    shares = {k: round((v / input_kg) * 100, 2) for k, v in outputs.items()}
    return {
        "input_kg": input_kg,
        "recovered_kg": round(recovered, 3),
        "rejected_kg": round(rejected, 3),
        "unaccounted_kg": unaccounted,
        "yield_pct": round((recovered / input_kg) * 100, 2),
        "reject_pct": round((rejected / input_kg) * 100, 2),
        "stream_pct": shares,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compute sorting-line mass balance.")
    parser.add_argument("--input-kg", type=float, required=True)
    parser.add_argument("--stream", action="append", required=True, metavar="NAME=KG", help="Output stream mass.")
    args = parser.parse_args(argv)
    outputs = {k.strip(): float(v) for item in args.stream for k, v in [item.split("=", 1)]}
    print(json.dumps(compute_yield(args.input_kg, outputs), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
