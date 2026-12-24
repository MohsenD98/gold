# Machine-learning mineral prospectivity mapping (MPM) for gold: what predicts deposits, how well, under what validation

Compiled 22 December 2026.

**Validation labels used on every result**

| Label | Meaning |
|---|---|
| RANDOM | Train and test cells or deposits split at random. Near-duplicates leak. Treat as an upper bound. |
| SPATIAL | Spatial blocks, or a whole region/state/district held out |
| FORWARD | Tested on discoveries dated after the training cutoff, or announced after the model |
| CATALOGUE | Scored on a second deposit database covering the same ground. Not blind. |
| TRAIN | Capture of the deposits the model was fitted to |
| ? | Design not stated in the text I could read |

**Evidence tags.** [full] = the full page, paper or result table was available and the figures were extracted from it; for most MDPI and arXiv papers the extraction was done by an automated page reader, so check key figures before quoting them publicly. [abs] = abstract only (via OpenAlex). [snip] = search-engine summary only, unverified. [test] = tested from this machine on 22 Dec 2026.

**Read this first.** The sharpest evidence in Q2, Q3, Q4 and Q7 comes from three unreviewed, single-author 2026 sources: **Han 2026** (Nevada gold, about 70 training deposits), the **jopoku16 repository** (western US gold, very coarse 10-25 km grids) and the **Quebec forward test** (graphite and nickel, not gold). They agree in direction with peer-reviewed work, but none has been replicated.

---

## Q1. How well do gold prospectivity models perform, and how much is lost with spatial or blind validation?

### Takeaway
In the two gold studies that report AUC under both designs, it fell from 0.93-0.96 (random) to 0.73-0.89 (spatial). For multi-layer gold models in spatial or separate-catalogue tests, AUC ranged from 0.73 to 0.92; capture was 33-67% of known deposits in the top 5% of area and 54-84% in the top 10%. The lower half of those ranges is the safer guide, because the best scores come from tuned block sizes and restricted areas. Forward tests are rare. The best one (graphite and nickel, not gold) found that no model beat random selection for discoveries in ground without earlier recorded exploration.

### Cited Findings

**Same model, two validation designs (the most useful comparisons)**

| Study | Commodity | RANDOM | SPATIAL or stricter | Drop |
|---|---|---|---|---|
| MineTRACE, Western Australia, expert decision tree [full, arXiv] | Gold | AUC 0.925 (0.958 with far-away negatives) | 0.820 against other-commodity mineral sites; **0.730** trained in the south, tested in the north | -0.20 |
| Han 2026, eastern Great Basin, Nevada, XGBoost, 82 features [full result tables, unreviewed] | Gold (Carlin-type province) | AUC 0.949-0.955 | 0.876-0.894 with 25 km blocks | -0.06 to -0.08 |
| Yilgarn sampled weights-of-evidence, 6 layers [full] | Gold | 49.3% of points in top 5% of area | 46.8% (50 km blocks), **45.4%** (100 km), 42.1% (150 km) | -3 to -7 points |
| Kazakhstan karst bauxite, Sentinel-2 + terrain, random forest [abs, unreviewed] | **Not gold** | AUC 0.984 | ~0.84 blocks; 0.77-0.78 stricter; 0.72 (CI 0.64-0.80) per held-out deposit cluster | -0.14 to -0.26 |

