# Free, openly downloadable geoscience data (non-satellite-image) for gold prospectivity: Iran and global

How to read this note:
- "Tested" means I called the URL from this PC and looked at the reply. Dates are 2026-12-22 or 2026-12-24. No account was used and no reply was larger than 2 MB.
- "HEAD only" means the file exists and its size is known, but I did not open it.
- "20 km box" tests use boxes of 20 x 20 km centred on Muteh (50.72 E, 33.69 N), Zarshuran/Takab (47.13 E, 36.71 N) and Carlin, Nevada (116.32 W, 40.95 N).
- `AGOL` = `https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services` (the USGS organisation on ArcGIS Online).

**Shortlist to implement first (no account; tested by bounding box unless the table says otherwise):**

| Layer | Iran route | Western US route | Can it separate points inside a 20 km box? |
|---|---|---|---|
| Rock unit, age, lithology text | Macrostrat tiles (GSI 1:1M) | SGMC on AGOL, layer 3, or Macrostrat tiles | Iran: yes, coarsely (15 units at Muteh, 9 at Takab). US: yes (12 units in Macrostrat; 65 SGMC polygons in a 21 x 22 km box) |
| Mapped faults | Macrostrat `lines` layer | SGMC on AGOL, layer 1 | Iran: barely (5 and 2 segments). US: yes (143 segments) |
| Active faults | AFEAD on AGOL, layer 19 | Not covered by AFEAD | Barely (1 fault in each Iranian box) |
| Magnetics | EMAG2v3 image service | EMAG2v3 image service | Weak: 5 x 6 cells, regional trend only |
| Gravity | No tested bounding-box route | USGS GeoTIFF, HEAD/listing only | Iran: no |
| Gold points | MRDS mirror + SW Asia GIS + Wikidata + OSM | MRDS mirror | These are labels, not a map layer |
| Stream-sediment Au, As, Sb | None found open | NURE_Reanalyzed on AGOL | US: yes (18 samples). Iran: no data |

**Service change that affects the current app:** `mrdata.usgs.gov` answered in 1-2 s on 2026-12-22, but every request on 2026-12-24 timed out (20-45 s limit). The app's `sarprospect/data.py` reads MRDS only from that host. A USGS mirror with the same records works (see "Mineral occurrences").

**Limits of these tests:**
- All results come from one PC and its network route on two days. Most of the shortlist sits on `services.arcgis.com`; whether that host opens from an ordinary Iranian connection without a VPN is untested, so check it before relying on it.
- The ArcGIS Online items look like layers uploaded by USGS staff, except SGMC, which ScienceBase links to officially. They could be moved or removed. Cache every reply, and bundle small files as a fallback: flt2cg faults (0.44 MB), the SIR-V porphyry table (0.5 MB) and the merged gold list.

---

## 1. Geological maps: which are digital vectors and downloadable now?

### Takeaway
The Geological Survey of Iran (GSI) 1:1,000,000 map, units and faults, is readable today as vectors without an account, through Macrostrat or a British Geological Survey (BGS) server. I found no open vector source for the 1:250k or 1:100k sheets, and the Iranian portals did not answer from this PC.

### Cited Findings

