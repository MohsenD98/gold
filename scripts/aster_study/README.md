# ASTER study (exploratory code)

Scripts behind the ASTER result: a logistic model on ASTER mineral ratios plus relief, trained on
24 areas of the arid western US and scored on 20 unseen ones (510 USGS gold sites).

| Within the hilly half of each area | Mean AUC |
|---|---|
| Relief only | 0.515 |
| Relief + ASTER | 0.649 (gain 95% CI +0.060 to +0.215) |

The gain holds when everything within 400 m of a site is ignored (`scar.py`: 0.657 against 0.522), so
it does not come from seeing the mines themselves. Not yet tested in Iran, and not part of the app.

Order: `aster_get.py`, `feat.py`/`learn2.py` (tuning), `blind.py` + `blind_eval.py` (first blind test),
`blind2.py` + `blind2_eval.py` (second), `scar.py`. Paths are hard-coded, the first argument is a working
folder, and scikit-learn is needed. The downloaded data (270 MB) stays in `data/aster_study`, outside git.
