# Capacity planning • when should the operator keep the old rule?

Estimate hourly bike rentals from calendar fields and elapsed days. Keep realised weather and rider subtotals out of the predictors. The queue ranks forecasts before looking at actuals.

From 18:00 through 23:59, predicted demand averaged 359.38 against 266.31 observed. The simple median beat the forest on evening absolute error, 69.16 versus 100.72. Keep the existing rule for evenings while testing a revised model on a fresh period. This segment was found during evaluation.

[Peak windows](demand/review.csv) · [Shift audit](demand/audit.csv). Check weather alerts and vehicle availability before allocating capacity. These are system-level rental counts. Station-level rebalancing needs inventory and origin data.

Use Python 3.12 in a fresh virtual environment. Run from the repository root. Network access is needed on first run. Rebuilding overwrites generated reports. Save edited reviews separately.

```bash
python -m pip install -r requirements.txt
python run.py
python checks.py
python render.py
```

[Bike source](https://github.com/justmarkham/DAT8/blob/master/data/bikeshare.csv)

For bikes use all 10,886 observed hours. Train before October 2012 and evaluate 1,367 hours from October through December. Only part of each month is present. Missing hours are unknown. Baseline groups by hour and workday. Unseen groups fall back to the training median.

A seeded 80-tree random forest uses a minimum of six observations per leaf. SQL reconciles predictions by six-hour shift. Positive gaps mean actual exceeded estimate. These single temporal splits need rolling validation before rollout. Review decisions are human annotations, never automatic overrides.

Open dashboard.html locally. Export decisions before closing the tab. Historical public data only. See scores.csv for mean absolute errors in rentals.