**Macrostrat (global; best single choice)**
- Macrostrat's Iran layer is source 191, "1:1,000,000 scale Bedrock and Structural geology of Iran", compiled by Sahandi and Soheili for the National Geoscience Database of Iran — [Macrostrat point query, tested](https://macrostrat.org/api/v2/geologic_units/map?lat=33.65&lng=50.7)
- The API reports its licence as CC-BY 4.0 — [same reply](https://macrostrat.org/api/v2/geologic_units/map?lat=33.65&lng=50.7). GSI's own terms on the BGS copy are narrower (below).
- Point query: `https://macrostrat.org/api/v2/geologic_units/map?lat={lat}&lng={lon}`. It returns every map at that point. For Iran prefer `source_id` 191; 147 (1:5M) and 154 (world) are coarser. Fields: `descrip`, `lith`, `t_age`, `b_age`, `best_int_name` — [tested at Muteh](https://macrostrat.org/api/v2/geologic_units/map?lat=33.65&lng=50.7)
- The API has no bounding-box parameter. Documented filters are `scale`, `map_id`, `lat`, `lng`, `strat_name_id`, `unit_id` — [API self-description](https://macrostrat.org/api/v2/geologic_units/map). My polygon query was rejected with "No valid parameters passed".
- For a box, use vector tiles: `https://tiles.macrostrat.org/carto/{z}/{x}/{y}.mvt`. Layer `units` has `map_id, source_id, best_age_top, best_age_bottom, name, age, lith, descrip`; layer `lines` has `type` ("fault") and `descrip` ("major"/"minor") — [tested tile, 6.6 KB](https://tiles.macrostrat.org/carto/10/656/410.mvt)
- The tiles are Mapbox Vector Tiles. The app's environment has no decoder for them, so add the `mapbox-vector-tile` package or a short hand-written one; I decoded them with about 60 lines of Python plus `shapely`.
- 20 km box results at zoom 10 (2026-12-24):

| Box | Tiles / bytes | Distinct units | Fault segments | Largest units |
|---|---|---|---|---|
| Muteh | 4 / 34 KB | 15 | 5 | fan and terrace deposits 53%, greenschist-facies metamorphic rocks 22%, Permian 9%, Precambrian granite (Doran) 3% |
| Takab/Zarshuran | 2 / 18 KB | 9 | 2 | andesitic-basaltic volcanics 34%, limestone-marl 30%, migmatite and gneiss 12% |
| Carlin, NV | 4 / 207 KB | 12 | 143 | Vinini slope assemblage 38%, tuffaceous sediments 24%, Roberts Mountains Formation 3% |

  Source for the table: my point-in-box count over [these tiles](https://tiles.macrostrat.org/carto/10/656/410.mvt).
- In Nevada the same tiles carry the state map (Crafford 2007, 1:250,000) — [tested point](https://macrostrat.org/api/v2/geologic_units/map?lat=40.95&lng=-116.32)

**BGS / OneGeology server (the same GSI 1:1M map, direct from the source chain)**
- One endpoint serves both WMS and WFS: `https://ogc.bgs.ac.uk/cgi-bin/BGS_GSI_EN_Bedrock_and_Structural_Geology/ows`. Layers: `IRN_GSI_1M_BG` (bedrock) and `IRN_GSI_1M_MSF` (faults) — [WFS capabilities, tested](https://ogc.bgs.ac.uk/cgi-bin/BGS_GSI_EN_Bedrock_and_Structural_Geology/ows?service=WFS&version=1.1.0&request=GetCapabilities)
- Avoid WFS GetFeature for small boxes: polygons are not clipped, and 3 features came back as 1.8 MB in 19 s — [tested request](https://ogc.bgs.ac.uk/cgi-bin/BGS_GSI_EN_Bedrock_and_Structural_Geology/ows?service=WFS&version=1.1.0&request=GetFeature&typeName=IRN_GSI_1M_BG&maxFeatures=3&srsName=EPSG:4326&bbox=33.4,50.4,33.9,51.0,EPSG:4326)
- Point sampling works well with WMS GetFeatureInfo and `info_format=application/vnd.ogc.gml`. It returns `GEO_UNIT`, `DESCRIPTIO` and `AGE` in about 1 s; `text/plain` returns an empty record — [tested request](https://ogc.bgs.ac.uk/cgi-bin/BGS_GSI_EN_Bedrock_and_Structural_Geology/ows?language=eng&service=WMS&version=1.3.0&request=GetFeatureInfo&layers=IRN_GSI_1M_BG&query_layers=IRN_GSI_1M_BG&styles=&crs=EPSG:4326&bbox=33.4,50.4,33.9,51.0&width=600&height=500&format=image/png&info_format=application/vnd.ogc.gml&i=300&j=250)
- Licence: no fee, but GSI keeps the copyright. Without a licence you may not "set up a service selling on this material" or use it "without cited reference" — [WMS capabilities](https://ogc.bgs.ac.uk/cgi-bin/BGS_GSI_EN_Bedrock_and_Structural_Geology/ows?language=eng&service=WMS&version=1.3.0&request=GetCapabilities)

**USGS Iran geology (geo2cg), older and coarser**
- Digitised from the 1985 Geological Map of Iran at 1:2,500,000 — [USGS OFR 97-470-G](https://pubs.usgs.gov/of/1997/ofr-97-470/OF97-470G/ofr97470G.pdf) (scale read from the search extract, not the PDF itself)
- By bounding box, as GeoJSON: `AGOL/Iran_Geology/FeatureServer/2/query`. Tested: 15 polygons at Muteh, 6 at Takab. The unit is only a short code in field `GLG` (for example `Tv`, `pCm`, `Q`) — [service](https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/Iran_Geology/FeatureServer)
- As a shapefile (8.9 MB .shp, listing only): [ScienceBase geo2cg](https://www.sciencebase.gov/catalog/item/60ad3db2d34e4043c850f2a0)

**SGMC, State Geologic Map Compilation (48 US states)**
- By bounding box, as GeoJSON: `AGOL/SB_5888bf4fe4b05ccb964bab9d_USGS_SGMC_feature/FeatureServer/3/query` (geology) and `/1/query` (structures). Tested on a 21 x 22 km Carlin box: 65 polygons in 406 KB and 161 lines in 96 KB, about 2 s each — [service](https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/SB_5888bf4fe4b05ccb964bab9d_USGS_SGMC_feature/FeatureServer)
- Useful fields: `UNIT_NAME, AGE_MIN, AGE_MAX, MAJOR1, MAJOR2, MINOR1, GENERALIZED_LITH, STATE, REFERENCE` — same service. Limit: 2000 records per request.
- Units are not matched across state borders, and source scales run from 1:50,000 to 1:1,000,000 — [USGS service description](https://energy.usgs.gov/arcgis/rest/services/Hosted/State_Geological_Map_Compilation/FeatureServer/0) (read from the search extract; that host returned an error when I called it)
- Full download is 436 MB (geodatabase) or 665 MB (shapefile), so use the service — [ScienceBase](https://www.sciencebase.gov/catalog/item/5888bf4fe4b05ccb964bab9d)

Working example for any `AGOL` layer (tested pattern):

```
{AGOL}/{service}/FeatureServer/{layer}/query
  ?where=1=1&geometry={lonmin},{latmin},{lonmax},{latmax}
  &geometryType=esriGeometryEnvelope&inSR=4326&outSR=4326
  &spatialRel=esriSpatialRelIntersects&outFields=*&f=geojson
  &maxAllowableOffset=0.0005&geometryPrecision=5
```

**GLiM (global lithology)**
- The open PANGAEA version is a 0.5 degree grid, CC BY 3.0 — [PANGAEA 788537, metadata tested](https://doi.pangaea.de/10.1594/PANGAEA.788537)
- One 0.5 degree cell is about 55 km, so a 20 km box sees one or two values. The detailed polygons are linked from [CSDMS](https://csdms.colorado.edu/wiki/Alldata:GLiM) (Dropbox); I did not test that file.

**GSI / NGDIR 1:250k and 1:100k sheets**
- `gsi.ir`, `ngdir.ir`, `data.gov.ir` and `cadastre.mimt.gov.ir` did not accept a connection from this PC on 2026-12-22 or 2026-12-24. `gsi.ir` and `data.gov.ir` also timed out through a separate web-fetch tool on 2026-12-22 (I do not know whether that tool uses a different network) — tested against [gsi.ir](https://gsi.ir/) and [data.gov.ir](https://data.gov.ir/)
- Other Iranian sites did answer from this PC on 2026-12-22, for example [imidro.gov.ir](https://imidro.gov.ir/) and [sid.ir](https://www.sid.ir/).
- The national open-data portal has records for single 1:100,000 sheets, for example [Pariz, sheet 7149](https://data.gov.ir/dataset/c63e880430b1cf825d3374fd277a8e253a4461c4). I know this only from search-engine extracts, which show PDFs and do not show shapefiles.
- A map dealer lists GSI 1:100,000 products including geological maps (623 sheets) and geochemical vector data (462 sheets) — [Geospatial.com Iran profile](https://geospatial.com/country_profiles/iran/?pdf=true) (search extract; the listing is a commercial one)
- A sheet index (703 footprints with sheet numbers, no geology) can be queried by box: [Iran_100k_geology](https://services1.arcgis.com/AhXvNWFdL7hH4TjJ/arcgis/rest/services/Iran_100k_geology/FeatureServer/0). Tested: Muteh is sheet 6157, Zarshuran is sheet 5463. Useful for telling the user which paper sheet to obtain.

### Inferences
- Use Macrostrat for both countries, because one parser then covers Iran and the US test areas. Use SGMC as well where the app is validated, because its lithology fields are cleaner.
- A line drawn 0.5-1 mm wide on a 1:1M map is 0.5-1 km on the ground. Treat Iranian contacts and faults as accurate to about 1 km at best.
- The model trained in the US would see far more detailed geology (143 fault segments) than it gets in Iran (2-5). Features such as "distance to fault" will not transfer unless the US input is first simplified to a similar scale.
- For a free, non-commercial app the GSI terms look compatible with use plus citation. This is my reading, not legal advice.
- The Iranian portals may be refusing foreign or VPN addresses rather than being shut down.

### Gaps
- Whether GSI/NGDIR currently offers free vector downloads could not be checked. Someone should open those four sites from a normal connection inside Iran with no VPN.
- I did not find legend text for the `GLG` codes; the ScienceBase item includes a metadata XML that may hold it.

---

## 2. Faults

### Takeaway
For structure in Iran, the "major/minor" faults in the GSI 1:1M map (via Macrostrat) are the most detailed open layer I could test. Active-fault databases are easy to read but contain about one fault per 20 km box, and they record earthquake activity, not mineralising structures.

### Cited Findings
- **Macrostrat `lines`:** 5 segments in the Muteh box and 2 in the Takab box, tagged major or minor — [tested tile](https://tiles.macrostrat.org/carto/10/656/410.mvt)
- **AFEAD (Active Faults of Eurasia), by bounding box:** `AGOL/AFEAD_Faults/FeatureServer/19/query` (layer id is 19, not 0). Tested: 1 fault at Muteh, and 1 at Takab named "Takht-E Solaiman", 80 km long — [service](https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/AFEAD_Faults/FeatureServer/19)
- AFEAD holds 48,205 objects with detail equal to a 1:1,000,000 map. `CONF` runs from A (proven active) to D (evidence insufficient), and `RATE` 3 is the slowest class — [Zelenin et al. 2022, ESSD](https://essd.copernicus.org/articles/14/4489/2022/)
- The article is CC BY 4.0; it does not state a separate licence for the data — [same article](https://essd.copernicus.org/articles/14/4489/2022/)
- **GEM Global Active Faults:** one GeoJSON, 10.6 MB, CC BY-SA 4.0. The Middle East part comes from the EMME project — HEAD only: [file](https://raw.githubusercontent.com/GEMScienceTools/gem-global-active-faults/master/geojson/gem_active_faults_harmonized.geojson), [README](https://raw.githubusercontent.com/GEMScienceTools/gem-global-active-faults/master/README.md). Last repository update was June 2021 — [GitHub API](https://api.github.com/repos/GEMScienceTools/gem-global-active-faults)
- **USGS flt2cg, "Major faults in Iran":** 0.44 MB shapefile, made for oil and gas assessment — [ScienceBase, listing tested](https://www.sciencebase.gov/catalog/item/60a82961d34ea221ce4e607a)
- **SGMC structures (US):** 161 lines in the 21 x 22 km Carlin box — [service, layer 1](https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/SB_5888bf4fe4b05ccb964bab9d_USGS_SGMC_feature/FeatureServer/1)

### Inferences
- Ship flt2cg or GEM as a bundled file if offline use matters; both are small enough.
- The app's radar lineaments are denser than any open fault map of Iran. The open maps are better used to check lineaments (does a lineament follow a mapped fault?) than to replace them.
- GEM's share-alike licence applies if a modified copy is redistributed.

### Gaps
- I did not count GEM faults inside Iran, because the file is above the 2 MB test limit.
- I found no separate downloadable Iranian national fault database. AFEAD cites the 2003 active-fault map of Iran as a source.

---

## 3. Gravity and magnetics: real usable resolution for a 20-50 km box

### Takeaway
EMAG2v3 is the only potential-field layer I could read by bounding box for Iran. It gives about 30 cells in a 20 km box, enough for a regional trend and not for locating a target. No tested gravity route exists for Iran beyond a 0.2 degree model.

### Cited Findings

**EMAG2v3 magnetic anomaly (NOAA, 2 arc-minutes)**
- Tested bounding-box export, float32 GeoTIFF in nT: `https://gis.ngdc.noaa.gov/arcgis/rest/services/EMAG2v3/ImageServer/exportImage?bbox=49.7,32.65,51.7,34.65&bboxSR=4326&imageSR=4326&size=60,60&format=tiff&pixelType=F32&interpolation=RSP_NearestNeighbor&f=image` (66 KB, 2 s) — [run it](https://gis.ngdc.noaa.gov/arcgis/rest/services/EMAG2v3/ImageServer/exportImage?bbox=49.7,32.65,51.7,34.65&bboxSR=4326&imageSR=4326&size=60,60&format=tiff&pixelType=F32&interpolation=RSP_NearestNeighbor&f=image). Set `size` to 30 pixels per degree to get native cells.
- Single point: `.../EMAG2v3/ImageServer/identify?geometry={lon},{lat}&geometryType=esriGeometryPoint&returnGeometry=false&f=json`. Tested: 20.2 nT at Muteh, 69.4 nT at Takab — [service](https://gis.ngdc.noaa.gov/arcgis/rest/services/EMAG2v3/ImageServer)
- The Muteh 20 km box holds 5 x 6 cells ranging from 13 to 50 nT — my count from the export above.
- The image service holds the upward-continued version, reported at 4 km altitude, which smooths local anomalies — [NOAA product page](https://www.ncei.noaa.gov/products/earth-magnetic-model-anomaly-grid-2), [format file](https://www.ngdc.noaa.gov/geomag/data/EMAG2/EMAG2_readme.txt)
- Data source per cell: `EMAG2v3_Code` image service. In a box around Iran (44-63.5 E, 25-40 N, neighbours included), 66% of cells are code 1, "West Asia", and 13% are 999, "No data" — [code service](https://gis.ngdc.noaa.gov/arcgis/rest/services/EMAG2v3_Code/ImageServer), [code table](https://www.ngdc.noaa.gov/geomag/data/EMAG2/EMAG2_readme.txt). Muteh, Takab and Sar Cheshmeh are all code 1.
- Mask values of 99999, which mean no data — [format file](https://www.ngdc.noaa.gov/geomag/data/EMAG2/EMAG2_readme.txt)
- Full grids: sea level 89 MB and upward continued 240 MB — HEAD only: [sea level](https://www.ngdc.noaa.gov/geomag/data/EMAG2/EMAG2_V3_SeaLevel_DataTiff.tif), [upward continued](https://www.ngdc.noaa.gov/geomag/data/EMAG2/EMAG2_V3_UpCont_DataTiff.tif)

**Iranian airborne data**
- The national survey of 1974-1977 was flown at 7.5 km line spacing with 40 km tie lines — [Kheyrollahi et al. 2018, copy on Scribd](https://www.scribd.com/document/522370901/Kheyrollahi-2018) (search extract)
- Later GSI blocks used 1-2 km spacing (1976-1978) and 250 m (Basiran area, 2005) — [Qualitative interpretation of aeromagnetic data of Basiran area](https://jesphys.ut.ac.ir/article_89291_en.html) and related papers (search extract)
- I found no free download of any of these grids, and no Iranian radiometric (K, Th, U) grid.

**Gravity**
- **WGM2012** (Bouguer, isostatic, free-air; 2 arc-minutes) is built from EGM2008 and DTU10 with 1 arc-minute terrain corrections — [BGI catalogue](https://bgi.obs-mip.fr/catalogue/?uuid=df2dab2d-a826-4776-b49f-61e8b284c409). Download is through an interactive [extraction page](https://bgi.obs-mip.fr/data-products/outils/wgm2012-visualizationextraction/); I found no direct file link or scriptable address.
- **XGM2019e and similar models** are computed on request by the [ICGEM grid calculator](https://icgem.gfz.de/calcgrid). It is a browser form that takes a bounding box; the only login link on it is labelled "Admin-Login". The page issues itself a session key, so I did not automate it or run a calculation, and I did not confirm that XGM2019e is in its model list. Use it by hand once per region.
- **Iran lithosphere model** (CC BY 4.0, 13.8 MB NetCDF): gravity field (mGal), magnetic field (nT), Moho depth, Curie depth and basement depth on a 0.2 degree grid covering 44-63.4 E, 25-40 N — [Zenodo 8096623, readme tested](https://zenodo.org/records/8096623). A 0.2 degree cell is about 18 x 22 km, so a 20 km box holds about one value.
- **US and Canada:** gravity and derivative GeoTIFFs, 17 MB for the main grid — [ScienceBase, listing tested](https://www.sciencebase.gov/catalog/item/619a9f02d34eb622f692f96c)
- **Northwestern Nevada and California:** GeoDAWN airborne magnetic and radiometric survey, hundreds of MB per block — [ScienceBase, listing tested](https://www.sciencebase.gov/catalog/item/657e1d85d34e23d3533209f7)

**Not usable from this PC**
- `topex.ucsd.edu` (gravity by box), the four GMT data servers I tried, and `igppweb.ucsd.edu` (CRUST1.0) did not accept connections on 2026-12-22 and/or 2026-12-24. They may work from another network.
- WDMAM: the [website](https://wdmam.org/download) answers, but its page code only enables downloads for signed-in users, so expect a login wall.

### Inferences
- With flight lines 7.5 km apart, features narrower than roughly 10-15 km between lines cannot be recovered, whatever the grid spacing. EMAG2 over Iran should be treated as 10+ km information if it rests on that survey; the "West Asia" source is not described in the files I read.
- In a 20 km box, magnetics can answer "is this near a large buried magnetic body?" and nothing finer. Show it as context, computed over a 100 km window, and do not add it to a per-pixel score.
- Gravity can wait. For Iran it would add one or two numbers per box.

### Gaps
- Licence wording for WGM2012 was not found; the catalogue only marks it as free to access.
- Survey spacing behind EMAG2's "West Asia" block is unknown.

---

## 4. Mineral occurrences: how many gold records in Iran, and how accurate?

### Takeaway
MRDS alone has only 18 gold records in Iran, some about 30 km off. Combining it with four other open sources gives at most about 100 separate places (85 without MRDS-only points), which makes a first Iranian test possible. Most are copper-gold porphyry prospects, so gold-only sites remain few.

### Cited Findings

| Source | Iran records | Mentioning gold | Route | Licence | Account |
|---|---|---|---|---|---|
| USGS MRDS | 407 | 18 | AGOL mirror (below) | USGS product; no licence text read | No |
| USGS SW Asia GIS: deposits | 532 | 57 | feature service, layer 11 | CC0 | No |
| USGS SW Asia GIS: exploration sites | 28 | 18 (10 with rounded coordinates) | layer 12 | CC0 | No |
| USGS SW Asia GIS: facilities | 295 | 8 | layer 13 | CC0 | No |
| USGS SIR 2010-5090-V, Appendix C | 181 porphyry prospects | 59 | 0.5 MB xlsx | USGS product; no licence text read | No |
| Wikidata mines | 418 (416 with coordinates) | 12 (11 with coordinates) | SPARQL | CC0 | No |
| OpenStreetMap | not counted | 9 | Overpass | ODbL | No |
| Mindat | not counted | not counted | API | CC BY-NC-SA 4.0 | **Yes** |

- **MRDS mirror, tested 2026-12-24:** `AGOL/Mineral_Resources_Data_System_MRDS_Compact_Version/FeatureServer/0/query` with `where=CODE_LIST LIKE '%AU%'`. All 407 Iranian ids from the original server are present, with the same 18 gold records. The Carlin 20 km box returns 52 gold records — [service](https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/Mineral_Resources_Data_System_MRDS_Compact_Version/FeatureServer/0)
- Mirror fields are `DEP_ID, SITE_NAME, DEV_STAT, URL, CODE_LIST, Grade`. There is no country field, so filter by box or polygon. Split `CODE_LIST` on spaces and test for `AU` exactly — same service.
- **MRDS has no gold record in the Muteh box**, although Muteh is a known gold district — tested on the [mirror](https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/Mineral_Resources_Data_System_MRDS_Compact_Version/FeatureServer/0)
- **USGS SW Asia GIS (2022):** covers Iran and nine other countries, with deposits, exploration sites and facilities — [ScienceBase original, 12.9 MB geodatabase](https://www.sciencebase.gov/catalog/item/63891269d34ed907bf78e9cc). CC0 licence per its [data.gov record](https://catalog.data.gov/dataset/compilation-of-geospatial-data-gis-for-the-mineral-industries-and-related-infrastructure-o) (search extract).
- A third party hosts the same geodatabase as a queryable service. Tested: `https://services.arcgis.com/70woC3KVTUhRhc5l/arcgis/rest/services/SWAsia_GIS_gdb_(1)/FeatureServer/{11|12|13}/query?where=Country='Iran'&outFields=*&f=geojson` — [service](https://services.arcgis.com/70woC3KVTUhRhc5l/arcgis/rest/services/SWAsia_GIS_gdb_(1)/FeatureServer). It is not a USGS account, so keep a local copy.
- **SIR 2010-5090-V Appendix C:** name, latitude, longitude, age, comment and reference for each porphyry prospect — [xlsx, tested](https://pubs.usgs.gov/sir/2010/5090/v/sir20105090v_appendixes_a_c.xlsx), [report](https://pubs.usgs.gov/publication/sir20105090V)
- **Other USGS lists on mrdata** (read on 2026-12-22, host timed out on 2026-12-24) — [WFS index](https://mrdata.usgs.gov/wfs.html). URL pattern: `https://mrdata.usgs.gov/services/wfs/{name}?service=WFS&version=1.0.0&request=GetFeature&typeName={name}&bbox=44,25,63.5,40`
  - `ofr20051294` (major deposits of the world): 18 in Iran, 3 with gold (Zarshuran, Agh Darreh, Sar Cheshmeh)
  - `porcu` (porphyry copper): 9 in Iran
  - `sedau` (sediment-hosted gold): 1 in Iran (Zarshuran)
  - `minfac` (mineral facilities): 228 in Iran, 3 gold, one of them Muteh at the wrong position
- **Found but not tested:** the Geological Survey of Canada's World Lode Gold Deposit Database (Open File 7930), global and gold-specific — [doi:10.4095/297322](https://doi.org/10.4095/297322); and a CSV of the USGS major deposits — [Zenodo 3747876](https://zenodo.org/records/3747876). Iranian content of both is unknown.
- **Wikidata:** query `?i wdt:P31/wdt:P279* wd:Q820477; wdt:P17 wd:Q794` at [query.wikidata.org/sparql](https://query.wikidata.org/sparql), tested. It includes six separate Muteh workings, for example [Chah Bagh](https://www.wikidata.org/wiki/Q26897788), stored to 1 arc-second. The 12 gold mines were picked where the label or product contains "gold" or "طلا", so some may be missed. Many labels are Persian only.
- **OpenStreetMap:** nine features, including the Muteh complex and pits, Zarshuran, Hired and Taftan — [Overpass API](https://overpass-api.de/api/interpreter), tested 2026-12-24. The server was overloaded on several attempts on 2026-12-22, so retry with pauses. Query used:

```
[out:json][timeout:90];area["ISO3166-1"="IR"][admin_level=2]->.a;
(nwr(area.a)["resource"~"gold",i];nwr(area.a)["mineral"~"gold",i];nwr(area.a)["name"~"معدن طلا"];);
out center tags;
```

- **Mindat:** without a token the API answers "Authentication credentials were not provided" — [tested](https://api.mindat.org/v1/localities/?country=Iran&elements_inc=Au&page_size=1). Its schema lists `country` and `elements_inc` filters and no bounding box — [schema](https://api.mindat.org/v1/schema/?format=json). Data is CC BY-NC-SA 4.0, for "private, non-commercial use only" during the beta — [OpenMindat](https://github.com/ChuBL/OpenMindat)
- **Iranian mine cadastre:** [cadastre.mimt.gov.ir](https://cadastre.mimt.gov.ir/) did not answer. A legal-services site says maps can be viewed online and that dedicated services need registration — [heyvalaw.com](https://www.heyvalaw.com/web/articles/view/7159/سامانه-کاداستر-معدن.html) (search extract)

**Coordinate accuracy, checked by comparing sources**

| Site | MRDS offset | Compared with |
|---|---|---|
| Sungun | sources disagree | MRDS and SW Asia deposits agree within 2 km; the USGS porphyry list puts it 31-33 km away from both |
| Meydouk (Meiduk) | 30 km | USGS porphyry list |
| Zarshuran | 29 km | Wikidata, which agrees with OSM and the SW Asia facilities layer within about 1.5 km |
| Agh Darreh | 4 km | Wikidata |
| Sar Cheshmeh | 4 km | USGS porphyry list |

  Computed from the [MRDS](https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/Mineral_Resources_Data_System_MRDS_Compact_Version/FeatureServer/0), [porphyry](https://mrdata.usgs.gov/wfs.html) and [Wikidata](https://query.wikidata.org/sparql) coordinates.
- USGS facility lists place the Muteh mine at 32.66 N, 51.67 E, about 145 km from the pits — [SW Asia layer 13](https://services.arcgis.com/70woC3KVTUhRhc5l/arcgis/rest/services/SWAsia_GIS_gdb_(1)/FeatureServer/13)
- The exploration layer reuses placeholder points: six gold entries sit at exactly 33 N, 54 E. Others are misplaced: "Delijan" and "Saveh" share one point beside the Sari Gunay mine, and Nabijan is about 1,200 km from its position in layer 11. Do not use this layer for validation — [layer 12](https://services.arcgis.com/70woC3KVTUhRhc5l/arcgis/rest/services/SWAsia_GIS_gdb_(1)/FeatureServer/12)

### Inferences
- Merging the gold records of all sources within 3 km gives **100 places; 85 remain if MRDS-only points are removed**. This is my own count and an upper limit: it includes copper-gold prospects and unchecked positions. The SW Asia exploration layer is left out because its positions are unreliable.
- The sources are not independent. The SW Asia deposits layer largely repeats the porphyry appendix, so two matching entries do not confirm a location.
- For validation, use sites whose position is confirmed by OSM or Wikidata, or visible as a mine on imagery. Drop MRDS-only points in Iran.
- Report gold-only and copper-gold sites separately. They form in different settings, and porphyry sites would dominate a pooled score.

### Gaps
- The Mindat gold count for Iran needs an account, so it was not obtained.
- GSI deposit lists and cadastre contents could not be reached.
- I did not check the 100 places against imagery.

---

## 5. Geochemistry

### Takeaway
I found no open stream-sediment geochemistry for Iran. GSI made such data, but I saw it only as PDF reports and a commercial listing. In the western US, NURE samples with gold are readable by bounding box, so the method can be tested there.

### Cited Findings
- **NURE reanalysed samples (western US), by bounding box:** `AGOL/NURE_Reanalyzed/FeatureServer/0/query`. Tested on a 21 x 22 km Carlin box: 18 samples in 22 KB. All 18 have a gold value, from below detection (stored as a negative number) to 0.031 ppm, and arsenic of 9-45 ppm. Fields include `Au_sq_ppm`, `As_ppm`, `Sb_ppm`, `Tl_ppm`, `Te_ppm`, `Bi_ppm`, `W_ppm`, `Ag_ppm`, `Cu_ppm` — [service](https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/NURE_Reanalyzed/FeatureServer/0)
- Original release: 25 MB CSV for Arizona, California, Idaho, Montana, Nevada, New Mexico and others — [ScienceBase, listing tested](https://www.sciencebase.gov/catalog/item/5a0b3136e4b09af898cb6f56)
- **Iran, GSI 1:100,000 programme:** search extracts show PDF reports on the open-data portal, for example [Garmab](https://data.gov.ir/dataset/6b6aac00-d06b-4663-8ebe-aef618dbd7d3/resource/791386a5-ff72-416f-bd13-00efb10c17b5/download/report_garmab.pdf) and [Marzban](https://data.gov.ir/dataset/93245146-c282-4e99-a121-44632c3adb34/resource/176d6d70-709a-42d0-ba75-23e875fe76e0/download/marzban-_report.pdf), the second covering geochemical and heavy-mineral exploration. The portal did not answer from this PC.
- **Iran and SE Anatolia igneous rocks:** published major, trace and isotope analyses, CC BY 4.0 — [GFZ, DIGIS.E.2024.004, landing page tested](https://doi.org/10.5880/DIGIS.E.2024.004). These describe magma type; they are not exploration samples.
- **GEOROC:** its [convergent margins compilation](https://doi.org/10.25625/PVFZCE) is global. The host was in maintenance (HTTP 503) on both days.
- **EarthChem:** the old REST search address now returns 404 — [tested](https://portal.earthchem.org/restsearchservice). The portal offers a bounding-box search in the browser — [EarthChem support](https://earthchem.org/resources/support) (search extract).
- **One Iranian study with stream-sediment analyses** (Sar-e-Chah-e Shur): a single 1.74 GB archive, too large for this app — [Mendeley Data](https://data.mendeley.com/datasets/bwcf2hnn8m/1)
- A Zenodo search for Iranian stream-sediment or gold geochemistry gave no usable dataset — [Zenodo API](https://zenodo.org/api/records)

### Inferences
- Geochemistry is the largest hole in the Iranian data. The practical answer is an import button: let the user load a CSV of their own or purchased GSI samples (lat, lon, Au, As, Sb, Cu and so on).
- With 18 samples in about 460 km2, NURE gives roughly one sample per 25 km2. It can rank parts of a box, not pinpoint a target.

### Gaps
- Price, format and licence of GSI geochemical data are unknown.
- Table contents of the data.gov.ir PDFs were not checked; some may include coordinates and assays.

---

## 6. Other free layers

### Takeaway
Tectonic province and distance to province boundaries are cheap and useful for a whole-country view. Crust, heat flow and soil layers add almost nothing inside a 20 km box.

### Cited Findings
- **Geologic provinces and plates (Hasterok et al. 2022):** shapefiles of plates, boundaries and geologic provinces; province file 2.1 MB .shp plus 0.8 MB .dbf — HEAD only: [global_gprv.shp](https://raw.githubusercontent.com/dhasterok/global_tectonics/main/plates%26provinces/shp/global_gprv.shp), [README](https://raw.githubusercontent.com/dhasterok/global_tectonics/main/README.md)
- **Plate boundaries PB2002:** 226 KB GeoJSON — HEAD only: [file](https://raw.githubusercontent.com/fraxen/tectonicplates/master/GeoJSON/PB2002_boundaries.json)
- **Moho and Curie depth for Iran:** in the 0.2 degree model of section 3 — [Zenodo 8096623](https://zenodo.org/records/8096623)
- **Lithosphere-asthenosphere boundary:** 85% of sediment-hosted base metals lie within 200 km of a step in lithosphere thickness — [Hoggard et al. 2020](https://spiral.imperial.ac.uk/handle/10044/1/80518) (search extract). That result is for base metals, not gold. The USGS grids I found cover only the US, Canada and Australia — [ScienceBase, listing tested](https://www.sciencebase.gov/catalog/item/61da068cd34ed7929400b5a2)
- **Heat flow:** the 2024 global release has 91,182 observations — [ESSD paper](https://essd.copernicus.org/articles/18/4639/2026/) (search extract); data DOI [10.5880/fidgeo.2024.014](https://doi.org/10.5880/fidgeo.2024.014). Coverage in Iran not checked.
- **SoilGrids (250 m), by bounding box:** a clay request for the Muteh box returned an 8 KB GeoTIFF in 2 s — [tested WCS request](https://maps.isric.org/mapserv?map=/map/clay.map&SERVICE=WCS&VERSION=2.0.1&REQUEST=GetCoverage&COVERAGEID=clay_0-5cm_mean&FORMAT=image/tiff&SUBSET=long(50.6,50.83)&SUBSET=lat(33.6,33.78)&SUBSETTINGCRS=http://www.opengis.net/def/crs/EPSG/0/4326&OUTPUTCRS=http://www.opengis.net/def/crs/EPSG/0/4326)

### Inferences
- SoilGrids is a modelled product, so using it beside satellite and terrain inputs risks counting the same information twice. Low priority.
- None of the layers in this section has been shown here to predict gold. "Proven" would need the app's own blind test.

### Gaps
- CRUST1.0 could not be reached, so it is untested.
- Licence of the Hasterok files is not stated in the README I read.

---

## 7. Suggested build order

### Takeaway
Replace the MRDS address first, then add geology, then the merged Iranian gold list, and re-run the blind test after each step.

### Inferences
1. **MRDS mirror** as the fallback, or the main source. Small change; the app's gold points currently depend on a host that is not answering.
2. **Macrostrat units and faults** per box. Derive: rock group at each pixel, distance to intrusive contact, distance to mapped fault, age. Cache tiles on disk.
3. **Merged Iranian gold list** as a bundled file, with a position-quality flag per point, for validation and display.
4. **SGMC and NURE** for the US test areas, to learn whether geology or geochemistry beats the current "terrain only" result.
5. **EMAG2** as a context panel, not as part of the score.
6. **CSV import** for the user's own geochemistry.

### Gaps
- No layer listed here has been scored against known gold sites yet. Whether they beat the terrain-only baseline is unknown until the test is run.
