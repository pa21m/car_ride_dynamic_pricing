"""Quick sanity check for the dynamic pricing dataset.

Usage:
  python -m src.quickcheck --data data/raw/dynamic_pricing.csv
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


REQUIRED_COLS = [
    "Number_of_Riders",
    "Number_of_Drivers",
    "Historical_Cost_of_Ride",
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=str, required=True)
    args = parser.parse_args()

    df = pd.read_csv(Path(args.data))
    print("Shape:", df.shape)
    print("Columns:", list(df.columns))

    missing = [c for c in REQUIRED_COLS if c not in df.columns]
    if missing:
        print("\nMissing required columns:", missing)
    else:
        print("\nRequired columns present ✅")

    print("\nMissing values (top 15):")
    print(df.isna().sum().sort_values(ascending=False).head(15))

    print("\nHead:")
    print(df.head(5).to_string(index=False))


if __name__ == "__main__":
    main()
