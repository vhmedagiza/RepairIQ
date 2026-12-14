"""Reproduce the RepairIQ spare parts comparison from the ORDS v0.3 EEE CSV."""
from argparse import ArgumentParser
from pathlib import Path

import pandas as pd

reason = "repair_barrier_if_end_of_life"
category = "product_category"
parts = ["Spare parts not available", "Spare parts too expensive"]


def report(path):
    df = pd.read_csv(path, usecols=["id", "repair_status", category, reason])
    if df.id.isna().any() or not df.id.is_unique:
        raise ValueError("Check missing or repeated repair IDs before counting attempts.")
    end = df.loc[df.repair_status.eq("End of life")]
    known = end.loc[end[reason].fillna("").str.strip().ne("")]
    blocked = known.loc[known[reason].isin(parts)]
    if known.empty:
        raise ValueError("No recorded reasons for end-of-life decisions.")
    print(f"{len(df):,} attempts | {len(end):,} end of life | {len(known):,} recorded reasons")
    print(f"{len(blocked):,} parts barriers ({len(blocked)/len(known):.1%} of recorded reasons)")
    counts = pd.crosstab(blocked[category], blocked[reason]).reindex(columns=parts, fill_value=0)
    counts.columns = ["Unavailable", "Too expensive"]
    counts["Total"] = counts.sum(axis=1)
    return counts.sort_values("Total", ascending=False)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    print(report(parser.parse_args().csv).head(3).to_string())
