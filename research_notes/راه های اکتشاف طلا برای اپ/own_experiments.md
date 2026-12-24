# Own experiments: what measurably helped (22-24 December 2026)

Metric: AUC of known gold sites against the rest of their own ~20 km box, averaged over boxes; 0.5 = chance.
"Hill" = only the half of the box with the most relief, where "mines are in the hills" no longer helps.
Sites: USGS MRDS in the arid western US. All results below are from this project, not from publications.

## Result by step
| Test | Areas / sites | Result |
|---|---|---|
| App's radar lineament score | 8 / 352 | 0.55 (relief alone 0.73) |
| Sentinel-2 clay + iron | 8 / 352 | 0.49 |
| Machine learning on radar + relief | same 8, leave-one-area-out | 0.76 against 0.75: no real gain |
| One ASTER index (MgOH/chlorite) chosen on the 8 areas | first blind test, 16 / 628 | failed: hill 0.51 against 0.53 |
| Logistic model, relief + ASTER, trained on 8 | first blind test, 16 / 628 | hill 0.60 against 0.53, gain CI -0.001 to +0.128 (borderline) |
| **Same model, trained on 24, hypothesis fixed beforehand** | **second blind test, 20 / 510** | **hill 0.649 against 0.515, gain CI +0.060 to +0.215; whole box 0.716 against 0.659, CI +0.017 to +0.102** |
| Same, ignoring everything within 400 m of a site | 20 / 510 | hill 0.657 against 0.522: not caused by seeing the mine itself |

In the second blind test 54% of sites lay within 500 m of the best-scoring 10% of ground; that zone covers 26% of the area.

## Iran (model trained only on the 44 US areas, no tuning)
20 deposits with position error of 2 km or less, each in its own box; tolerance equals the position error (at least 500 m).
| | Mean rank | In the top 20% |
|---|---|---|
| Relief alone | 0.585 | 7 of 20 |
| Relief + ASTER | 0.690 (CI 0.55 to 0.81) | 11 of 20 (4 expected by chance) |

Gain +0.105, CI +0.01 to +0.20. Small and only just significant; three of the 20 are neighbouring pits at Muteh.
Good: Muteh second pit 0.98, Arabshah 0.98, Kharapeh 0.98, Sormeh 0.97.
**Missed: Zarshuran 0.16, Aghdarreh 0.17 (both large Carlin-like deposits), South Qabaqloujeh 0.13, Hired 0.41.**
A low score therefore does not mean "no gold".

## Not tested yet
Geological map units, faults, magnetics and EMIT minerals were not scored. Free, no-account ASTER covers 2000-2008 only for SWIR.
Code: scripts/aster_study. ASTER source: Planetary Computer, about 0.5 MB per scene crop, no account.
