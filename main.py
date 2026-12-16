#!/usr/bin/env python3
"""Kitchen candle, inspired-by Mahogany Teakwood — 240 ml.

Writes entry.txt into $MAKEFUN_OUTPUT_DIR (stdlib only).
"""
import os

ENTRY = 'Inspired-by Mahogany Teakwood, from public notes only. Makes one 240 ml candle. Weigh 200 g soy wax flakes. Fragrance oils, 16 g total (8% load): mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g. Wick: one CD-18 cotton wick, stuck to the jar centre. Melt wax in a double boiler to 75°C, remove from heat, cool to 60°C, stir in fragrance for 2 minutes. Pour slowly at 55°C, centre the wick with a pencil across the rim, cool undisturbed 24 hours. Cure 10 days before lighting for the wood notes to settle. Safety: trim wick to 5 mm before every burn, burn on a heatproof surface, never leave unattended, stop at 1 cm of wax left.'


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output" if os.path.isdir("/output") else "output"


def write_entry(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return path


def main():
    write_entry(output_dir())
    print(ENTRY)


if __name__ == "__main__":
    main()
