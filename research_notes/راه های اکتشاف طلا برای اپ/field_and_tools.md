# Low-cost ground stage of gold exploration, and app/tool features worth copying

Compiled 22 Dec 2026. Evidence tags used on each finding:
**[read]** = the source text (or a tool extraction of the page itself) was read. **[snippet]** = seen only as a search-result excerpt or abstract; full text not retrieved, so quote with care. **[vendor]** = seller or lab describing its own product.
"My calculation" and everything under *Inferences* is not sourced fact.

## 1. Workflow from region to drilling: success rates and costs

### Takeaway
Exploration is a funnel: cheap wide work must kill most targets before drilling. A satellite target is at the top of the funnel, where published odds of ending in a mine are about 0.03–0.5% for greenfield work. No map proves gold; proof starts with repeatable laboratory assays from located samples and is only settled by drilling.

### Cited Findings
- Standard stage scheme (Lord et al. 2001, as reproduced by Kreuzer et al. 2008): A project generation → B prospect definition / reconnaissance → C systematic drill testing → D resource delineation → E feasibility. [read] — [Kreuzer et al. 2008](https://lumivero.com/wp-content/uploads/KreuzerEtal2008_LinkingMineralDepositModelsToRiskAnalysisAndDecisionMakingInExploration.pdf)
- Typical industry success, defined as discovery of a deposit that becomes a mine: **0.0003 to 0.005 for greenfields (1 in 3,300 to 1 in 200)** and **0.01 to 0.05 for brownfields (1 in 100 to 1 in 20)**. [read] — [Kreuzer et al. 2008, citing Kreuzer 2007](https://lumivero.com/wp-content/uploads/KreuzerEtal2008_LinkingMineralDepositModelsToRiskAnalysisAndDecisionMakingInExploration.pdf)
- Later-stage conditional odds in the same paper: adequate resource given a first ore-grade drill hit ≈ **0.30** (range 0.10–0.50); successful feasibility ≈ **0.85** (0.75–0.95). The paper credits these to unpublished data by P. Guj. [read] — [Kreuzer et al. 2008](https://lumivero.com/wp-content/uploads/KreuzerEtal2008_LinkingMineralDepositModelsToRiskAnalysisAndDecisionMakingInExploration.pdf)
- Canadian government guide: "Fewer than 1 in 10 000 mineral showings discovered actually become a mine"; a promising showing usually needs at least 7–10 years before a mine starts. [read] — [Natural Resources Canada, Exploration and Mining Guide](https://prod-natural-resources.azure.cloud.nrcan-rncan.gc.ca/sites/nrcan/files/mineralsmetals/files/pdf/abor-auto/mining-guide-eng.pdf).
- An older estimate gives discovery odds of 100:1 to 500:1 (1977, CIM Bulletin). [snippet] — [CIM](https://store.cim.org/fr/un-certain-exploration-facts-from-figures)
- These figures do **not** measure the same thing (per showing, per project, per discovery), so they should not be averaged.
- Average cost per discovery worldwide, deposits of at least "Moderate" size, in 2023 US dollars: $65M for 1975–2005, tripled to **$218M for 2011–2020**. All minerals, industry-wide, failures included. [read] — [MinEx Consulting, Oct 2023](https://minexconsulting.com/wp-content/uploads/2023/11/IMARC-Presentation-31-Oct-2023.pdf)
- Drilling "typically several hundreds of dollars per metre once all costs are accounted for"; one season's drill program from over C$100,000 to C$1M or more. Undated in the text; guide is from about 2012–13. [read] — [Natural Resources Canada](https://prod-natural-resources.azure.cloud.nrcan-rncan.gc.ca/sites/nrcan/files/mineralsmetals/files/pdf/abor-auto/mining-guide-eng.pdf)
- Worked example for one porphyry copper-gold target (not a price list, about 2008, currency not stated beside the figures): first pass of 4 holes to 300 m ≈ $0.3M; resource drilling ≈ $4M; feasibility ≈ $10M. [read] — [Kreuzer et al. 2008](https://lumivero.com/wp-content/uploads/KreuzerEtal2008_LinkingMineralDepositModelsToRiskAnalysisAndDecisionMakingInExploration.pdf)
- Indicative drilling-rate ranges quoted for 2026: reverse circulation about $30–55/m, diamond core about $110–250/m before extras, and extras often double the base rate. Secondary blog source, low confidence. [snippet] — [Farmonaut, citing a Novo Resources glossary](https://farmonaut.com/mining/surface-exploration-drilling-program-price-cost-factors)
- Iran: an official at a hackathon put exploration drilling in mining and oil at **over 10 million toman per metre** (Tir 1404 / mid-2025). A spoken estimate, not a tariff, and not gold-specific. [snippet] — [Taadol newspaper](https://www.taadolnewspaper.ir/fa/news/372007/هوش-مصنوعي-تا-۳۰-درصد-هزينه-حفاري-معدن-را-كاهش-مي‌دهد)
- A review of 13 years of gold work around Granny Smith (Laverton, Western Australia) argued that spending too much time and money before drill-testing the best targets is a major source of lost value. [snippet] — [Etheridge, scite.ai listing](https://scite.ai/authors/mike-etheridge-JW8zM0)

### Inferences
- **What counts as "proof of gold", cheapest first** (my synthesis):
  1. a catchment that is anomalous, repeats in a duplicate, and has matching pathfinders;
  2. a coherent soil anomaly across several neighbouring samples, not one spike;
  3. gold in outcrop or trench channel samples with passing blanks and standards;
  4. drill intersections. Steps 1–3 show that gold is present; only step 4 onward shows a deposit.
- Suggested spending rule: at each gate, carry forward only the best few targets and record why the others were dropped.
- App value: replace a bare "score" with a **stage tracker** for each target (map → visited → sediment → soil → channel → drill) plus a "reason rejected" field. The app's own README reports its radar score is close to random against known US gold sites (55% vs 50%), so its realistic job is choosing where and how to test cheaply, not predicting gold.
- An honest on-screen line: "of targets at this stage, published greenfield success is roughly 1 in 200 to 1 in 3,300."

### Gaps
- No open source gave a full stage-by-stage conversion table (reconnaissance → drill target → ore hit). The often-quoted Lord et al. (2001) table was not found in full text.
- No official Iranian tariff for geochemical sampling, trenching or core drilling (1404/1405) was found.

## 2. Sampling methods, and choosing sample points from a DEM

### Takeaway
Stream sediment is the best first ground test: one sample checks a whole catchment. For gold, sample size, grain size and catchment area decide whether the test can work at all, and all three can be computed by the app. For dry Iranian terrain, do an orientation survey first, because the "standard" −80 mesh may not be the best fraction there.

### Cited Findings
**Density and siting**
- Fletcher's review (Exploration '97): conservative routine spacing is about **1 sample per 200 m along 1st–3rd order streams, and immediately upstream of confluences**; perhaps 1 per 10 km² where heavy-mineral behaviour is exploited. Take more than one sample type, because pan concentrate and sediment often disagree for gold. [read] — [Fletcher 1997](https://www.911metallurgist.com/wp-content/uploads/2015/10/Stream-Sediment-Geochemistry-in-Todays-Exploration-World.pdf)
- British Geological Survey practice: sample low-order streams, generally 1st–3rd order. First-order basins are generally under 10 km², third/fourth order over 100 km². [read] — [Johnson, BGS sampling chapter](https://nora.nerc.ac.uk/id/eprint/879/1/SamplingChapter_finaldraft.pdf)
- BGS examples: about 1 per 15 km² in Sumatra (reconnaissance); **1 per km² in the semi-arid Anti-Atlas, Morocco**. There, streams are dry for more than 10 months a year, and **a coarser fraction worked better** for mineralisation anomalies. [read] — [BGS](https://nora.nerc.ac.uk/id/eprint/879/1/SamplingChapter_finaldraft.pdf)
- BGS site rules: always upstream of tracks and roads; avoid bank collapse and places where animals drink; stay above mine waste or drains; walk 50–100 m upstream to check. Wind-blown material can make a sample unrepresentative of its basin. [read] — [BGS](https://nora.nerc.ac.uk/id/eprint/879/1/SamplingChapter_finaldraft.pdf)
- Iran, Varzaghan 1:100,000 sheet: 1,067 samples at **1 per 2 km²**; gold by fire assay, detection limit 1 ppb; gold median 3.2, mean 8, maximum 95 ppb. The paper gives the fraction as both "<80 µm" and "−80 mesh" (these differ; −80 mesh is about 177 µm). [read] — [Comptes Rendus Geoscience 2018](https://comptes-rendus.academie-sciences.fr/geoscience/articles/10.1016/j.crte.2018.02.003)
- Iranian Geological Survey sheet reports on data.gov.ir describe about 500 g of active sediment sieved to −80 mesh, sample counts set by drainage density, and separate heavy-mineral samples. [snippet] — [data.gov.ir report, Garmab sheet](https://data.gov.ir/dataset/6b6aac00-d06b-4663-8ebe-aef618dbd7d3/resource/791386a5-ff72-416f-bd13-00efb10c17b5/download/report_garmab.pdf)

**Dilution formula (Hawkes 1976)** [read in] [Fletcher 1997](https://www.911metallurgist.com/wp-content/uploads/2015/10/Stream-Sediment-Geochemistry-in-Todays-Exploration-World.pdf)
- `Mem·Am = Aa·(Mea − Meb) + Am·Meb`, where Mem = metal content of the source, Am = source area, Aa = catchment area above the sample, Mea = metal content of the sample, Meb = background.
- **Productivity: `P = Aa·(Mea − Meb)`**, constant downstream in the ideal model. Assumes uniform erosion, uniform background, and no transfer of metal between fractions or water.
- Because of dilution, the length of an anomaly train matters less for ranking than catchment size.
- Failure mode: where a stream runs in its own alluvium ("decoupled" from its slopes), it can miss mineralisation completely (Namosi, Fiji example).
- Catchment area alone is not a complete measure of dilution; an Iranian study added main-stream slope and relief ratio (Shahrestani & Mokhtari 2017). [snippet] — [scite.ai listing](https://scite.ai/authors/shahed-shahrestani-ZZz2y)
- Queensland gold test (2026, open licence CC BY 4.0): background estimated from lithology by regression, then dilution-corrected residuals. Deep samples (60–90 cm) matched **26 of 30** known gold clusters, against 14 of 30 for raw surface samples. [read, abstract page] — [Shahrestani et al. 2026](https://researchonline.jcu.edu.au/92426/)

**Grain size and sample weight**
- For gold and other heavy minerals, fractions under 100 µm give the strongest and most consistent anomalies in most case histories; "−80 mesh is no panacea". Fletcher warns that fine fractions suit less well in arid or high-relief areas where coarse rock fragments carry the metal. [read] — [Fletcher 1997](https://www.911metallurgist.com/wp-content/uploads/2015/10/Stream-Sediment-Geochemistry-in-Todays-Exploration-World.pdf)
- Chance of missing an anomaly from one 30 g sample (gold as 53 µm spheres): **5 ppb 85%, 10 ppb 75%, 25 ppb 50%, 50 ppb 22%, 100 ppb 5%**. An average of 3 grains gives >95% detection; 20 grains gives about ±45% precision. [read] — [Fletcher 1997, Table 3](https://www.911metallurgist.com/wp-content/uploads/2015/10/Stream-Sediment-Geochemistry-in-Todays-Exploration-World.pdf)
- Alaska state guidance: collect up to 20 kg of −10 mesh (or 10 kg of −18 mesh); composite about six sub-sites; experienced crew needs 20 min to 1 h per site. A single 16-inch pan holds only about 7.3 kg, so one pan finds only extreme anomalies. [read] — [Alaska DGGS RI 88-13](https://dggs.alaska.gov/webpubs/dggs/ri/text/ri1988_013.pdf)

**BLEG (bulk leach extractable gold, done by a laboratory)**
- Uses samples of over 1 kg, so rare grains are less likely to be missed. Weakness: varying amounts of fines change the result. A helicopter-supported Southeast Asian programme cost US$1,200 per site (1996). [read] — [Fletcher 1997](https://www.911metallurgist.com/wp-content/uploads/2015/10/Stream-Sediment-Geochemistry-in-Todays-Exploration-World.pdf)
- With 2 kg of −40 mesh, 4 ppb is reliable (±50%) only if the gold is about 65 µm or finer; two 0.22 mm flakes would turn 4 ppb into 20 ppb. Follow clusters, not isolated highs. [read] — [Marshall 2002](https://smedg.org.au/old_site/MeaningfulAu.htm)
- Ahar, Iran: BLEG and conventional −80 mesh sediment gave almost the same gold anomaly zones. Sources conflict on which method had 620 and which 422 samples. [snippet] — [SID paper](https://sid.ir/paper/230855/en); [data.gov.ir report](https://data.gov.ir/dataset/ee35ff5e-0592-4a2b-8f04-b47297f514a4/resource/863dc284-b163-4619-a839-1c7fcfa4b328/download/final_bleg_ahar.pdf)
- BLEG is not always better: at Mt Bini, Papua New Guinea, it showed no distinct train at reconnaissance level while pan concentrates did. [read] — [Fletcher 1997, Fig. 8](https://www.911metallurgist.com/wp-content/uploads/2015/10/Stream-Sediment-Geochemistry-in-Todays-Exploration-World.pdf)

**Panned concentrate**
- BGS: pan <2 mm material down to 20–40 g of heavy minerals; inspect with a hand lens. [read] — [BGS](https://nora.nerc.ac.uk/id/eprint/879/1/SamplingChapter_finaldraft.pdf)
- Very fine gold "from Carlin type and some epithermal type deposits may go undetected" in a pan. [read] — [Marshall 2002](https://smedg.org.au/old_site/MeaningfulAu.htm) Zarshuran and Agh-Darreh near Takab are described as Carlin-type / sediment-hosted disseminated gold. [read] — [J. Mining & Environment](https://jme.shahroodut.ac.ir/article_1219.html)

**How far downstream does gold show?**
- Very variable. Batu Hijau (Indonesia) was found from an anomalous clay-size sample **12 km downstream**. [read, abstract] — [USGS review 2023](https://www.usgs.gov/publications/stream-sediment-geochemistry-mineral-exploration-a-review-fine-fraction-clay-fraction)
- Kuh-Zar, Damghan (dry Iran): gold concentrates about **700 m** from the source, other metals about 1,200 m; most useful fraction 0.063–0.425 mm. [snippet] — [J. Stratigraphy & Sedimentology Researches 2018](https://doaj.org/article/5193b68adc484ac2a6c06634c682ad77)
- Coarse heavy grains can also create false anomalies far below the source, for example at high-energy bars. [read] — [Fletcher 1997](https://www.911metallurgist.com/wp-content/uploads/2015/10/Stream-Sediment-Geochemistry-in-Todays-Exploration-World.pdf)

**Soil, chip and channel**
- Two-pass soil grid: 200×200 m, then 50×50 m around hits. For a 2×2 km block this takes **221 samples instead of 1,681**. [read, vendor] — [SGS](https://www.sgs.com/-/media/sgscorp/documents/corporate/brochures/sgs-canada-inc-minerals-sampling-grids-for-mmi-geochemistry-and-greenfields-exploration.cdn.en-CA.pdf)
- Quality ranking for coarse-gold ore: **saw-cut channel is best**; hand-cut channel is hard to keep uniform; chip sampling is "susceptible to extreme errors"; grab sampling has high error and poor precision. [read] — [Minerals 2018, 8(6), 232](https://www.mdpi.com/2075-163X/8/6/232)
- Channel dimensions from the same review: 5–10 cm wide and 2.5 cm deep, giving **3–6 kg per metre** (about 4 kg for a 1 m saw-cut); sample lengths generally 0.3–1.2 m, broken at geological contacts. [read] — [Minerals 2018, 8(6), 232](https://www.mdpi.com/2075-163X/8/6/232)

### Inferences
- **Maximum useful catchment (my rearrangement of Hawkes):** `Aa_max = Am·(Mem − Meb)/(T − Meb)`, T = lowest value you would call anomalous. Example: 0.1 km² source at 1 g/t, background 2 ppb → 22 ppb in a 5 km² catchment, 12 ppb at 10 km², 4 ppb at 50 km². So for small targets keep catchments under about 5–10 km²; a sample from a big river proves nothing.
- **Sample mass needed for 3 grains on average** (my calculation, solid spheres, density 19.3): at 10 ppb, 0.45 kg for 53 µm gold but 3 kg for 100 µm gold. Flaky gold needs less. (Fletcher uses a rounder 1 µg per 53 µm grain; the sphere formula gives 1.5 µg.)
- **Proposed app algorithm for sample points:**
  1. Fill sinks, compute flow direction, accumulation, streams and Strahler order from the Copernicus DEM already downloaded.
  2. Candidate points: just above confluences on 1st–3rd order streams, catchment 1–10 km².
  3. Drop or flag points below roads, settlements, mines or dumps, and points on wide alluvial plains (low slope), where streams are decoupled; suggest soil lines there.
  4. Pick the set that covers the most target area with the fewest samples (greedy set cover), weighted by walking access.
  5. Show each point's catchment outline, area, and the smallest deposit it could detect.
- After results return: import the lab CSV, correct for background by rock type, compute P per catchment, and colour **catchments**, not dots.
- For Iran, run an orientation test below a known gold occurrence using at least two fractions (e.g. −80 mesh and 0.063–0.425 mm) before buying a full survey.

### Gaps
- Kuh-Zar, Ahar BLEG and Iranian Geological Survey reports could not be opened in full (site blocks or very slow server); verify before quoting.
- No authoritative handbook was found giving a fixed soil grid or trench spacing for gold. The channel figures above come from a mine-sampling review, not a surface-exploration manual.

## 3. Cheap instruments

### Takeaway
A portable XRF is useful for arsenic and other pathfinders, not for gold. A metal detector finds only coarse nuggets near the surface, so a silent detector says nothing about fine-grained gold. Neither replaces a lab assay.

### Cited Findings
**Portable XRF**
- Manufacturer: handheld XRF does **not** support direct low-level gold measurement in geological samples; fire assay is the method of choice. As, Zn, W and Se overlap gold and can create false positives. Direct gold is workable only in special cases such as quartz veins above 5 ppm. [read, vendor] — [Evident](https://ims.evidentscientific.com/en/applications/portable-xrf-for-gold-au-and-au-pathfinders-for-mineral-exploration-and-ore-body-vectoring-1)
- Best-case detection limits (120 s per beam, clean silica): As, W, Zn 1 ppm; Cu, Pb, Bi, Sb, Ag 2 ppm. [read, vendor] — [Evident](https://ims.evidentscientific.com/en/applications/portable-xrf-for-gold-au-and-au-pathfinders-for-mineral-exploration-and-ore-body-vectoring-1)
- Independent lab view: such limits are "rarely possible to attain in geological samples". Arsenic, tungsten and zinc may read falsely as gold, and lead as arsenic. pXRF is "an indicative geochemistry tool"; use for resource estimates or transactions carries significant risk. [read] — [ALS technical note](https://edge.sitecorecloud.io/alsgroupusa347e-alsgroup8904-alsglobalpr1dd3-c9a5/media/alsglobal/resources-grid/portable-xrf-for-exploration-and-mining.pdf)
- Vendor case, Sonora: 80–90% correlation of pXRF with ICP-MS in soil. [snippet, vendor] — [Evident](https://ims.evidentscientific.com/en/applications/customer-case-study-soil-geochemistry-by-pxrf-at-the-sonora-project-mexico)
- Price: a new entry-level handheld is about US$20,000–22,500 (2026 reseller guide, low confidence; makers quote on request). [snippet] — [originalpricing.com](https://originalpricing.com/?p=2324)

**Metal detectors**
- Response depends on target surface area rather than mass; depth rarely exceeds 10–15 m even for sizeable conductors. [read] — [US EPA](https://www.epa.gov/environmental-geophysics/electromagnetic-methods-metal-detectors)
- No detector can sense particles of gold dust; specialised units can respond to pinhead-sized pieces, and mineralised ground reduces depth. Older hobby/trade source, not a controlled test. [read] — [goldgold.com](https://goldgold.com/?p=887)
- Iran: buying, selling, holding or using a detector **without a cultural-heritage permit is an offence** (4 Dey 1403 / Dec 2024). [read] — [Donya-e-Eqtesad](https://donya-e-eqtesad.com/fa/tiny/news-4136702)

**Drone magnetics**
- Does not detect gold; maps magnetic rocks, faults and magnetite destruction. A vendor claims it is 5× faster and 10× cheaper than ground work; a practitioner notes helicopters can be cheaper over large areas. Not independently measured. [snippet, vendor] — [SPH Engineering](https://www.sphengineering.com/applications/drone-magnetic-survey-mineral-exploration); [Hammer](https://medium.com/hammer-news/magnetic-surveys-with-drones-uavs-key-considerations-400e1876092d)

**Mercury in soil gas**
- At Cortez, Nevada, mercury in soil gas correlated well with gold-bearing rock under up to 100 feet (about 30 m) of gravel, better than mercury in soil did. Readings vary with barometric pressure and cover thickness. [read] — [USGS Circular 609, 1969](https://pubs.usgs.gov/circ/1969/0609/report.pdf)

### Inferences
- Cheap order of work: visual logging and panning → pXRF screening of dried, sieved samples for As–Sb–Pb–Cu → send all sediment and only the best soil/rock samples for gold assay. Rent or share a pXRF rather than buy.
- App rule: if a user imports a pXRF "Au" value, show a warning and do not map it as gold; map As, Sb, Pb, Cu instead, and flag Au readings that coincide with high As, W or Zn.
- Drone magnetics is worth buying only after geochemistry has confirmed a target.
- Mercury soil gas is a specialist follow-up, not a first step.

### Gaps
- No independent depth-versus-nugget-size test, no real drone-magnetics contractor quote, and no price or usefulness data for handheld hyperspectral instruments were obtained.
- Arne et al. (2014), the main peer-reviewed pXRF gold study (DOI 10.1144/geochem2013-233), was not accessible.

## 4. Assay methods, QA/QC, nugget effect, laboratories and prices

### Takeaway
For first-pass sediment and soil, a 30 g aqua regia ICP-MS package gives gold at sub-ppb level plus pathfinders for about US$37. For rock with possible coarse gold, use fire assay and then metallic-screen assay. Always hide blanks, standards and duplicates in the batch.

### Cited Findings
**Benchmark prices: Actlabs (Canada), USD schedule dated 27 Aug 2026** [read] — [Actlabs](https://actlabs.com/wp-content/uploads/2026/08/Actlabs_Geochemistry_Schedule_of_Services_2026-08-27_USD.pdf)

| Method | Sample | Gold range | US$ |
|---|---|---|---|
| Fire assay, AA finish | 30 g | 5–5,000 ppb | 20.00 |
| Fire assay, ICP-OES | 30 g | 2–30,000 ppb | 21.10 |
| Fire assay, ICP-MS | 30 g | 0.5–30,000 ppb | 27.85 |
| Aqua regia ICP-MS, gold only | 30 g | 0.5–2,000 ppb | 21.75 |
| Aqua regia multi-element incl. Au, As, Sb, Hg, Te, Bi (UT2-M) | 0.5 / 15 / 30 g | from 0.5 ppb | 25.25 / 33.95 / 37.40 |
| BLEG, ICP-MS | 1,000 g | 0.1–10,000 ppb | 49.35 |
| Metallic screen fire assay | 500 / 1,000 g | from 0.03 g/t | 76.55 / 85.70 |
| Rock crush, split, pulverise | <7 kg | n/a | about 12.40 |
| Dry and sieve soil/sediment | up to 1 kg | n/a | about 5 |

- The lab notes aqua regia is a partial digestion (gold is "usually", not always, dissolved) and that gold is only semi-quantitative on a 0.5 g portion. Metallic screen sieves at 149 µm and assays the whole coarse fraction. [read] — same source

**Nugget effect**
- One 125 µm flake per kg turns a true 5.5 ppb into about 72 ppb in one 50 g portion out of twenty, and 2 ppb in the rest. Re-assaying exposes it. [read] — [Marshall 2002](https://smedg.org.au/old_site/MeaningfulAu.htm)
- In a British Columbia survey (threshold 10 ppb), 10 g portions missed 13 anomalous samples; 30 g portions missed 3. [read] — [Fletcher 1997, Fig. 13](https://www.911metallurgist.com/wp-content/uploads/2015/10/Stream-Sediment-Geochemistry-in-Todays-Exploration-World.pdf)

**QA/QC**
- CIM 2018 guideline: include external blanks, certified reference materials and duplicates, plus check samples at a third-party lab, often enough for statistical confidence. It sets **no fixed percentage**. Keep chain of custody. [read] — [CIM 2018](https://www.bcsc.bc.ca/uploadedFiles/For_Companies/Mining/CIM%20Mineral%20Exploration%20Best%20Practices%20Guidelines%20November%2023,%202018.pdf)
- BGS: 5 of every 100 numbers are blind controls (1 duplicate, 2 replicates, 2 reference materials), about **8%** of submissions counting originals; **double the duplicates and replicates when the survey has under 500 samples**. Collect in random number order. [read] — [BGS](https://nora.nerc.ac.uk/id/eprint/879/1/SamplingChapter_finaldraft.pdf)
- Quebec protocols actually used 1–6.6% at early stages and 2.5–10.3% at advanced stages. [snippet] — [CONSOREM 2013-05](https://consorem2.uqac.ca/production_scientifique/2013_05/2013-05_Final.pdf)

**Laboratories in Iran**
- **Zarazma (زرآزما)**: founded 1384, central lab in Parand industrial town; branches/offices in Tehran, Bandar Abbas, Kerman, Zanjan, Isfahan, Tabriz; states ISO/IEC 17025 and 9001. Services: preparation, fire assay on 25–30 g with ICP-OES, Au-Pt-Pd, cyanide-leach assay, multi-element ICP, mineralogy. No public price list. [read, vendor] — [zarazma.com](https://zarazma.com)
- It also markets "AuME+" (microwave digestion, gold plus pathfinders, ppb-level) as a cheaper alternative to fire assay; that is the lab's own claim. [read, vendor] — [Zarazma](https://zarazma.com/blog/%D8%B1%D9%88%D8%B4-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%A2%D9%86%D8%A7%D9%84%DB%8C%D8%B2-%D8%B7%D9%84%D8%A7-%D9%88-%D8%B9%D9%86%D8%A7%D8%B5%D8%B1-%D8%B1%D8%AF%DB%8C%D8%A7%D8%A8-aume/)

### Inferences
- **Lab budget for one 20×20 km scene (my calculation, Canadian prices, no field cost or freight):** 1 sample per 5 km² = 80 sites, plus 8% controls ≈ 87 samples × about US$42 (prep + 30 g UT2-M) ≈ **US$3,700**. A follow-up two-pass soil grid of 221 samples ≈ US$9,300, against ≈ US$71,000 for the single dense grid.
- Iranian prices will differ; these only show proportions. Whether a Canadian lab can accept Iranian samples was not checked.
- Assay ladder: BLEG or 30 g aqua regia for sediment/soil → 30–50 g fire assay for rock → metallic screen when duplicates disagree or gold is visible.
- App features: sample-number generator with hidden control slots; printable labels and lab submission sheet; import checks (blank too high, standard outside ±3 SD, duplicate mismatch) that mark the batch as "not trusted"; below-detection values kept as "<LOD".

### Gaps
- **No Iranian price per assay was found** (Zarazma, Geological Survey, Iran Mineral Processing Research Center). Needs a phone or e-mail quote; let the user type their own prices into the app.

## 5. Old workings, place names and plants

### Takeaway
Ancient workings are the strongest cheap clue here: a survey of the Takab region says many modern Iranian mines were rediscovered through them. Place names are plausible but untested, and plants are a research-stage aid. All are desk-study hints that need a licence and sampling to follow up.

### Cited Findings
- Momenzadeh and co-authors surveyed ancient mining and ore-processing sites over 5,000 km² around Takht-e Soleyman (Takab), including Zarshuran and Agh-Darreh. The abstract states that many modern mines have been rediscovered through relics of ancient mining in different parts of Iran, and that this is the case in the Takab region. [snippet] — [METALLA 22.2, 2016](https://ojs.ub.rub.de/index.php/METALLA/article/view/11066)
- They cite a medieval account of mountains there with gold, mercury, orpiment (arsenic), lead and silver, a set that matches known pathfinders. [snippet] — same source
- Deh Hosein (copper–tin) shows how old workings look on the ground: rows of large ellipsoidal depressions along mineralised horizons across 4.5 × 6 km. [snippet] — [Cambridge core reader](https://www.cambridge.org/core/product/6934B1432462719154CD7D6E3187B20A/core-reader)
- Counter-example: the Sukari area in Egypt is described as having a lack of ancient gold exploration, unlike most of the Eastern Desert. Absence of old workings does not rule out gold. [snippet] — [Scientific Reports 2023](https://link.springer.com/article/10.1038/s41598-023-33947-w)
- Place names: Russian studies catalogue hundreds of mine names (627 gold and crystal objects in the Urals), but no study was found that measures how well names predict deposits. [snippet] — [Izvestiya UrFU 2022](https://doaj.org/article/18dc2b4d307a4acead27cc2538a9fce4)
- Plants, Takab: *Astragalus* is a dominant genus at Agh-Darreh and Zarshuran, and its element content can reflect metal mineralisation. The area's old name, Tikan Tapa, refers to the abundance of this plant, **not** to gold, which shows how place names can mislead. [read, abstract and introduction] — [J. Mining & Environment](https://jme.shahroodut.ac.ir/article_1219.html)
- Plants, Australia: *Eucalyptus* over the Freddo deposit carried gold particles in its leaves; CSIRO reports deposits about 30 m deep in some of this work. National Geographic gives an average of about 46 ppb in leaves. [snippet] — [Lintern et al. 2013](https://www.nature.com/articles/ncomms3614); [CSIRO](https://www.csiro.au/en/news/All/News/2013/October/Gilding-the-gum-tree--scientists-strike-gold-in-leaves); [National Geographic](https://www.nationalgeographic.com/science/article/131022-gold-eucalyptus-leaves-mining-geology-science)

### Inferences
- App: an optional **"old workings and names" layer**. Search open gazetteers/OpenStreetMap for زر، طلا، معدن، کان، کوره، سرباره, "شدادی", and Turkish قزل / آلتین. Show as a hint with low weight. Names with زر also mean "yellow", and قزل also means "red", so false hits are certain.
- Let users record pits, slag and dumps as observations with photos, separately from geology.
- Warn that such sites may be protected heritage: record only, no digging.
- If old workings are used in scoring, test the layer against known mines first, exactly as the app already tested its radar score.

### Gaps
- METALLA full text blocked automated access; no Iranian statistics on the share of gold mines with ancient workings.
- No evidence found on Persian place names as a predictor. No usable gold-indicator plant protocol for Iran.

## 6. Existing apps and open-source tools

### Takeaway
The useful gap is not another 3D modeller. It is a simple Persian tool that joins satellite targets, catchment-based sample planning, field logging and assay checking. Most building blocks are open source, but some licences restrict copying code.

### Cited Findings

| Tool | What it does that matters | Licence / status |
|---|---|---|
| EIS Toolkit + EIS QGIS plugin (EU project, Geological Survey of Finland among partners) | Prospectivity mapping, guided wizard, statistics and machine-learning tools | Toolkit EUPL-1.2; needs **Python 3.9–3.10**; last code push Jul 2025 [read] — [GitHub](https://github.com/GispoCoding/eis_toolkit), [plugin](https://plugins.qgis.org/plugins/eis_qgis_plugin/) |
| EnMAP-Box | Imaging-spectroscopy tools inside QGIS | GPL-3.0; pushed 21 Dec 2026 [read] — [GitHub](https://github.com/EnMAP-Box/enmap-box) |
| QField | QGIS projects on a phone, fully offline, optional cloud sync | GPL-2.0 or later; very active [read] — [GitHub](https://github.com/opengisch/QField) |
| Mergin Maps mobile | Open QGIS projects on a phone, offline | GPL-2.0; active [read] — [GitHub](https://github.com/MerginMaps/mobile) |
| WhiteboxTools | Large geospatial analysis toolbox | MIT; active 2026 [read] — [GitHub](https://github.com/jblindsay/whitebox-tools) |
| pyrolite | Geochemical data handling and plots | MIT; active [read] — [GitHub](https://github.com/morganjwilliams/pyrolite) |
| LoopStructural | 3D geological modelling library | MIT; active [read] — [GitHub](https://github.com/Loop3D/LoopStructural) |
| Macrostrat | Geological map/column data platform | Apache-2.0; active [read] — [GitHub](https://github.com/UW-Macrostrat/macrostrat) |
| StraboField / StraboSpot | Structural field notes, offline maps, sync | Platform described as open source, US NSF-supported [snippet] — [App Store](https://apps.apple.com/us/app/strabofield/id1555903455) |
| FieldMove Clino | Phone compass-clinometer, stereonet, offline basemaps | Commercial vendor (Petroleum Experts) [snippet] — [App Store](https://apps.apple.com/app/id647463813) |
| Leapfrog Geo (Seequent) | Implicit 3D models from drillholes, maps, geophysics | Commercial; price on enquiry [snippet] — [Seequent](https://seequent.com/pricing) |
| Micromine; Datamine | Drillhole database, modelling, resource estimation | Commercial; vendor quote [snippet] — [Capterra](https://www.capterra.com/p/129663/Micromine/) |

- A PDAC article calls commercial tablet apps such as FieldMove less versatile, and QField customisable but with a somewhat steep learning curve. [snippet] — [PDAC 2019](https://www.pdac.ca/priorities/access-to-land/geoscience/blog/geoscience/2019/12/16/open-source-tablet-geologizing-qfield-applications-for-mineral-exploration)
- A 2023 alteration study in Egypt's Eastern Desert "strongly recommend[s] combining ASTER and Sentinel 2 results", using band ratios, relative band depth, directed PCA and constrained energy minimisation. [read] — [Scientific Reports 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10164183/)
- Google Earth Engine was used to map argillic alteration at the Ovacik epithermal gold-silver district; no public app with a user-drawn area was confirmed. [snippet] — [J. SAIMM](https://saimm.emnuvens.com.br/jsaimm/article/view/1775)

### Inferences
**Recommended additions, in priority order (value for money):**
1. **Sample planner from the DEM**: catchments, numbered points, coverage, smallest detectable source (section 2). Reuses data the app already downloads.
2. **Field package export**: GeoPackage plus a ready QField/QGIS project with Persian forms (sample type, fraction, weight, stream width, float, contamination, photo, GPS accuracy) and offline tiles. Cheaper than writing a mobile app.
3. **Assay import and QA/QC**: lab CSV matching, blanks/standards/duplicates, <LOD handling, productivity by catchment, anomaly map.
4. **Sample-size and miss-probability calculator** (Poisson: `P(miss) = e^(−n)`, n = expected grains). Small to build, stops wasted money.
5. **Budget and stage tracker** with user-entered local prices and stop/go gates.
6. **Known-occurrence, old-working and place-name layers**, validated before scoring.
7. **ASTER alteration layer** beside Sentinel-2.
8. **Fraud warning page** (section 7).

**Do not build:** 3D ore modelling or resource estimation. There is no drill data at this stage, and established packages already do it.

**Technical cautions:** the README says the app needs Python 3.14, but EIS Toolkit requires 3.9–3.10, so it would need a separate environment. GPL (QField, EnMAP-Box) and EUPL code should be used side by side through files, not pasted in, unless the app adopts a compatible licence. MIT and Apache-2.0 tools are the easiest to include.

### Gaps
- Licences for GemPy, pysheds, SimPEG, Harmonica, ODK and the EIS QGIS plugin file were not confirmed (API limit or moved repositories). No official Leapfrog/Micromine/Datamine prices.
- Rockhound/Mindat/Rockd apps and OpenMindat data terms were not reviewed.

## 7. Fraud and pseudoscience

### Takeaway
No independent evidence was found that a handheld "long-range locator" or a "satellite NMR/resonance" service can find gold. Closely related devices failed double-blind tests and led to court action. Treat any service that promises gold depth and tonnage from space as unproven until it passes a blind test on known ground.

### Cited Findings
**Handheld long-range locators**
- Described as fraudulent devices sold as metal detectors for gold, drugs or explosives, usually citing a "resonant frequency". They have not been shown to work in blind tests; opened units contained non-functional or dummy circuits, sometimes a pocket calculator. Tertiary source. [read] — [Wikipedia, Long-range locator](https://en.wikipedia.org/wiki/Long-range_locator)
- **Closest rigorous test, of a similar device and not a gold locator:** Sandia National Laboratories, 1998, tested the DKL LifeGuard, sold for detecting people through any material. When the operator knew the answer: 10/10. Double-blind: **6/25, where chance gives 5/25**. "Cannot perform any better than chance." Price US$6,000–15,000. [read] — [Sandia](https://newsreleases.sandia.gov/?p=106262)
- **Quadro Tracker (US, 1993–96):** about 1,000 sold at $400–8,000, marketed for drugs, weapons, people and "precious metal". FBI/Sandia examination found an empty plastic box with a radio aerial. In January 1996 a federal judge barred its sale by mail or interstate carrier. **In the later criminal case the principals were acquitted (January 1997).** [read] — [Wikipedia](https://en.wikipedia.org/wiki/Quadro_Tracker); case: [US v. Quadro Corp., 928 F. Supp. 688](https://law.justia.com/cases/federal/district-courts/FSupp/928/688/1446818/) (opinion text not opened)
- Similar "detector" ADE 651: seller James McCormick was convicted of three counts of fraud in London in 2013. [read] — [Wikipedia](https://en.wikipedia.org/wiki/Quadro_Tracker)

**"Satellite NMR / resonance" services**
- Real surface NMR uses a wire loop on the ground. It excites protons in **groundwater**, reads signals at nanovolt level, and reaches about **100–150 m**; power lines can ruin it. [read] — [US EPA archive](https://archive.epa.gov/esd/archive-geophysics/web/html/nuclear_methods.html)
- GeoResonance claimed in 2014 to have located possible MH370 wreckage off Bangladesh by comparing multispectral images. The search coordination centre said the site was not within the search arc from its data and was satisfied the aircraft lay in the southern part of the arc. This rejected the **location**; it was not a formal ruling on the technology. [read] — [CBS/AP, 30 Apr 2014](https://cbsnews.com/news/australia-dismisses-georesonance-claim-plane-wreckage-near-bangladesh-flight-370-hunt)
- Critics on Metabunk argue that multispectral light cannot carry NMR information, because NMR signals are at radio frequencies. Forum source. [snippet] — [Metabunk](https://www.metabunk.org/threads/debunked-exploration-company-georesonance-believes-it-may-have-found-mh370.3558/page-7)
- The proponents' side: a 2016 journal article by a Kyiv company claims NMR can identify hydrocarbons to 5 km. The abstract gives no independent validation and does not mention gold or satellites. [read, abstract] — [Geosci. Instrum. 5, 551](https://gi.copernicus.org/articles/5/551/2016/)
- Sevastopol researcher N. Kovalev promoted an "NMR geotomograph" for deep fresh water in Crimea in 2020; V. Yudin published a critical review in 2022 and notes earlier claims of a method for finding any mineral. [snippet] — [Yudin 2022](https://sn-geography.cfuv.ru/wp-content/uploads/2022/06/UZ-Geografiya-Geologiya----1-2022-204-218.pdf)

**Iran**
- Donya-e-Eqtesad, "Treasure seekers in the fraudsters' trap" (4 Dey 1403): sellers claim radar and tracker devices need no permit; buyers seldom complain because they fear punishment. The heritage protection commander says such devices are allowed only with a ministry permit. [read] — [Donya-e-Eqtesad](https://donya-e-eqtesad.com/fa/tiny/news-4136702)
- Taadol (26 Farvardin 1405): online treasure-hunting content is often made without scientific basis, to sell goods or defraud. [read] — [Taadol](https://www.taadolnewspaper.ir/fa/news/383110/یک-شغل-غیرمجاز-که-در-بحبوحه-جنگ-رونق-گرفت)

### Inferences
- The step from "ground NMR sees only groundwater to about 150 m" to "satellite NMR cannot see gold at depth" is my inference from the physics, not a quoted ruling. It is strong: the genuine method already struggles with a loop lying on the ground.
- **Blind test to offer users:** give the seller 10 sealed sites or boxes, some with gold, chosen by a third person; agree the pass mark in writing first; pay only on success. At one-in-five odds, 6 of 25 is just luck.
- **Red flags for the app's help page:** exact depth and tonnage without drilling; "secret" physics; no assay certificates; refusal of blind tests; only before-and-after testimonials; full prepayment.
- The app should state its own limits just as plainly: radar and optical images show structure and surface minerals, not gold.

### Gaps
- No court case, regulator warning or controlled test specifically about satellite-NMR **gold** services was found, in Iran or elsewhere.
- No published blind test of a named gold long-range locator was retrieved. The case above is an analogous device.
