# ASTER study (exploratory code)

Scripts behind the ASTER result: a logistic model on ASTER mineral ratios plus relief, trained on
24 areas of the arid western US and scored on 20 unseen ones (510 USGS gold sites).

| Within the hilly half of each area | Mean AUC |
|---|---|
| Relief only | 0.515 |
| Relief + ASTER | 0.649 (gain 95% CI +0.060 to +0.215) |

The gain holds when everything within 400 m of a site is ignored (`scar.py`: 0.657 against 0.522), so
it does not come from seeing the mines themselves. Not part of the app yet.

In Iran, without retraining, 20 known deposits ranked 0.69 on average (relief alone 0.585; gain 95% CI
+0.01 to +0.20) and 11 of 20 fell in the top 20% of their box. It missed Zarshuran and Aghdarreh, two
large Carlin-like deposits (0.16 and 0.17), so a low score does not mean there is no gold.

Order: `aster_get.py`, `feat.py`/`learn2.py` (tuning), `blind.py` + `blind_eval.py` (first blind test),
`blind2.py` + `blind2_eval.py` (second), `scar.py`, `iran.py` + `iran_eval.py`. Paths are hard-coded, the first argument is a working
folder, and scikit-learn is needed. The downloaded data (270 MB) stays in `data/aster_study`, outside git.

`model.json` holds the final model (25 coefficients, trained on all 44 areas), so scoring needs neither
scikit-learn nor the training data. It was built on the 20 m grid with boxes of about 20 km; larger boxes
are untested, and the ranks it uses are relative to the box.
