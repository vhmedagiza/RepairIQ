# RepairIQ · Stock more or pay less?

**Power tools and vacuums point to different purchasing decisions.** In community repair records, unavailable parts came up more often for power tools. For vacuums, price came up more often. Coffee makers were nearly tied.

This is a reproducible excerpt from our five-person Digital Egypt Pioneers Initiative (DEPI) capstone. I worked on the Executive Overview in Power BI. This Python analysis reproduces the figures behind the spare parts comparison.

## Three categories with the most reported parts barriers

| Device | Part unavailable | Part too expensive | Total | First workshop test |
|---|---:|---:|---:|---|
| Power tools | 918 | 691 | 1,609 | Identify recurring shortages before buying stock |
| Vacuums | 742 | 811 | 1,553 | Compare quotes for safe, compatible parts |
| Coffee makers | 626 | 635 | 1,261 | Test both approaches and record the barrier |

## How to read the numbers

Each row represents one reported repair attempt. The same device may appear more than once.

- The dataset contains **416,282** attempts, including **104,321** marked end of life.
- Only **44,182** of those cases have a recorded reason. The other **60,139** are excluded from the reason breakdown.
- **19,104 ÷ 44,182 = 43.2%** of recorded reasons concern parts availability or price.

Counts reflect reporting volume. Missing reasons could change the mix, and the data alone cannot identify which part numbers to buy or how many repairs a purchase would save.

## Reproduce the comparison

Download the [October 2026 electronics CSV](https://github.com/openrepair/data/tree/d1b2ab5a7b05c96645f5d4afec7951fc912639e1) and place the extracted file next to [analyze.py](analyze.py). Run these commands in a Python environment with pip.

```sh
python -m pip install pandas
python analyze.py OpenRepairData_v0.3_aggregate_202607_eee.csv
```

The script checks attempt IDs, filters end-of-life records with documented reasons and ranks device categories by the combined count of the two parts barriers.

## Proposed pilot

Compare four weeks of normal service with four weeks of the trial at the same sites across the same categories. Allow 30 days for each eligible attempt. Compare the share completed within that window, costs and follow-up coverage. This pilot has yet to be evaluated.

## Credits

Analysis by [Ahmed Agiza](https://www.linkedin.com/in/vhmedagiza/) based on the RepairIQ team project. Data from the [Open Repair Alliance and contributing repair organizations](https://openrepair.org/open-data/downloads/), ORDS v0.3 EEE. The filtered and aggregated data in this summary are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
