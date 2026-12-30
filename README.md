# Why falling inflation can still mean higher prices

![UK consumer prices and the October 2022 inflation peak](figure.svg)

The UK annual CPI rate peaked at **11.1% in October 2022** in this window. By December 2025 it was 3.4%. Over the same interval, the index rose from 126.2 to 140.1. That is an additional **11.01%** increase in the measured price level.

## Check the price change

A £100 basket in October 2022 scales to £100 × 140.1 / 126.2 = **£111.01** in December 2025. The 3.4% annual rate compares December 2025 with December 2024. Using it to estimate the cost since October 2022 would omit more than two years of price changes.

## Reproduction

[Monthly observations](monthly.json) contain January 2014 through December 2025, keyed by YYYY-MM. Each pair contains the index (2015 = 100) and published annual percentage change. For each month from 2015 onwards, divide the index by the same month a year earlier, subtract one and multiply by 100. Use exact calendar keys so missing months do not shift the comparison.

Across 132 matched months, the largest absolute discrepancy between the reconstructed and published rates was 0.115 percentage points. Published series have limited decimal precision. Use the official annual rate for the peak. This descriptive exercise cannot isolate causal drivers or individual living costs.

## Price levels and annual rates

The vertical marker identifies October 2022. The annual rate subsequently fell while the index ended higher. The snapshot test recomputes the report from all 144 monthly observations.

The chart can be regenerated without private records. Install the optional plotting dependency with `python -m pip install matplotlib==3.10.8` and run `python figure.py` from the repository root.

## Run locally

Use Python 3.12 in a fresh virtual environment from the repository root.

```bash
python -m unittest -v
python study.py
```

## Provenance and scope

Extension of an inflation data story. Source: Office for National Statistics, [D7BT index](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7bt/mm23) and [D7G7 annual rate](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7g7/mm23). Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