- MineTRACE figures. Each test holds out 30 positive sites and 200 negatives, so there is sampling noise. Averaged over eight metals, AUC fell from 0.919 to 0.684; manganese fell to 0.257, worse than chance — [arXiv 2609.02060](https://arxiv.org/html/2609.02060)
- Han 2026 figures, read directly from the published CSV. Capture values are multiples of 1/70, so the spatial test has about 70 deposits (derived) — [greatbasin-gold-mpm results](https://github.com/tianfanghan/greatbasin-gold-mpm/blob/HEAD/results/experiment_results.csv)
- Yilgarn figures. The 7,203 positives are de-duplicated occurrence points, not deposits — [Minerals 16(6):629](https://www.mdpi.com/2075-163X/16/6/629)
- Bauxite figures. This is the closest published analogue to an app using only satellite and terrain data — [Research Square rs-10387437](https://doi.org/10.21203/rs.3.rs-10387437/v1)

**SPATIAL results for gold**
- Nevada Au-Ag, random forest + positive-unlabelled (PU) learning, 5 spatial folds, 20 km block radius + 10 km exclusion: Au AUC 0.912, average precision 0.777. Top 1/2/5/10% of area captured 27.5/42.1/66.7/84.2% of 171 gold occurrences [full] — [Minerals 16:886](https://doi.org/10.3390/min16090886)
  - Three reasons this is optimistic. Capture is counted only inside the "area of applicability" (73.1% of the study area for Au). The block size was chosen because it scored best. Occurrences mix Carlin-type, epithermal and others — [same paper](https://doi.org/10.3390/min16090886)
  - When two whole districts (Round Mountain, Tonopah) were withheld, local AUC against matched background was 0.80-0.88. The authors call this "supportive evidence rather than definitive external validation" — [same paper](https://doi.org/10.3390/min16090886)
- Han 2026, best full-fusion model with mine footprints removed: AUC 0.877, 51% of deposits in top 5% of area, 64% in top 10% [full, unreviewed] — [results CSV](https://github.com/tianfanghan/greatbasin-gold-mpm/blob/HEAD/results/experiment_results.csv)
- Same models scored on 92 separate MRDS deposits (CATALOGUE; the repository calls this "blind", but it is the same region): AUC 0.877, only 33% in top 5% and 54% in top 10% — [results CSV](https://github.com/tianfanghan/greatbasin-gold-mpm/blob/HEAD/results/experiment_results.csv)
- Leave-one-state-out across Nevada, Arizona, California, Utah (coarse screening grid): AUC 0.79/0.89/0.79/0.92 for the full model [full tables, unreviewed; the author has withdrawn one earlier reading of this project] — [results CSV](https://github.com/jopoku16/uncertainty-aware-mineral-prospectivity/blob/HEAD/results/paper9_full_geology_fault_gravity_transfer_summary.csv)

**FORWARD / blind results**
- Gold: MineTRACE scored six Western Australian gold discoveries announced 2023-2025. Five of six fell in the top 13% of the state, three in the top 10%, one near the 65th percentile. The authors say six is too few for statistics, the finds are early-stage and not resources, and high percentiles partly reflect low scores across the state [full] — [arXiv 2609.02060](https://arxiv.org/html/2609.02060)
- Not gold: Quebec graphite and nickel, trained on pre-2000 occurrences and tested on later ones [full, unreviewed preprint] — [EarthArXiv](https://doi.org/10.31223/x5sv4p)
  - Graphite capture in top 5% of area fell from 0.55-0.60 (SPATIAL, 50 km blocks) to 0.33-0.37 (FORWARD) for the main map-based models
  - "Distance to known occurrences" fell from 0.68 to 0.26
  - Nickel, where new finds stayed a median 14 km from old ones, held up better: map-based models went from 0.34-0.40 to 0.36-0.41, but the model that also used exploration-effort inputs fell from 0.66 to 0.42
  - In cells without recorded prior exploration, no model exceeded 18% capture with the main labels, "a rate not clearly different from random selection" (5% expected). One alternative label set gave 41%, but on only 17 cells

**RANDOM or weaker designs: do not use these as expectations**
- Rainy River, Ontario, orogenic gold, random forest, 83 training / 33 test occurrences: AUC 0.958 training, 0.904 test. About 80% of occurrences in 6.4% of area on the training curve; the prediction curve is weaker (paper cites 15%) [full] — [Minerals 13:1267](https://www.mdpi.com/2075-163X/13/10/1267)
- Hamissana, Sudan, gold: AUC 0.625 (Landsat-8), 0.875 (Sentinel-2), 0.875 (ASTER), 0.938 (combined). The test set is only **15 points**, and negatives were placed at least 10 km from deposits [full] — [Minerals 13:49](https://www.mdpi.com/2075-163X/13/1/49)
- Eastern Kazakhstan, Sentinel-2 gold: AUC 0.878-0.959 from 22 occurrences + 22 background points (14 test samples). The abstract says "spatial cross-validation", but the methods describe a stratified 70/30 random split [full] — [CEUR Vol-4224 Paper 16](https://ceur-ws.org/Vol-4224/Paper16.pdf)
- Mahakoshal, India, orogenic gold: AUC 0.967 (random forest) and 0.974 (XGBoost), design ? [abs] — [Geosystems and Geoenvironment 2026](https://doi.org/10.1016/j.geogeo.2026.100532)
- Siguiri Basin, Guinea, gold under laterite, hyperspectral + U-Net: AUC 0.75, top 10% of area captured 50%; "independent test data", design ? [abs] — [IEEE JSTARS 2026](https://doi.org/10.1109/jstars.2026.3683479)

### Inferences
- **Honest expectation for the app (my judgement from the tables above, not a published figure):** AUC about 0.70-0.85 and 2-6x enrichment in the top 10% where geology and geophysics layers exist. With satellite and terrain data alone, expect the low end or below (see Q2).
- Enrichment is not probability. In Han 2026, PR-AUC under spatial CV at natural prevalence is about 0.001-0.017, so nearly every high-scoring 100 m pixel is barren. Its random-split PR-AUC of 0.82 appears to use a different background ratio, so the two should not be compared.
- The size of the drop varies widely between studies and cannot be predicted in advance. The table mixes AUC with capture percentages, so do not compare drop sizes across rows. The app should measure its own drop.
- Report "x% of held-out deposits in y% of area" with a spatial split. It is more honest and easier to explain than AUC.

### Gaps
- No gold study with drilling follow-up of model targets that reports hits **and** misses was found.
- No proper gold forward test with enough discoveries for statistics was found.
- The 1999 USGS evaluation of weights of evidence for Great Basin epithermal gold ([DOI](https://doi.org/10.1023/a:1021602316101)) was blocked (403), so its numbers are missing.
- Geoscience Australia's Eastern Yilgarn map is quoted as capturing 75% of known gold in under 5% of area without using gold deposits as input [snip]. The page redirected and I could not verify it — [GA](https://pid.geoscience.gov.au/dataset/ga/150049)

---

## Q2. Which evidence layers matter most, by deposit type?

### Takeaway
Structure (faults, contacts), magnetics/gravity and host geology recur as the strongest layers across deposit types; geochemistry and alteration matter in some districts and not others. The one clean gold ablation (one unreviewed repository, about 70 deposits, Nevada) found satellite indices plus relief weak within exposed bedrock: AUC 0.58, against 0.80 for geology and geophysics.

### Cited Findings

**The cleanest ablation found: Han 2026, Nevada gold [full tables, unreviewed].** LightGBM, SPATIAL 25 km blocks, mine footprints removed — [results CSV](https://github.com/tianfanghan/greatbasin-gold-mpm/blob/HEAD/results/experiment_results.csv)

| Layers | SPATIAL AUC | Deposits in top 10% area | CATALOGUE AUC (92 MRDS) | In top 10% |
|---|---|---|---|---|
| Optical indices + topography (24) | 0.783 | 31% | 0.749 | 24% |
| AlphaEarth embeddings only (24 components) | 0.855 | 57% | 0.788 | 33% |
| USGS geology, magnetics, radiometrics, geochemistry (34) | 0.862 | 53% | 0.865 | 48% |
| Optical + topography + USGS (58) | 0.870 | 59% | 0.873 | 53% |
| Everything (82) | 0.877 | 64% | 0.877 | 54% |

- With about 70 deposits, one deposit is 1.4 points of capture. So 57% against 53% is three deposits, and 0.870 against 0.877 is within noise. The large gaps (optical + topography against the rest) are the meaningful ones.
- Exposed bedrock only (79 MRDS deposits, scored against bedrock background only): optical + topography AUC **0.58**, AlphaEarth 0.66, USGS layers 0.80, everything 0.80. Imagery added nothing once geology and geophysics were present — [stratified CSV](https://github.com/tianfanghan/greatbasin-gold-mpm/blob/HEAD/results/stratified_cover_results.csv)
- Under basin cover there were only 13 deposits, so those figures are not reliable — [same CSV](https://github.com/tianfanghan/greatbasin-gold-mpm/blob/HEAD/results/stratified_cover_results.csv)

**Orogenic gold**
- Yilgarn (contrast = strength of association): fault density 2.17, thorium 1.29, potassium 1.06, gravity 1.01, magnetics 0.76; lithology up to 1.90 after shrinkage. In SPATIAL tests, six layers gave 9.1x enrichment in the top 5%, against 6.4x for a simple unweighted overlay and 3.4x for fault density alone (nominal cutoffs; tied scores enlarge the actual areas) [full] — [Minerals 16(6):629](https://www.mdpi.com/2075-163X/16/6/629)
- Rainy River: highest importance was rock density at depth, distance to lithological contacts, mafic-intermediate volcanics, magnetic analytic signal and a named deformation zone. Folds and alteration ranked lowest, but alteration data were sparse [full] — [Minerals 13:1267](https://www.mdpi.com/2075-163X/13/10/1267)
- Mahakoshal: random forest favoured magnetics, gravity derivatives and geochemical factors. XGBoost on the same data favoured magnetics and structure and under-used geochemistry, so importance depends on the algorithm [abs] — [Geosystems and Geoenvironment 2026](https://doi.org/10.1016/j.geogeo.2026.100532)

**Epithermal gold**
- Iskut, British Columbia (18 deposits): distance to Jurassic intrusions first, then multi-element geochemical anomalies, then phyllic alteration; faults were sixth. Random forest held all deposits in 15% of area, against 50-60% for SVM (TRAIN) [full] — [Minerals 13:1073](https://www.mdpi.com/2075-163X/13/8/1073)
- Nevada epithermal subset (32 positive cells, SPATIAL): a geology + structure bundle gave AUC 0.70 (CI 0.60-0.78) against 0.60 for generic nearby-mineral features [full table, unreviewed] — [results CSV](https://github.com/jopoku16/uncertainty-aware-mineral-prospectivity/blob/HEAD/results/paper9_epithermal_geology_bundle_audit.csv)
- Hamissana, Sudan (deposit class not confirmed): lineament density ranked first or second and ASTER propylitic band ratios ranked high (RANDOM, 50 points) [full] — [Minerals 13:49](https://www.mdpi.com/2075-163X/13/1/49)

**Carlin-type and mixed Nevada Au-Ag**
- SHAP ranked distance to Quaternary faults, slip/dilation tendency and gravity/magnetic edges highest; heat flow was only permissive. No dense geochemistry was used. The authors warn that correlated layers share importance, so read it by family [full] — [Minerals 16:886](https://doi.org/10.3390/min16090886)
- Stream-sediment factor Sb-As-W-Tl-Mo-U-Au is spatially associated with Carlin-type, carbonate-hosted and low-sulfidation epithermal gold, but cannot separate them [snip] — [UNR thesis](https://scholarwolf.unr.edu/entities/thesis/4322ff60-dfc9-467d-a108-bbf90981b683)

**Intrusion-related gold**
- New Brunswick Cu-Au: SHAP selection plus an autoencoder and XGBoost performed best; the abstract gives no numbers or ranking [abs] — [Ore Geology Reviews 2026](https://doi.org/10.1016/j.oregeorev.2026.107250)

**Geochemistry is not automatically strong**
- Nevada-area stream-sediment geochemistry alone, on a ~10 km grid (spacing derived from cell coordinates): AUC 0.646 on the full map, 0.607 with fine spatial blocks, **0.541** with coarse regional holdout. This says nothing about dense local sampling, where geochemistry is a standard targeting tool [full table, unreviewed] — [results CSV](https://github.com/jopoku16/uncertainty-aware-mineral-prospectivity/blob/HEAD/results/paper9_nonleaky_ablation_summary.csv)

**Relief**
- Eastern Kazakhstan Sentinel-2 gold: the elevation model was the single most important predictor (RANDOM, 44 samples) [full] — [CEUR Paper 16](https://ceur-ws.org/Vol-4224/Paper16.pdf)

### Inferences
- **For the app:** adding free magnetics, gravity, geological maps, mapped faults and any geochemistry is worth more than any improvement in image processing. SAR lineaments are at best a proxy for the fault layer. No MPM ablation isolating SAR was found.
- "Mines are in hills" shows up in the Nevada data: 79 of 92 MRDS deposits lie on bedrock uplands, and optical + topography falls from about 0.77 over the whole area to 0.58 (same model) once deposits are compared only with other bedrock. Much of its apparent skill was separating mountains from basins.
- Elevation as the top predictor from 22 deposits (Kazakhstan) is the same warning sign. Use slope or local relief, not raw elevation, and test the model with relief removed.
- Published importance rankings differ by district, algorithm and which layers were available. They support broad family priorities, not transferable numeric weights.

### Gaps
- No quantified importance ranking for intrusion-related gold, and none for Carlin-type on its own.
- No gold study with a controlled with/without-SAR comparison.
- Global free magnetics and gravity are much coarser than the airborne surveys in these studies, so gains will be smaller than shown. I found no gold study that measures by how much.

---

## Q3. Which methods suit few positives, and how should bias be handled?

### Takeaway
With tens of deposits, simple models (weights of evidence, regularised logistic/MaxEnt, shallow random forest) perform about as well as complex ones. How negatives are drawn and how exploration bias is handled matters more than the algorithm.

### Cited Findings

**Algorithm choice makes little difference**
- Nevada gold (SPATIAL): logistic regression 0.879, LightGBM 0.906, random forest 0.912 [full] — [Minerals 16:886](https://doi.org/10.3390/min16090886)
- Lapland benchmark: results "show the advantages of simple linear models"; the paper also introduces spatial leave-pair-out CV for small samples [abs] — [Airola et al.](https://doi.org/10.1007/s10618-018-00607-x)
- Leave-state-out gold: MaxEnt-style logistic model AUC 0.80/0.90/0.88/0.93, equal to or better than the full model at 0.79/0.89/0.79/0.92 [full tables, unreviewed] — [MaxEnt CSV](https://github.com/jopoku16/uncertainty-aware-mineral-prospectivity/blob/HEAD/results/paper9_maxent_style_baseline_comparison.csv)
- Epithermal gold, 18 deposits: SVM fitted training data better (89-97% against 78%) but needed 3-4x more area to capture the deposits. The authors read this as overfitting [full] — [Minerals 13:1073](https://www.mdpi.com/2075-163X/13/8/1073)

**Positive-unlabelled learning mainly buys stability**
- Yilgarn nickel, not gold, nested 50 km blocks: XGBoost and bagged-PU XGBoost tied (ROC-AUC 0.911; PR-AUC 0.195 and 0.194). Median relative spread in the top 1% was 18% for bagged PU against 48%, and the two top zones captured 33% against 23% of positives [abs] — [Natural Resources Research 2026](https://doi.org/10.1007/s11053-026-10778-w)
- Han 2026 gold: PU-XGBoost 0.876 against plain XGBoost 0.876, no gain in AUC [full] — [results CSV](https://github.com/tianfanghan/greatbasin-gold-mpm/blob/HEAD/results/experiment_results.csv)

**Negative sampling changes the map**
- Redrawing background points 25 times: top-10% target maps overlapped only 54-68% (mean Jaccard), and California AUC ranged from 0.71 to 0.83 [full table, unreviewed] — [results CSV](https://github.com/jopoku16/uncertainty-aware-mineral-prospectivity/blob/HEAD/results/paper9_pu_sampling_sensitivity.csv)
- Negatives far from deposits inflate scores: MineTRACE gold scored 0.958 with far-random negatives against 0.820 with non-gold mineral sites as negatives [full] — [arXiv 2609.02060](https://arxiv.org/html/2609.02060)
- Random negatives create "label crossover", which artificially shrinks the prospective area and raises variance; two rounds of recursive relabelling were enough in the Canadian graphite case [abs] — [Natural Resources Research 2025](https://doi.org/10.1007/s11053-025-10510-0)
- Yilgarn: widening the exclusion buffer around deposits from 0 to 10 km inflated contrasts by 2.4-38.5%; the authors used no buffer [full] — [Minerals 16(6):629](https://www.mdpi.com/2075-163X/16/6/629)

**Known-mine and exploration-effort bias, measured**
- Mine footprints: moving training pixels off mined ground cut optical + topography capture in the top 10% from 54% to 31% (XGBoost; AUC 0.833 to 0.774). Geology/geophysics barely moved (0.856 to 0.857). Imagery was partly detecting mines [full] — [results CSV](https://github.com/tianfanghan/greatbasin-gold-mpm/blob/HEAD/results/experiment_results.csv)
- One distance almost equals a full model: **distance to the nearest non-gold mineral record** gave leave-state-out AUC 0.78/0.82/0.94/0.77 (mean 0.83), against 0.79/0.89/0.79/0.92 (mean 0.85) for the full 164-feature model. The author uses it as a stand-in for "somebody recorded something here" [full table and script, unreviewed] — [results CSV](https://github.com/jopoku16/uncertainty-aware-mineral-prospectivity/blob/HEAD/results/paper9_exploration_bias_control.csv)
  - Scale warning: these are coarse cells (about 25 km apart, derived) and 31% of Nevada cells count as gold-positive. The result applies to regional screening and does not transfer directly to 100-250 m targeting.
  - Part of that signal may be real geology, since metals share mineral belts. A follow-up test tried to separate the two: distance to geologically *less relevant* records still gave mean AUC 0.735, against 0.780 for critical-mineral records — [discriminator JSON](https://github.com/jopoku16/uncertainty-aware-mineral-prospectivity/blob/HEAD/results/paper9_survey_effort_discriminator.json)
- Correcting for effort is not a guaranteed fix: in the Quebec forward test, holding effort constant never clearly improved graphite capture and consistently reduced nickel capture [full, unreviewed] — [EarthArXiv](https://doi.org/10.31223/x5sv4p)
- Ecology's standard remedy is a "target-group background": draw background from places surveyed with the same bias. It helps when bias is strong, but can overcorrect [snip] — [Phillips et al. 2009](https://www.whoi.edu/cms/files/Phillips_EcolApp_2009_53454.pdf), [Barber et al.](https://nottingham-repository.worktribe.com/output/6791087/target-group-backgrounds-prove-effective-at-correcting-sampling-bias-in-maxent-models)

**Isolation forest / one-class**
- Feizabad, NE Iran, polymetallic: a deep isolation forest beat a standard isolation forest on the success-rate curve, using 14 layers and no training deposits [abs, no numbers in abstract] — [Minerals 14:1015](https://doi.org/10.3390/min14101015)

### Inferences
**Suggested design for a small local app:**

1. **Default (no local deposits needed):** a transparent weighted overlay or fuzzy score by deposit type, with each layer's contribution shown. In the Yilgarn an unweighted overlay still gave 6.4x enrichment.
2. **With at least ~20-30 known occurrences of one deposit type in the region:** weights of evidence or regularised logistic/MaxEnt first, plus a shallow random forest, averaged over 25-100 background draws. The 20-30 figure is my judgement from the study sizes above, not a published threshold.
3. **Background points:** combine random ground with *other-commodity* mineral occurrences. The second group tests "gold against mineral" instead of "explored against unexplored".
4. **Mask disturbed ground** (mine polygons, roads, built-up) and take each mine's features from the nearest undisturbed pixels.
5. **Always run two dumb baselines:** distance to known gold occurrences, and distance to (or density of) *any* mineral record or road. If the model does not beat them, say so in the app.
6. **Validate** with spatial blocks at least as large as deposit clusters (published choices: 25-100 km), report capture at 1/5/10% of area, and hold out one whole district.
7. **Show three maps:** relative rank, disagreement between runs, and an "outside training conditions" mask. Never label the score "probability of gold".
8. **Avoid** CNNs, U-Nets and transformers for this data size.

### Gaps
- No prospectivity study that directly measures road or outcrop bias was found; only mine-footprint and recorded-site bias are quantified above. The road/outcrop argument rests on the ecology analogue.
- Fuzzy-logic gold results (e.g. [northern Finland](https://doi.org/10.1016/j.oregeorev.2019.04.002)) exist, but no numbers were extracted.
- MaxEnt gold papers from China ([Hezuo-Meiwu](https://doi.org/10.1007/s11053-018-9425-0), [Tangbale-Hatu](https://doi.org/10.1016/j.oregeorev.2017.04.029)) have no open abstract, so no numbers were taken.
- No controlled study of the minimum number of gold deposits needed was found.

---

## Q4. Satellite foundation models and embeddings: do they help find minerals, and can they be read freely?

### Takeaway
In the one controlled gold test (one unreviewed repository, about 70 deposits, Nevada), AlphaEarth embeddings beat hand-made image indices but added almost nothing on top of geology and geophysics. "Find places that look like known mines" similarity search was at or near chance level. Access is excellent: AlphaEarth, TESSERA and Clay embeddings are all readable without an account under open licences.

### Cited Findings

**Measured use in mineral exploration**
- **AlphaEarth, gold, Nevada** (SPATIAL, mine footprints removed) [full, unreviewed; manuscript described as submitted to Earth Science Informatics] — [results CSV](https://github.com/tianfanghan/greatbasin-gold-mpm/blob/HEAD/results/experiment_results.csv)
  - Embeddings alone 0.855 against 0.783 for optical + topography
  - Adding embeddings to everything else: 0.870 to 0.877
  - Zero-training cosine similarity to known deposits: AUC **0.42-0.44** on held-out blocks (worse than random) and 0.53-0.63 on the separate MRDS deposits (weak)
- **AlphaEarth, copper, Tuwu belt, China:** transformer on embeddings, macro AUC above 0.98, and better than raw Landsat-8. Design ?; one small belt with known deposits, so likely optimistic [abs] — [Ore Geology Reviews 2026](https://doi.org/10.1016/j.oregeorev.2026.107404)
- **AlphaEarth, alteration mapping, same belt:** AUC 0.975 stage one; adding Landsat to embeddings gave little [abs] — [Ore Geology Reviews 2026](https://doi.org/10.1016/j.oregeorev.2026.107590)
- **Isometric autoencoder, gold:** image accuracy 0.73 ± 0.13 against 0.55 for raw Sentinel-2. Only 63 images; negatives are random land worldwide; about 12 test images per split; no geographic holdout. This is "gold site against anywhere", not prospectivity [full] — [arXiv 2602.06748](https://arxiv.org/html/2602.06748v1)
- **GFM4MPM (SRI), Zn-Pb, not gold:** self-supervised model AUROC 96.8 against 97.7 for gradient boosting on one deposit type; better on the other (99.4 against 97.5). RANDOM 80/10/10. Its real strength was missing inputs: with half the features dropped, F1 was 80 against 12 for boosting [full] — [arXiv 2406.12756](https://arxiv.org/html/2406.12756v1)
- Prithvi-EO, Clay, TerraMind, OlmoEarth, TESSERA: **no published mineral-prospectivity result with numbers was found.**

**Free access, tested from this machine on 22 Dec 2026**

| Dataset | Access without account | Licence | Form | Practical cost |
|---|---|---|---|---|
| AlphaEarth COGs, Google bucket | Yes, plain HTTPS returned 200/206 [test] | CC-BY 4.0 | 10 m, 64 bands, int8, 2017-2025 | Same tiles as below |
| AlphaEarth COGs, Source Cooperative | Yes [test] | CC-BY 4.0 | Same, ~82 km tiles | Tiles in Iran's UTM zones 39N/40N: median 2.1-2.5 GB. One 10 km block, all bands: ~30 MB. Whole 82 km tile at 160 m: ~12 MB; at 320 m: ~3 MB |
| AlphaEarth Zarr mosaic, Source Cooperative | Yes [test] | CC-BY 4.0 | All 64 bands in one chunk | **~2.4 MB per ~2.3 km square chunk** (measured at 57E 30N, 2024) |
| TESSERA v1.1 (Cambridge) | Yes, documented | Embeddings and weights **CC0**; code MIT | 10 m, 128 bands, uses **Sentinel-1 SAR + Sentinel-2**, 2017-2025, global | Not measured |
| Clay v1.5 global (LGND) | Yes [test] | CC-BY 4.0 | One 1024-number vector per 2.56 km cell, June 2024 and June 2025 | Scene product ~285 GB; single files ~140-180 MB. Too coarse for targets |

- Google bucket path, "provider pays" since July 2026, CC-BY 4.0, 8192-pixel tiles, conversion `(v/127.5)^2 * sign(v)`, -128 = no data — [Google documentation](https://developers.google.com/earth-engine/guides/aef_on_gcs_readme)
- No AWS account required — [AWS registry](https://registry.opendata.aws/aef-source/). That page says 2018-2024; the bucket listing itself contains 2017-2025 [test] — [Source Cooperative](https://source.coop/tge-labs/aef/v1)
- Zarr mosaic, unofficial copy — [README](https://data.source.coop/tge-labs/aef-mosaic/README.md)
- TESSERA coverage and access — [geotessera](https://github.com/ucam-eo/geotessera) (its Python package needs Python 3.12+); anonymous reads and CC0 licence documented — [dClimate store](https://github.com/dClimate/tessera-embeddings), [TESSERA](https://github.com/ucam-eo/tessera)
- Clay global embeddings — [README](https://data.source.coop/clay/lgnd-clay-v1-5-sentinel-2-l2a/README.md)
- Model weights and code: Clay Apache-2.0, Prithvi-EO-2.0 MIT, TerraMind Apache-2.0 — [Clay](https://github.com/Clay-foundation/model), [Prithvi](https://github.com/NASA-IMPACT/Prithvi-EO-2.0), [TerraMind](https://github.com/IBM/terramind)

### Inferences
- **Best route on a slow link:** use the Zarr mosaic for training points (about 2.4 MB per site instead of ~30 MB), and the COG overviews at 160-320 m for regional maps (3-12 MB per 82 km tile). 100 training sites cost roughly 240 MB.
- COG detail for the developer: files are stored south-up (positive y pixel size) and one band at a time, so a windowed read makes 64 requests [test].
- Reduce the 64 bands to 10-24 principal components before fitting. With tens of deposits, 64-128 raw features invite overfitting.
- Do not ship a "find similar places" button based on raw embedding similarity as a gold finder. It fits as an exploratory "looks like this" tool, clearly labelled.
- TESSERA already fuses Sentinel-1 with Sentinel-2, so it is a natural extension to a SAR app, but its value for minerals is unproven.
- The Nevada result comes from one unreviewed study in a dry, well-exposed region.

### Gaps
- AlphaEarth has not been tested for gold outside Nevada in anything I found.
- No official global precomputed embeddings for Prithvi-EO or TerraMind were found, only model weights. Running those models locally needs a GPU for any large area.
- TESSERA download size for a 10 km area was not measured. With 128 bands it is likely heavier than AlphaEarth.

---

## Q5. Commercial AI exploration: documented discoveries versus claims

### Takeaway
No company publishes a denominator (targets drilled, hits, misses), so no claimed success rate can be checked. The most famous "AI discovery", Mingomba, already had a 247 Mt resource before KoBold bought in.

### Cited Findings

| Company | Claim | What the record shows |
|---|---|---|
| **KoBold** | AI-found giant copper deposit, Mingomba (Zambia) | Formerly "Lubambe Extension". Resource was 206 Mt at 3.69% Cu before 2020 and 247 Mt by October 2021 (105 Mt indicated + 142 Mt inferred). KoBold bought its interest in **December 2022** (52% of the joint venture), then funded further drilling [full] — [PorterGeo](https://portergeo.com.au/database/mineinfo.asp?mineid=mn012) |
| **GoldSpot (later ALS GoldSpot)** | "AI-targeted drilling" found 19.0 m at 92.86 g/t Au, Queensway, Newfoundland (January 2020) | Company release; GoldSpot held shares and royalties. AI's share of the targeting cannot be separated from the geologists' [snip] — [Newsfile](https://www.newsfilecorp.com/release/51924/Goldspot-Discoveries-AITargeted-Drilling-Discovers-New-Zone-Containing-19.0m-of-92.86-gpt-Au-in-Newfoundland-Canada). Another "AI-targeted" result was 12.8 g/t over only 0.5 m [snip] — [Newsfile](https://www.newsfilecorp.com/release/55343?lang=fr) |
| **Earth AI** | New finds in ground others ignored; a "75% success rate" is quoted [snip, source not traced] | The company drilled its own targets, so these are genuine field tests, but press coverage cites no independent verification and deposit size is unknown [full] — [TechCrunch](https://techcrunch.com/2025/03/25/earth-ais-algorithms-found-critical-minerals-in-places-everyone-else-ignored/). Gold near Willow Glen: 650 m drilled, seven mineralised samples [article cut off by paywall] — [Northern Miner](https://www.northernminer.com/news/earth-ai-finds-gold-near-willow-glen-molybdenum-project/1003874184/) |
| **VerAI** | AI-generated concealed targets in Chile and Peru | Land and partnership announcements (e.g. 2022, ~18,700 ha, Pampa Metals). No drill results found [snip] — [Global Mining Review](https://www.globalminingreview.com/mining/03022022/pampa-metals-partners-with-verai-discoveries-to-explore-for-copper-and-gold-in-chile/amp/) |
| **Fleet Space** | Fast 3D seismic (ambient noise) imaging | A sensor service more than a predictor. The published Hillside test compared well with existing drilling, i.e. on a known deposit, not blind [snip] — [Minerals 14:254](https://www.mdpi.com/2075-163X/14/3/254) |

**Open challenges**
- Integra Gold Rush Challenge (2016) and OZ Minerals Explorer Challenge (2019) paid prizes for machine-learning-assisted targets. I found no published drilling outcome for either [snip] — [Mining Weekly](https://www.miningweekly.com/article/team-sgs-geostat-wins-500-000-in-integras-gold-rush-challenge-2016-03-09), [SRK](https://www.srk.com/en/press-releases/srk-consulting-wins-oz-minerals-explorer-challenge-fusion-prize)

### Inferences
- Where these companies have results, they own proprietary drilling, airborne geophysics and assays, and they drill. A free-satellite app has none of these, so their claims should not set its expectations.
- The realistic commercial lesson is faster ranking and data integration, not remote detection of gold.

### Gaps
- Company and mining-press pages often blocked automated reading. GoldSpot, VerAI and Fleet rows rest on search summaries.
- No independent audit of any AI explorer's hit rate was found.

---

## Q6. Open-source toolkits, code and datasets

### Takeaway
Nothing is a drop-in for a lightweight local Windows app. Build the core with scikit-learn, borrow method designs from EIS Toolkit, and treat its copyleft licence with care. The two 2026 gold repositories are the most useful working examples.

### Cited Findings

| Resource | Licence | Status (22 Dec 2026) | Use for the app |
|---|---|---|---|
| [EIS Toolkit](https://github.com/GispoCoding/eis_toolkit) | EUPL-1.2 (copyleft) | v1.1.6, July 2025; needs Python 3.9-3.10; last push July 2025; 59 stars | Best method reference: weights of evidence, fuzzy overlay, evaluation curves |
| [EIS QGIS plugin](https://github.com/GispoCoding/eis_qgis_plugin) | Not detected by GitHub | Last push July 2025 | Reference interface |
| [ArcSDM 6 (GTK)](https://github.com/gtkfi/ArcSDM) | EUPL-1.2 | Active, December 2026 | Requires ArcGIS Pro, so not usable directly |
| [SRI TA3 (DARPA CriticalMAAS)](https://github.com/DARPA-CRITICALMAAS/sri-ta3) | MIT | Last push February 2025 | Needs GPU, 64-128 GB RAM and live DARPA servers. Not practical |
| [greatbasin-gold-mpm](https://github.com/tianfanghan/greatbasin-gold-mpm) | MIT | December 2026, single author | Closest template: AlphaEarth, ablation, mine-footprint removal, spatial CV |
| [uncertainty-aware-mineral-prospectivity](https://github.com/jopoku16/uncertainty-aware-mineral-prospectivity) | MIT | November 2026, single author | Bias tests and transfer tests; small tables included. Read its correction notice first |
| [elapid](https://pypi.org/project/elapid/) | MIT | v1.0.4, June 2026; Python 3.11+ | MaxEnt and spatial splitting in Python |
| [MPM_Gawler](https://github.com/e-farahbakhsh/MPM_Gawler) | GPL-3.0 | December 2024 | Critical-minerals example for South Australia; copyleft; not reviewed in detail |
| [mineral-exploration-machine-learning](https://github.com/RichardScottOZ/mineral-exploration-machine-learning) | None stated | Active, December 2026; 363 stars | Best index of papers, code and data |

- Toolkit version, Python limits and licence — [PyPI eis_toolkit](https://pypi.org/project/eis_toolkit/)
- SRI hardware needs and dependency on live CDR/StatMagic servers — [sri-ta3 README](https://github.com/DARPA-CRITICALMAAS/sri-ta3)

**Datasets**
- Han 2026 ships 100 m prospectivity GeoTIFFs (~8 MB each) and lists open US inputs: Earth MRI, NURE geochemistry, MRDS, state geology and the Maus global mining polygons — [README](https://github.com/tianfanghan/greatbasin-gold-mpm)
- Lawley et al. public Zn-Pb layers for Canada, the US and Australia are the de facto research benchmark (not gold). Baseline weights of evidence scored 0.787 and 0.870 on a spatially independent test set [abs] — [Ore Geology Reviews 2021](https://doi.org/10.1016/j.oregeorev.2021.104635)
- A North American 10 km fault/contact favourability grid (CC0) puts 40.3% of MRDS occurrences in the top 10% of cells. This is another sign that structure alone gives about 4x, partly through mapping bias — [Hugging Face](https://huggingface.co/datasets/NoraResearchLab/mineral-prospectivity-grid-na)

### Inferences
- Weights of evidence, fuzzy gamma and capture curves are short formulas. Re-implementing them in NumPy avoids both the EUPL obligations and the Python 3.9-3.10 limit.
- The Maus global mining polygons are the one dataset every version of the app should use, for masking.

### Gaps
- No public, standard gold MPM benchmark with fixed spatial splits was found.
- USGS/CriticalMAAS map products (as opposed to code) were not examined in detail.
- Repositories with no stated licence are not legally reusable, even if public.

---

## Q7. Known negative results and critiques

### Takeaway
The central critique is that models learn where people have already looked. The evidence for it is now quantitative, and it applies most strongly to image-only models in untested ground, which is this app's use case.

### Cited Findings
- **No better than random in frontier ground:** 0-18% capture in the top 5% (random = 5%, inside the interval). Spatial cross-validation did not reveal this [full, unreviewed, graphite/nickel] — [EarthArXiv](https://doi.org/10.31223/x5sv4p)
- **Distance to any recorded non-gold mineral site nearly matches a 164-feature gold model** (mean AUC 0.83 against 0.85, on ~25 km cells). This suggests much of the signal is "where people have looked", though some of it is shared geology [unreviewed] — [results CSV](https://github.com/jopoku16/uncertainty-aware-mineral-prospectivity/blob/HEAD/results/paper9_exploration_bias_control.csv)
- **Mines train the imagery:** removing mine footprints cut optical + topography capture from 54% to 31% — [results CSV](https://github.com/tianfanghan/greatbasin-gold-mpm/blob/HEAD/results/experiment_results.csv)
- **Easy to get a good-looking model by chance:** "it is highly probable for an arbitrary combination of workflow choices to produce highly discriminating models"; the authors recommend a consensus of many runs [abs] — [Natural Resources Research 2024](https://doi.org/10.1007/s11053-024-10322-8)
- **Accuracy is meaningless with rare deposits:** a Lapland study reports 97% accuracy with 17 positives against 1.84 million negatives, after synthetic oversampling [abs] — [Ore Geology Reviews 2024](https://doi.org/10.1016/j.oregeorev.2024.106270)
- **Stricter validation moves the best targets:** for Canadian nickel, broad patterns survived but the top hotspot cells changed with the validation design [abs] — [Ore Geology Reviews 2026](https://doi.org/10.1016/j.oregeorev.2026.107313)
- **Check validation claims against the methods section:** one gold paper's abstract says spatial cross-validation, but its evaluation section describes only a stratified 70/30 split of 44 points — [CEUR Paper 16](https://ceur-ws.org/Vol-4224/Paper16.pdf)
- **Practitioners' own framing:** "MPM does not generate 'treasure maps'"; its output is a starting point [abs] — [Minerals 15:397](https://doi.org/10.3390/min15040397)

### Inferences
- **What the app can honestly promise:** narrow a large area to a ranked shortlist for field checking, with a few-fold enrichment where geology and geophysics exist. It cannot say gold is present, estimate grade, or see buried deposits from imagery.
- **Suggested in-app wording:** "Relative priority for field checking. Most high-ranked cells contain no gold. In unexplored areas this ranking may be no better than chance."
- A user's field samples (stream sediment, soil, rock assays) will add more than any model upgrade. An import function with map re-ranking is likely the most valuable feature.

### Gaps
- The strongest forward test is one unreviewed preprint on other commodities. It should be cited as such.
- One repository's British Columbia test, in which AUC fell sharply after nearby mineral records were removed, is left out of the findings because its author has withdrawn that interpretation — [correction notice](https://github.com/jopoku16/uncertainty-aware-mineral-prospectivity).
- The recorded-site bias and mine-footprint numbers each come from one unreviewed single-author repository. They agree in direction with the peer-reviewed literature on spatial leakage, but have not been replicated.
