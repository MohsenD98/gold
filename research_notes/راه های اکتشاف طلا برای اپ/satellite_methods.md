# Satellite methods for gold exploration beyond radar lineaments, and the free data behind them

Checked 22 December 2026. How to read the evidence tags:

- **[full]** = article page or record read (some long pages only in part, through an automated text extraction)
- **[abstract]** = only an abstract or search excerpt was read; check the full text before quoting
- **[tested]** = checked directly today over the network with small reads
- **[own test]** = a small calculation made for these notes, not a published result

"Iran box" below means longitude 44 to 63.5, latitude 25 to 40. It includes parts of neighbouring countries, so granule counts are larger than for Iran alone.

## Is there measured evidence that these methods find gold sites, not just minerals?

### Takeaway
Almost all published accuracies (80 to 98%) say "the mineral map is right", not "the map points to gold". In a small test made for these notes on the app's own 8 cells, professional USGS ASTER alteration maps scored AUC 0.53 to 0.67, below bare relief (0.73). The only layers with a hint of added value were epidote-chlorite and carbonate, and that hint is not yet reliable.

### Cited Findings

**Own test: USGS ASTER alteration maps on the app's blind-test cells [own test]**
- Layers: argillic, phyllic, epidote-chlorite, carbonate and hydrothermal silica polygons by J. Mars, read as small images from the public map service — [USGS WMS](https://mrdata.usgs.gov/services/alteration?request=GetCapabilities&service=WMS&version=1.3.0). Sites: the same 352 MRDS gold records in the same 8 cells — [USGS MRDS WFS](https://mrdata.usgs.gov/services/wfs/mrds)
- Score = share of altered ground within 500 m. "Relief-matched" compares each site only with ground of similar relief (within 10 percentile points). Brackets are 95% intervals from resampling the 8 cells. — [same WMS](https://mrdata.usgs.gov/services/alteration?request=GetCapabilities&service=WMS&version=1.3.0)

| Layer | Mean AUC | Relief-matched AUC | Relief + layer, equal weight (relief alone = 0.732) | Sites / background with the layer within 500 m |
|---|---|---|---|---|
| Argillic (alunite-kaolinite) | 0.552 [0.52, 0.58] | 0.523 [0.49, 0.55] | 0.730 | 25% / 16% |
| Phyllic (sericite) | 0.595 [0.54, 0.65] | 0.534 [0.49, 0.58] | 0.734 | 40% / 23% |
| Epidote-chlorite (propylitic) | 0.665 [0.59, 0.73] | 0.613 [0.54, 0.68] | 0.770 (change -0.01 to +0.07) | 67% / 45% |
| Carbonate | 0.610 [0.53, 0.69] | 0.572 [0.48, 0.66] | 0.759 (change -0.03 to +0.08) | 56% / 29% |
| Hydrothermal silica | 0.532 [0.48, 0.59] | 0.518 [0.47, 0.57] | 0.701 | 25% / 24% |
| Any of the five | 0.674 [0.59, 0.74] | 0.598 [0.51, 0.68] | 0.762 (change -0.03 to +0.09) | 88% / 71% |

- Limits of this test: only 8 cells, two of which overlap slightly; one cell holds 143 of the 352 sites; many layer and metric combinations were tried with no correction; giving the layer a quarter weight made the epidote-chlorite gain look significant (+0.03, interval 0.01 to 0.05), but that weight was arbitrary. Cell results range widely (epidote-chlorite 0.46 to 0.82). Treat it as a reason to run a bigger test, not as a finding.

**Published studies that do test against gold sites**
- Great Basin epithermal gold, weights of evidence, 415 training deposits: distance to volcanic rocks younger than 43 Ma was the strongest predictor, being within 1 km of hydrothermal alteration second, known placer gold third; faults were fifth and geochemistry last. 26 of 51 significant deposits fell in "favorable" ground. The alteration layer was mapped alteration, not described as ASTER — [Raines 1999, OSTI](https://www.osti.gov/biblio/21064308-evaluation-weights-evidence-predict-epithermal-gold-deposits-great-basin-western-united-states) [abstract]
- Sedimentary and volcanic-hosted gold-silver in Nevada from structure, geochemistry, geophysics and lithology: maps predicted nearly 70% of known occurrences — [Mihalasky 2001, USGS OFR 01-291](https://pubs.usgs.gov/publication/ofr01291) [abstract]
- Hamissana, Sudan (arid), random forest, 25 gold sites: AUC 0.625 with Landsat 8, 0.875 with Sentinel-2, 0.875 with ASTER, 0.938 combined; accuracy 60, 66.7, 73.3 and 73.3%. The test set had 15 points, the split was random rather than spatial, and the "no gold" points were picked from clusters of the ASTER layers themselves — [Minerals 2023, 13, 49](https://www.mdpi.com/2075-163X/13/1/49) [full]
- In that study the propylitic index was the top ASTER predictor, ahead of argillic-type indices, with lineament density second — [Minerals 2023, 13, 49](https://www.mdpi.com/2075-163X/13/1/49) [full]
- A deep-forest study of the same Sudanese area reports AUC 0.964 — [Results in Earth Sciences 2024](https://doaj.org/article/d884eb40d2634e789e612bde787dce40) [abstract]
- Random versus spatial testing: a bauxite study fell from AUC 0.984 (random folds) to about 0.84 (spatial blocks) and 0.77 to 0.78 (stricter schemes) — [Research Square preprint](https://www.researchsquare.com/article/rs-10387437/v1) [abstract]
- Spatial autocorrelation and the lack of verified barren sites make prospectivity AUC too optimistic unless corrected; simple linear models were surprisingly competitive — [Airola et al. 2019](https://link.springer.com/10.1007/s10618-018-00607-x) [abstract]

### Inferences
- The Hamissana figures are probably inflated: choosing negatives from ASTER clusters lets the ASTER layers separate the classes by construction, and 15 test points give very wide error.
- The own test and Hamissana agree on one thing: propylitic (epidote-chlorite, calcite) indices did better than the clay indices most apps show. Two weak results pointing the same way justify a larger test.
- Epidote-chlorite and carbonate also mark ordinary rocks (greenstone, metabasalt, limestone, dolomite), so part of the signal may be host lithology.
- Argillic and phyllic maps added nothing to relief here, although they are the classic "gold alteration" layers. That matches the app's own Sentinel-2 clay/iron result (0.49).
- Raines's ranking suggests that rock type and age (geological maps) is the most valuable missing layer, more than another satellite index.
- A decisive test is cheap: the 40 map images for 8 cells came to 3.4 MB in total. Fix one hypothesis first (epidote-chlorite plus relief versus relief), then run it on 30 or more new cells.

### Gaps
- No peer-reviewed study was found that reports ASTER alteration skill for gold after controlling for terrain or exposure.
- No per-layer prediction rates for ASTER alteration and gold in Iran were found. Iranian prediction-area studies exist, but the numbers were not in the text that could be read.

## ASTER: which methods map gold-related alteration, how accurate are they, and what are the limits?

### Takeaway
ASTER SWIR (30 m) is still the best free, account-free alteration sensor for Iran. It separates argillic, phyllic, propylitic and carbonate groups with 84 to 96% map accuracy at checked Iranian sites. SWIR exists only up to April 2008, and all ASTER collection ended on 30 November 2026.

### Cited Findings

**Methods with checked accuracy**
- Toroud-Chahshirin, north Iran (gold and base-metal belt): MTMF 95.7% overall accuracy, kappa 0.93; SAM 84.4%, kappa 0.78. Checked with 70 rock samples from 10 field zones (thin section, XRD, spectroscopy). No gold assays or gold-based check — [Remote Sensing 2019, 11, 495](https://www.mdpi.com/2072-4292/11/5/495) [full]
- Kahyaz low-sulfidation gold occurrence, near Nain, Iran: ASTER thermal bands mapped silica and carbonate outcrops. Matched filtering 89 to 97.5%, SAM 95 to 98%, but kappa only about 0.6 to 0.7; checked with fieldwork, petrography and XRD — [Rostami & Maanijou 2026](https://econg.um.ac.ir/article_48614.html) [abstract]
- Logical operators (fixed band-ratio thresholds usable over many scenes): ratios 4/5, 4/6, 5/6 and 6/7 pick the Al-OH features at 2.17 and 2.20 µm. At Cuprite, 95% of the argillic alteration and 72% of a muscovite-bearing phyllitic schist mapped with ASTER was also mapped in an AVIRIS-based version — [Mars & Rowan 2006](https://zendy.io/pdf-viewer/10.1130/ges00044.1) [abstract]
- Same method over Iran: argillic = kaolinite and alunite, phyllic = muscovite, thresholds set at Cuprite — [USGS SIR 2010-5090-O](https://pubs.usgs.gov/sir/2010/5090/o/index.html) [full landing page]
- Hamash gold district, Egypt: ASTER and Sentinel-2 alteration checked with 50 field points, 66 thin sections, 16 XRD samples; gold 0.027 to 57.2 ppm in 12 quartz-vein samples. The paper gives no map accuracy figure — [Scientific Reports 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10497572) [full]

**Silica from the thermal bands**
- Quartz index B11/(B10+B12), best used with a silica index so that crystalline quartz is separated from opal, feldspar and clay — [Geoscience Australia](https://ecat.ga.gov.au/geonetwork/srv/api/records/c3e62161-0fe4-2149-e044-00144fdd4fa6) [full]
- Northern Nevada, 108 ASTER emissivity scenes: quartz was detected in jasperoid, quartz-alunite and quartz-sericite-pyrite alteration, in or near known Carlin-type, distal disseminated and epithermal gold systems. The 90 m pixel hides small bodies — [Rockwell & Hofstra 2008](https://peeref.com/works/9947153) [abstract]
- The same quartz maps also mark thick quartz-rich sedimentary and metamorphic rocks — [USGS SIR 2012-5058](https://pubs.usgs.gov/sir/2012/5058/SIR12-5058.pdf) [abstract]
- Weight-percent silica from thermal data reached errors of a few percent after tuning with field samples; it overestimated basalt and underestimated granite — [Hook et al. 2005, USGS](https://pubs.usgs.gov/publication/70029024) [abstract]

**Limits**
- SWIR data from April 2008 onward show saturation and striping and are not usable; the detectors were declared dead on 12 January 2009 — [NASA ASTER SWIR notice](https://www.earthdata.nasa.gov/data/alerts-outages/aster-swir-anomaly) [abstract]
- Thermal band collection ended on 16 January 2026 — [CMR record AST_05 v4](https://cmr.earthdata.nasa.gov/search/concepts/C3306858335-LPCLOUD.umm_json) [tested]
- All ASTER acquisitions ceased on 30 November 2026; the archive stays online — [CMR record AST_07XT v4](https://cmr.earthdata.nasa.gov/search/concepts/C3306884993-LPCLOUD.umm_json) [tested]; [NASA notice](https://earthdata.nasa.gov/data/alerts-outages/new-terra-observations-cease-december-1-2026) [abstract]
- Crosstalk (stray light leaking between SWIR bands) needs its own correction; the corrected product is AST_07XT, and version 3 was withdrawn on 15 December 2025 in favour of version 4 — [NASA AST_07XT](https://www.earthdata.nasa.gov/data/catalog/lpdaac-ecs-ast-07xt-003) [abstract]
- ASTER has trouble separating minerals with similar absorption, especially in mixtures — [Remote Sensing 2019, 11, 495](https://www.mdpi.com/2072-4292/11/5/495) [full]
- At the White Horse alunite deposit in Utah, airborne AVIRIS gave maps with much more detail and accuracy than ASTER — [USGS SIR 2009-5117](https://pubs.usgs.gov/publication/sir20095117) [abstract]
- Dense vegetation and cloud are the main obstacles — [ASTER/Landsat 8 study, Malaysia](https://agris.fao.org/search/es/records/65deae5c7c7033e84beb6cf4) [abstract]

### Inferences
- Phyllic maps will flag ordinary mica schist: at Cuprite the method mapped a muscovite-bearing schist as phyllic. In the Sanandaj-Sirjan belt, where much gold sits in metamorphic rock, false alarms are likely.
- The gap between 95 to 98% accuracy and kappa 0.6 to 0.7 at Kahyaz suggests very unequal class sizes, so kappa is the safer number.
- Raw L1T from Planetary Computer is 8-bit sensor counts, not reflectance, and carries no crosstalk correction. The app would need conversion to radiance, a simple atmospheric correction and a crosstalk step before fixed thresholds can be trusted. Ratios scaled within a scene are safer.

### Gaps
- No study was found that measures quartz-index maps against sampled gold-quartz veins. Most veins are far narrower than 90 m.
- No published false-alarm rate for ASTER phyllic or argillic maps was found.

## Imaging spectroscopy (EMIT, EnMAP, PRISMA, newer missions): what is gained over ASTER?

### Takeaway
These sensors can name individual minerals (alunite versus kaolinite, chlorite versus epidote versus carbonate) that ASTER lumps together. But no study was found that shows better gold-site prediction, and published map accuracies are not clearly higher than ASTER's. EMIT is the practical choice for Iran: thousands of scenes, ready-made mineral maps, free login.

### Cited Findings

**EMIT (60 m, on the International Space Station)**
- The L2B product gives a mineral name, band depth, uncertainty and fit score per pixel in two spectral groups, using the USGS Tetracorder system. Pixels are not map-projected, but a lookup table is included — [CMR record EMITL2BMIN v2](https://cmr.earthdata.nasa.gov/search/concepts/C4079846859-LPCLOUD.umm_json) [tested]
- Only ten minerals are the focus: calcite, chlorite, dolomite, goethite, gypsum, hematite, illite+muscovite, kaolinite, montmorillonite, vermiculite. The record says of all other minerals: "Further validation is required to use these additional mineral maps, particularly in the case of resource exploration" — [same record](https://cmr.earthdata.nasa.gov/search/concepts/C4079846859-LPCLOUD.umm_json) [tested]
- Iran box: 7,793 version 2 scenes, latest 16 December 2026, about 115 MB each. Full reflectance (L2A) is about 3.6 GB per scene — [NASA CMR search](https://cmr.earthdata.nasa.gov/search/granules.json?collection_concept_id=C4079846859-LPCLOUD&bounding_box=44,25,63.5,40&page_size=1) [tested]
- NASA compares EMIT with 2018 airborne AVIRIS maps in Nevada and describes the kaolinite match only in words, with no accuracy figure — [NASA/JPL](https://www.jpl.nasa.gov/images/pia25428-nasas-emit-collects-mineral-maps-spectral-fingerprints-from-nevada/) [abstract]

**PRISMA (30 m, Italy)**
- Kuhpanj porphyry copper, south Iran: overall accuracy 87.5% for band ratios (kappa 0.81), 81.25% MTMF, 71.87% PCA, 71.87% unmixing. Simple band ratios won — [Eur. J. Remote Sensing 2024](https://doaj.org/article/93b603a1bb114597805dfa2966470846) [abstract]
- Tested at the quartz-alunite gold districts of Goldfield (Nevada) and Rodalquilar (Spain); no accuracy figure in the text found — [J. Hyperspectral Remote Sensing](https://periodicos.ufpe.br/revistas/jhrs/article/download/253786/43131/219638) [abstract]

**EnMAP (30 m, Germany)**
- CSIRO finds EnMAP has a clearly better signal-to-noise ratio, enough for chlorite, carbonate and amphibole/talc as well as clays; PRISMA is adequate for clays and micas — [CSIRO](https://research.csiro.au/eoi/case-studies/spaceborne-mineral-maps-for-critical-metals-exploration-in-the-gascoyne-and-pilbara) [abstract]

**Sensor against sensor, including weak results**
- Arid Namibia: EnMAP and EMIT had the clearest SWIR features, and EnMAP was judged best for geology. PRISMA's SWIR looked distorted and showed no absolute agreement with the others. EMIT's 60 m pixel misses features of 10 to 100 m. Agreement on the kaolinite index was poor even between EMIT and EnMAP (R² 0.32) — [Remote Sensing 2024, 16, 2089](https://www.mdpi.com/2072-4292/16/12/2089) [full]
- Greek bauxite waste, 16 XRD points: EnMAP scored F1 0.50 for kaolinite against 0.74 to 0.88 for Sentinel-2, and did not map calcite. The site is only 0.08 km², smaller than about 90 EnMAP pixels — [Remote Sensing 2026, 18, 342](https://www.mdpi.com/2072-4292/18/2/342) [full]

**Newer sensors**
- Tanager-1 (Planet): open catalogue with no login, CC BY 4.0. All 276 scenes listed today were checked and none covers the Iran box. One scene is 0.6 to 1.3 GB — [Planet STAC](https://www.planet.com/data/stac/tanager-core-imagery/catalog.json) [tested]
- Wyvern: free without signup, but only 503 to 799 nm, so no clay, mica or carbonate features — [Wyvern open data](https://gee-community-catalog.org/projects/wyvern/) [abstract]
- HISUI (Japan): free of charge through a research proposal; redistribution of original data is prohibited — [HISUI Research Announcement](https://www.jspacesystems.or.jp/jss/files/2022/01/HISUI_Research_Announcement_Ver30.pdf) [abstract, 2022 terms]

### Inferences
- Kuhpanj with PRISMA (87.5%) is no better than Toroud with ASTER (95.7%). The sites and checks differ, so this is not a fair contest, but it gives no support for "hyperspectral is automatically more accurate".
- EMIT's best use here is separating chlorite, calcite, dolomite, kaolinite and illite/muscovite, all on the validated ten-mineral list. Epidote and alunite are outside that list and need caution.
- With 60 m pixels EMIT suits belt-scale screening, not vein-scale targets.

### Gaps
- No gold-site validation of the EMIT mineral product was found. The EMIT algorithm document could not be opened (server error 503), so any validation numbers inside it are not covered.
- Launch dates for the next free missions (CHIME, SBG, PRISMA Second Generation) were not confirmed.

## Landsat, Sentinel-2 and thermal sensors: any measured value for silica or alteration?

### Takeaway
Landsat and Sentinel-2 are good for iron oxides but have only one broad band across the clay and carbonate region, so they cannot separate alteration types. Thermal silica mapping works physically, but nothing found shows it predicts gold, and the USGS silica layer was at chance level in the own test.

### Cited Findings
- Separating kaolinite from alunite was impossible with multispectral sensors because of their few bands — [Minerals 2023, 13, 754](https://mdpi.com/2075-163X/13/6/754/html) [abstract]
- Kokap, Indonesia (humid, so only partly relevant): best Landsat 8 ratio image reached 56.4% accuracy, 5 points above ASTER and 10 above Sentinel-2. All three were weak — [Journal of Applied Geology](https://journal.ugm.ac.id/jag/article/download/60699/32945) [abstract]
- Fatira gold mine, Egypt: Landsat 8 with a support vector machine reached 88.55%, kappa 0.86 — [Scientific Reports 2023](https://www.nature.com/articles/s41598-023-34531-y) [abstract]
- Hamissana, Sudan: Landsat 8 was the weakest gold predictor (AUC 0.625, accuracy 60%) — [Minerals 2023, 13, 49](https://www.mdpi.com/2075-163X/13/1/49) [full]
- Sentinel-2 was preferred for hematite (F1 0.80) in the Greek comparison, and its goethite result was suspected to be a false positive — [Remote Sensing 2026, 18, 342](https://www.mdpi.com/2072-4292/18/2/342) [full]
- ECOSTRESS global silica map (ECO_L3G_WPS): percent silica at 0.01 degree, about 1 km, made from averaged clear-sky ECOSTRESS emissivity — [CMR](https://cmr.earthdata.nasa.gov/search/collections.json?short_name=ECO_L3G_WPS) [tested]; checked at two arid sites with field samples — [NASA catalogue](https://www.earthdata.nasa.gov/data/catalog/lpcloud-eco-l3g-wps-001) [abstract]
- NASA links silica mapping to gold only in general terms, not with a gold test — [NASA Earthdata](https://www.earthdata.nasa.gov/news/mapping-silicate-minerals-from-space) [abstract]

### Inferences
- The Fatira 88.55% most likely describes classification of rock units, not alteration or gold, so it should not be quoted as an alteration accuracy.
- For silica, the 100 m ASTER emissivity dataset (AG100, below) is a better starting point than ECOSTRESS at 1 km: five bands, cloud-free average, small tiles.

### Gaps
- No arid-zone study was found that compares Landsat, Sentinel-2 and ASTER for gold alteration with the same field points.

## SAR beyond lineaments: polarimetry, coherence, L-band penetration, NISAR, Sentinel-1C/1D

### Takeaway
No measured benefit for gold was found for any of these. L-band does see through 1 to 2 m of very dry sand, which is useful for buried channels in principle. NISAR data now exist for Iran and are free with a login, but no mineral exploration result has been published yet.

### Cited Findings

**Rock-type mapping**
- Hami, arid north-west China, 6 rock classes, 451 field samples: Sentinel-1 backscatter 63.3%, coherence 61.8%, both together 64.4% with kappa 0.39. Weak, and coherence added about 1 point — [Remote Sensing 2021, 13, 4824](https://www.mdpi.com/2072-4292/13/23/4824) [full]
- Kalgoorlie, Australia: airborne L-band polarimetry improved contrast between surface rock types; no accuracy figure found — [JpGU 2006](https://www2.jpgu.org/meeting/2006/pdf/O203/O203-012_e.pdf) [abstract]

**Seeing through sand**
- Kufra, Libya: PALSAR L-band surfaces were at least 1 to 2 m below C-band SRTM heights in sandy areas. No ground radar or drilling check, few image pairs, and sand erosion could not be ruled out. Penetration needs moisture below about 1% — [Remote Sensing 2017, 9, 638](https://www.mdpi.com/2072-4292/9/6/638) [full]
- Skin depths measured on Selima sand samples: X-band 0.1 to 0.3 m, C-band 0.2 to 0.5 m, L-band 1.5 to 2 m — [same paper](https://www.mdpi.com/2072-4292/9/6/638) [full]
- PALSAR has mapped buried ancient drainage in the Sahara — [JAXA K&C report, Paillou](https://www.eorc.jaxa.jp/ALOS/en/kyoto/phase_1/KC-Phase1-report_Paillou.pdf) [abstract]
- PALSAR-2 was used by eye to pick ancient channels for placers in Indonesia, without quantitative validation — [Riset Geologi dan Pertambangan](https://jrisetgeotam.brin.go.id/index.php/jrisgeotam/article/download/1183/pdf) [abstract]

**NISAR (L-band, launched 30 July 2025)**
- Beta data (over 100,000 files) came out on 27 February 2026, calibrated provisional data on 20 July 2026, and validated Level 0-2 data on 6 November 2026 for acquisitions from 21 October 2026. Older data will be reprocessed in 2027 — [ASF NISAR docs](https://nisar-docs.asf.alaska.edu/availability-overview/) [full]
- There is a permanent gap from 27 July to 10 August 2026 — [ASF NISAR docs](https://nisar-docs.asf.alaska.edu/availability-overview/) [full]
- Iran box, geocoded polarimetric product (GCOV): 1,132 validated and 2,180 provisional files, latest 20 December 2026. Sizes seen: 1.4 GB and 7.1 GB — [NASA CMR search](https://cmr.earthdata.nasa.gov/search/granules.json?collection_concept_id=C3622241360-ASF&bounding_box=44,25,63.5,40&page_size=1) [tested]
- S-band data come separately from ISRO's Bhoonidhi portal — [ASF NISAR docs](https://nisar-docs.asf.alaska.edu/availability-overview/) [full]

**Sentinel-1**
- Sentinel-1D opened to users on 17 April 2026 — [Copernicus Data Space](https://dataspace.copernicus.eu/node/3210) [abstract]. Sentinel-1A stopped on 29 June 2026 and the 1C/1D pair restored the six-day repeat — [ESA](https://sentinels.copernicus.eu/-/sentinel-1c/1d-final-orbital-configuration-achieved) [abstract]
- Sentinel-1D had an outage from 26 October 2026 — [NASA notice](https://www.earthdata.nasa.gov/data/alerts-outages/copernicus-sentinel-1d-data-unavailability-october-26-2026) [abstract]. It is delivering again: for a test box at 54°E, 30°N, Planetary Computer holds 43 Sentinel-1 scenes since July 2026, all from 1D, the latest on 17 December 2026 — [Planetary Computer STAC](https://planetarycomputer.microsoft.com/api/stac/v1/search) [tested]

### Inferences
- Coherence and Sentinel-1 polarisation are low priority: 64% for six rock types with kappa 0.39 is far below optical results.
- The app's existing PALSAR mosaic can already be tried for shallow buried channels, using the L-band to C-band contrast on flat, dry sand. This would be a new, unproven layer aimed at placer gold only.
- NISAR files are too large for a slow link unless they are read in windows. Radar in the app should not change until a gold-related result exists.

### Gaps
- No study was found that validates L-band channel mapping against gold placers with drilling or ground radar.
- Open-data terms for ALOS-4 and SAOCOM were not found.

## Exact data access: resolution, Iran coverage, route, login, size, licence

### Takeaway
Without any account the app can use ASTER L1T (with SWIR) from Planetary Computer, the USGS Iran alteration polygons and the USGS western US maps. A free NASA Earthdata login opens EMIT, the corrected ASTER products, ASTER emissivity, ECOSTRESS and NISAR. EnMAP and PRISMA need separate registrations.

### Cited Findings

**Works today with no account**

| Data | Resolution | Coverage | Route | Size | Licence |
|---|---|---|---|---|---|
| ASTER L1T | VNIR 15 m, SWIR 30 m, TIR 90 m | Four test boxes in Iran each held 36 to 38 daytime scenes with SWIR, 2000 to 2006; nothing after April 2008 in the two boxes checked | STAC collection `aster-l1t` at [Planetary Computer](https://planetarycomputer.microsoft.com/api/stac/v1/collections/aster-l1t) with the anonymous token from [this endpoint](https://planetarycomputer.microsoft.com/api/sas/v1/token/aster-l1t) [tested] | One scene: VNIR 34 MB, SWIR 16 MB, TIR 3.4 MB. Tiled GeoTIFF with overviews; window reads work | STAC label "proprietary"; NASA marks ASTER as [free and open data](https://cmr.earthdata.nasa.gov/search/concepts/C3306884993-LPCLOUD.umm_json) |
| USGS Iran alteration polygons | From 30 m SWIR | NW Iran to SE Pakistan: Urumieh-Dokhtar, Chagai, central Alborz | [GIS zip](https://pubs.usgs.gov/sir/2010/5090/o/GIS_SIR2010-5090-O.zip) [tested] | 19.3 MB, file geodatabase | Not stated in the metadata files read |
| USGS Basin and Range alteration (5 classes) | From 15 to 90 m ASTER | Western US, lon -120.4 to -107.4, lat 30.7 to 42.4 | [WMS](https://mrdata.usgs.gov/services/alteration?request=GetCapabilities&service=WMS&version=1.3.0) by bounding box, or shapefile zips from [this page](https://mrdata.usgs.gov/surficial-mineralogy/ofr-2013-1139/) [tested] | Zips 71 to 169 MB per class, 616 MB all | [Use constraints: none](https://mrdata.usgs.gov/metadata/ofr-2013-1139.txt) |
| USGS south-western US alteration (Rockwell) | ASTER | South-western US | [ScienceBase](https://www.sciencebase.gov/catalog/item/58daaa60e4b0543bf7fdaafa) [tested] | 3.4 GB, ERDAS Imagine | [CC0](https://doi.org/10.5066/F7CR5RK7) |
| Australia ASTER mineral maps | 30 m processing | Australia only | [WMS](https://gsky.nci.org.au/ows/aster?service=WMS&request=GetCapabilities&version=1.3.0) [tested]; the listed THREDDS catalogue returned 404 | By request | [CC BY 4.0](https://ecat.ga.gov.au/geonetwork/srv/api/records/c3e62161-0fe4-2149-e044-00144fdd4fa6) |
| Landsat 8/9, Sentinel-1D, Sentinel-2 | 30, 10, 10 to 20 m | Current to December 2026 at the test box | `landsat-c2-l2`, `sentinel-1-rtc`, `sentinel-2-l2a` at [Planetary Computer](https://planetarycomputer.microsoft.com/api/stac/v1/collections) [tested] | Window reads | See each collection |
| ALOS-2 PALSAR-2 mosaic | See the collection | Latest year at the test box: 2021 | `alos-palsar-mosaic`, [same place](https://planetarycomputer.microsoft.com/api/stac/v1/collections) [tested] | Window reads | See the collection |

- The USGS Iran package holds four layers: argillic polygons, phyllic polygons, the ASTER scene outlines, and points for potential porphyry copper sites. It has no propylitic, carbonate or silica layer. Coordinates are UTM-type metres on WGS 84 — [GIS zip metadata](https://pubs.usgs.gov/sir/2010/5090/o/GIS_SIR2010-5090-O.zip) [tested]
- The site count differs inside the source: the abstract gives 178 + 23 = 201 sites, the layer metadata says 220 points — [report page](https://pubs.usgs.gov/sir/2010/5090/o/index.html); [GIS zip](https://pubs.usgs.gov/sir/2010/5090/o/GIS_SIR2010-5090-O.zip) [tested]

**Needs a free NASA Earthdata login** (tested today: file addresses for EMIT L2B and L3, ASTER L1T v4, AG100 and NISAR all redirected to the NASA login page; the others are assumed to behave the same)

| Data | Resolution | Files in the Iran box | Size of one file | Catalogue record |
|---|---|---|---|---|
| EMIT L2B minerals v2 | 60 m | 7,793 | 115 MB | [C4079846859-LPCLOUD](https://cmr.earthdata.nasa.gov/search/concepts/C4079846859-LPCLOUD.umm_json) |
| EMIT L2A reflectance v2 | 60 m | 7,793 | 3.6 GB | [C4079844428-LPCLOUD](https://cmr.earthdata.nasa.gov/search/concepts/C4079844428-LPCLOUD.umm_json) |
| ASTER AST_07XT v4 (reflectance, crosstalk corrected) | 15 / 30 m | 50,278 (after April 2008 without usable SWIR) | 44 MB | [C3306884993-LPCLOUD](https://cmr.earthdata.nasa.gov/search/concepts/C3306884993-LPCLOUD.umm_json) |
| ASTER AST_05 v4 (emissivity) | 90 m | 79,434 | 3.9 MB | [C3306858335-LPCLOUD](https://cmr.earthdata.nasa.gov/search/concepts/C3306858335-LPCLOUD.umm_json) |
| ASTER GED AG100 (2000 to 2008 mean emissivity) | 100 m | 350 tiles | 42 MB | [C2763266348-LPCLOUD](https://cmr.earthdata.nasa.gov/search/concepts/C2763266348-LPCLOUD.umm_json) |
| ECOSTRESS tiled temperature/emissivity v3 | 70 m | 87,107 | 13 MB | [C3998139651-LPCLOUD](https://cmr.earthdata.nasa.gov/search/concepts/C3998139651-LPCLOUD.umm_json) |
| ECOSTRESS global silica map | about 1 km | 1 global file | 2.5 GB | [ECO_L3G_WPS](https://cmr.earthdata.nasa.gov/search/collections.json?short_name=ECO_L3G_WPS) |
| NISAR GCOV validated v1 | see product guide | 1,132 | 1.4 GB (latest) | [C3622241360-ASF](https://cmr.earthdata.nasa.gov/search/concepts/C3622241360-ASF.umm_json) |

- Searching NASA's catalogue needs no login, only the download does — [NASA CMR](https://cmr.earthdata.nasa.gov/search/granules.json?collection_concept_id=C4079846859-LPCLOUD&bounding_box=44,25,63.5,40&page_size=1) [tested]
- NASA says EMIT data are shared openly without restriction — [NASA catalogue](https://www.earthdata.nasa.gov/data/catalog/lpcloud-emitl2bmin-002) [abstract]

**Needs its own registration**
- EnMAP: free of charge, but needs an account and acceptance of the EnMAP licence; without an institutional email you must ask for an exemption — [EnMAP-Box data access guide](https://enmap-box.readthedocs.io/en/latest/general/data_access.html) [abstract]. Ready-to-use L2A scenes come from the DLR Geoservice with a STAC search — [EnMAP news](https://enmap.org/news/2024-08-27) [abstract]
- The DLR Geoservice is announced as unavailable from 22 December 2026 to 11 January 2027 — [EnMAP home page](https://www.enmap.org) [abstract]. It did not answer from this computer today, which fits that notice [tested]
- PRISMA: free; registration and acceptance of a licence file are required, and since 2 May 2022 companies can register for commercial use — [ASI 2022 policy](https://www.asi.it/en/2022/04/the-prisma-hyperspectral-mission-opens-up-to-commercial-exploitation-of-products/) [abstract]. No newer terms were found

### Inferences
- The best order for the app: (1) ASTER from Planetary Computer, no account; (2) the 19 MB USGS Iran polygons as an overlay; (3) EMIT L2B behind an optional Earthdata login typed in by the user.
- The USGS Iran polygons are the easiest win for display but not for the score: they contain only the argillic and phyllic classes, the two that added nothing to relief in the own test, and they were made for porphyry copper.
- The propylitic and carbonate layers, the more promising ones, do not exist ready-made for Iran and must be computed from ASTER SWIR (band 5, 7, 8, 9 ratios) or taken from EMIT chlorite, calcite and dolomite.

### Gaps
- EnMAP scene counts over Iran could not be read because the server did not answer.
- Whether NASA, DLR or ASI accept registrations from Iran was not checked. This should be settled before any feature depends on a login.

## Are there ready-made mineral maps that can be read by bounding box?

### Takeaway
For Iran there is one useful ready-made map: the USGS argillic/phyllic polygons (download once, then clip locally). The good five-class USGS map covers only the western US, which makes it ideal for testing the method. Global products are too coarse for prospecting.

### Cited Findings
- Iran: USGS SIR 2010-5090-O, polygons, one 19.3 MB download, no map service listed on the report page — [USGS](https://pubs.usgs.gov/sir/2010/5090/o/index.html) [tested]
- Western US: five alteration classes from ASTER, readable by bounding box through WMS; output formats include PNG, TIFF and GML — [USGS WMS](https://mrdata.usgs.gov/services/alteration?request=GetCapabilities&service=WMS&version=1.3.0) [tested]
- Australia: AlOH, MgOH, FeOH, kaolin and related layers readable by bounding box — [NCI WMS](https://gsky.nci.org.au/ows/aster?service=WMS&request=GetCapabilities&version=1.3.0) [tested]
- Global EMIT L3: 10 minerals at 0.5 degree, about 50 km, one 22 MB file. Made for dust and climate models — [CMR record EMITL3ASA v2](https://cmr.earthdata.nasa.gov/search/concepts/C3147269019-LPCLOUD.umm_json) [tested]
- Global ASTER emissivity: 100 m in 1-degree tiles; a quartz index can be computed from its five bands — [CMR record AG100](https://cmr.earthdata.nasa.gov/search/concepts/C2763266348-LPCLOUD.umm_json) [tested]; [index formula](https://ecat.ga.gov.au/geonetwork/srv/api/records/c3e62161-0fe4-2149-e044-00144fdd4fa6) [full]
- Global ECOSTRESS silica: about 1 km, one 2.5 GB file — [CMR](https://cmr.earthdata.nasa.gov/search/collections.json?short_name=ECO_L3G_WPS) [tested]

### Inferences
- Because the same author used the same method in both places, the western US map is a fair stand-in for judging what the Iran polygons can do. In the own test the answer for argillic and phyllic was: nothing beyond relief.
- EMIT L3 (50 km) and ECOSTRESS silica (1 km) should not be used as prospecting layers.

### Gaps
- No global 60 m EMIT mineral mosaic, and no ready-made propylitic or silica map of Iran, was found.
