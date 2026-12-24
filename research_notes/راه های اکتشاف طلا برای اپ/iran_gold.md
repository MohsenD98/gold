# Gold in Iran: deposits, law, field-checked case studies, data and surface signs

## What gold deposits and prospects are known in Iran, and where exactly are they?

Machine-readable copy: `iran_gold_deposits.csv` in this folder (47 rows: 37 with their own source, 10 from USGS MRDS only).

### Takeaway
10 points are good to about 1 km and 12 more to about 2 km. That is 15 separate gold sites (five of the points are pits in the Muteh district) plus 3 copper mines with by-product gold. Only 4 of the 15 gold sites (Muteh, Zarshuran, Aghdarreh, Baghu) were confirmed by a second, independent source. For at least 20 more named deposits only a relative position was found, so this table is not complete.

### Cited Findings

**Rule for the app: use only CSV rows with `accuracy_m` of 2000 or less.** The CSV has no notes column, so the warnings exist only here. Some wider rows are weak: Glojeh is the village, not the orebody, and the file and UTM zone behind Latala are my best guess.

**How to read `accuracy_m`:** it is my own estimate, not a figure from the source. For a study box it is roughly half the box diagonal. "CROSS-CHECKED" means two independent sources agree. "Search extract" means the number was read in a search result because the page itself was blocked. Nothing here comes from memory.

| Deposit | Lat | Lon | Type | Belt | Error est. (m) | Coordinate text in source | Notes | Source |
|---|---|---|---|---|---|---|---|---|
| Muteh - Chah Khatun pit (موته - چاه خاتون) | 33.7014 | 50.7673 | orogenic / intrusion-related (disputed) | Sanandaj-Sirjan (central) | 300 | quarry 'Muthe Gold Quarry', centre 33.7013867, 50.7672721 | CROSS-CHECKED: Wikidata Q26897805 (چاه خاتون) 33.7017, 50.7667 is 60 m away. | [src](https://www.openstreetmap.org/way/458548358) |
| Kervian (کرویان) | 36.0769 | 46.0745 | orogenic (shear zone) | Sanandaj-Sirjan (NW, Saqqez) | 300 | Suggested boreholes: 596959/3992962, 596846/3993129, 596701/3992888, 596697/3992981, 596719/3993133 | Midpoint of the five boreholes. The UTM zone is NOT stated. Zone 38N assumed because it puts the point SW of Saqqez, as the paper says. | [src](https://jme.shahroodut.ac.ir/article_2052_be78331d92b1fc4065bafd268da6ad14.pdf) |
| Muteh - second pit (موته - کاواک دوم) | 33.6914 | 50.7259 | orogenic / intrusion-related (disputed) | Sanandaj-Sirjan (central) | 500 | quarry, centre 33.6913626, 50.7259446 | CROSS-CHECKED: Mindat 33 41 28 N, 50 43 31 E (search extract) is the same place. Which pit it is (perhaps Senjedeh) was not confirmed. | [src](https://www.openstreetmap.org/way/458548359) |
| Kabudan (کبودان) | 35.4271 | 57.9827 | sulphide Au veins | Khaf-Kashmar-Bardaskan | 500 | boreholes 589177/3920891, 589177/3920841, 589252/3920816 | Midpoint of three boreholes. The UTM zone is NOT stated. Zone 40N assumed because it lands about 15 km N of Bardaskan, as the paper says. | [src](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12972122/fullTextXML) |
| Meiduk (میدوک) | 30.4213 | 55.1683 | porphyry Cu(-Au) | Urumieh-Dokhtar (Kerman) | 500 | quarry 'معدن مس میدوک', centre 30.4213085, 55.1683255 | CROSS-CHECKED: USGS porphyry layer is 0.1 km away. MRDS is 29 km off. By-product gold only. | [src](https://www.openstreetmap.org/way/304158186) |
| Arabshah (عربشاه) | 36.3736 | 47.3078 | epithermal, Carlin-like | Takab (N Sanandaj-Sirjan) | 500 | UTM zone 38, 707029 E, 4027857 N | Converted here from UTM 38N assuming WGS84. Paper says 27 km SE of Takab. | [src](https://aag.scu.ac.ir/article_12709.html) |
| Hired (هیرد) | 31.9818 | 59.1973 | reduced intrusion-related | Lut block | 1000 | 'معدن طلا ی هیرد' 31.9818278, 59.1973461 | Consistent with, but not confirmed by, the paper: the point lies inside the study box 31 54'-31 59' N, 59 08'-59 15' E in https://aag.scu.ac.ir/article_11561.html | [src](https://www.openstreetmap.org/node/10799171171) |
| Taftan (Madofti) (تفتان (مادوفتی)) | 28.6725 | 60.9744 | unknown (volcanic arc) | Makran-Taftan arc | 1000 | 'معدن طلای تفتان (مادوفتی)' 28.6724647, 60.9743977 | OSM only, tagged resource=gold. | [src](https://www.openstreetmap.org/node/12186666574) |
| Sungun (سونگون) | 38.697 | 46.6998 | porphyry Cu-Mo(-Au) | Alborz-Azerbaijan (Arasbaran) | 1000 | quarry 'Sungun Copper Mine', centre 38.6970484, 46.6997897 | CROSS-CHECKED: Wikidata Q7640251 38.697, 46.7004; MRDS 2.3 km away. The USGS porphyry and major-deposits layers (38.81, 46.37) are 31 km WRONG. By-product gold only. | [src](https://www.openstreetmap.org/way/360616591) |
| Sarcheshmeh (سرچشمه) | 29.9517 | 55.8704 | porphyry Cu-Mo(-Au) | Urumieh-Dokhtar (Kerman) | 1000 | 'Sarcheshmeh Copper Mine', centre 29.9517296, 55.8704199 | CROSS-CHECKED: USGS porphyry layer is 1.1 km away. By-product gold only. | [src](https://www.openstreetmap.org/way/641561315) |
| Zarshuran (زرشوران) | 36.7109 | 47.1456 | Carlin-like sediment-hosted | Takab (N Sanandaj-Sirjan) | 1500 | quarry 'Zareh Shuran Mine', centre 36.7109227, 47.1455630 | CROSS-CHECKED: USGS sedau 36.7206, 47.1397 is 1.2 km away, Wikidata Q5699686 36.7161, 47.1339 is 1.2 km away. | [src](https://www.openstreetmap.org/way/1444461918) |
| Muteh - Ghorom Ghorom (موته - قوروم قوروم) | 33.6897 | 50.71 | orogenic / intrusion-related (disputed) | Sanandaj-Sirjan (central) | 1500 | 33.6897, 50.71 | Wikidata only. | [src](https://www.wikidata.org/wiki/Q26916339) |
| Muteh - Cheshmeh Dastar (موته - چشمه دستار) | 33.6911 | 50.7039 | orogenic / intrusion-related (disputed) | Sanandaj-Sirjan (central) | 1500 | 33.6911, 50.7039 | Wikidata only. | [src](https://www.wikidata.org/wiki/Q26896724) |
| Kuh-e Zar / Baghu (Damghan) (کوه زر باغو (دامغان)) | 35.4717 | 54.6439 | intrusion-related | Torud-Chah Shirin | 1500 | 54.643888888, 35.471666666 | CROSS-CHECKED: OSM quarry 'شرکت طلای ایران' 35.4627, 54.6536 is 1.3 km away. Not the Kuh-e Zar of Torbat-e Heydarieh. | [src](https://www.wikidata.org/wiki/Q26939854) |
| South Qabaqloujeh (قبغلوجه جنوبی) | 36.1333 | 46.1 | orogenic (shear zone) | Sanandaj-Sirjan (NW, Saqqez) | 1500 | 46 06' طول شرقی، 36 08' عرض شمالی | Rounded to 1 arc-minute. 28 km SW of Saqqez. | [src](https://aag.scu.ac.ir/article_15848.html) |
| Aghdarreh (آق‌دره) | 36.6622 | 47.0314 | Carlin-like sediment-hosted | Takab (N Sanandaj-Sirjan) | 2000 | 47.031388888, 36.662222222 | CROSS-CHECKED: USGS major-deposits 36.65, 47.0333 is 1.4 km away. Mindat (36 40 N, 47 01 E) is about 2 km away. | [src](https://www.wikidata.org/wiki/Q26981488) |
| Muteh - Chah Bagh (موته - چاه باغ) | 33.6558 | 50.6067 | orogenic / intrusion-related (disputed) | Sanandaj-Sirjan (central) | 2000 | 33.6558, 50.6067 | Wikidata only. | [src](https://www.wikidata.org/wiki/Q26897788) |
| Sormeh (سورمه) | 32.7114 | 51.2408 | unknown | Isfahan area | 2000 | 32.7114, 51.2408 | Wikidata only. No paper on this mine was found, so type is unknown. | [src](https://www.wikidata.org/wiki/Q26902912) |
| Kharapeh (خراپه) | 36.7064 | 45.2642 | orogenic | Sanandaj-Sirjan (NW, Piranshahr) | 2000 | 36 42 23 N, 45 15 51 E | Read from a search extract of Mindat. The page itself is blocked, and this URL is the likely page, not a confirmed one. | [src](https://www.mindat.org/feature-3365.html) |
| Barika (باریکا) | 36.1917 | 45.6497 | Au-rich VMS (sheared) | Sanandaj-Sirjan (NW, Sardasht) | 2000 | 36 11 30 N, 45 38 59 E | Read from a search extract of Mindat, page blocked. Fits '18 km E of Sardasht' in the paper https://econg.um.ac.ir/article_31717.html | [src](https://www.mindat.org/locentry-857265.html) |
| Masjed Daghi (مسجد داغی) | 38.8778 | 45.9403 | porphyry Cu-Au with epithermal Au veins | Alborz-Azerbaijan (Arasbaran) | 2000 | 38 52'40''N and 45 56'25''E | Paper calls these 'general coordinates', and the deposit area is about 8 km2. | [src](https://content.scirp.org/pdf/ojg_2017081414570687.pdf) |
| Taknar I (تکنار) | 35.3639 | 57.7597 | VMS | Khaf-Kashmar-Bardaskan | 2000 | 35.363889, 57.759722 | USGS VMS layer. Taknar II is 1.8 km away. | [src](https://mrdata.usgs.gov/vms/show-vms.php?rec_id=1011) |
| Mivehrud (میوه‌رود) | 38.5658 | 46.2243 | skarn / polymetallic with Au anomaly | Alborz-Azerbaijan (Arasbaran) | 2500 | 46 12'20'' تا 46 14'35''، 38 33'02'' تا 38 34'52'' | Centre of the study box. | [src](https://doi.org/10.22071/gsj.2010.56986) |
| Zavarian (زواریان) | 34.45 | 50.3833 | epithermal | Urumieh-Dokhtar (Qom, Salafchegan) | 3000 | 50 23 E, 34 27 N | RECONSTRUCTED: digits scrambled in the source, read from search extracts in two searches. | [src](https://conf.ui.ac.ir/cnf_papers/segi/articleFiles2/HN-02670251_FT_180711144422.doc) |
| Gandy (گندی) | 35.3333 | 54.6333 | epithermal | Torud-Chah Shirin | 4000 | 35 20'N, 54 38'E, shared by Gandy and Abolhassani | Read from a search extract. The two prospects are about 3 km apart and share this one point. | [src](https://mysite.science.uottawa.ca/khattori/Shamanian-econ-geol.pdf) |
| Zaglic (Zailik) (زگلیک / زایلیک) | 38.4389 | 47.3497 | epithermal veins | Alborz-Azerbaijan (Arasbaran) | 4000 | printed as 20'26 38'N and 59'20 47'E | RECONSTRUCTED: digits are scrambled by right-to-left text and were reordered here. The result fits 'SE of Ahar, 25 km'. | [src](https://doi.org/10.22067/econg.2025.1138) |
| Sari Gunay (Dashkasan) (ساری‌گونای (داشکسن)) | 35.2 | 48.0833 | epithermal | Sanandaj-Sirjan margin (Qorveh) | 5000 | 48 05 E, 35 12 N | RECONSTRUCTED: digits scrambled, seen in one search extract. The distance to Zavarian (226 km) fits a published '~230 km'. Mindat's 35 N, 46 E has a stated error of 136 km and was rejected. | [src](https://conf.ui.ac.ir/cnf_papers/segi/articleFiles2/HN-02670251_FT_180711144422.doc) |
| Zefreh (زفره) | 32.9083 | 52.15 | unknown (Au in mineralised samples) | Urumieh-Dokhtar (NE Isfahan) | 5000 | box 52 07'-52 11' E, 32 53'-32 56' N | Centre of the study box, read from one search extract. | [src](https://conf.ui.ac.ir/cnf_papers/segi/articleFiles2/HN-00390019_FT_180609141300.doc) |
| Latala (لاطلا) | 30.4423 | 55.1848 | polymetallic vein | Urumieh-Dokhtar (Kerman) | 5000 | 324600 to 326800 E, 3367800 to 3370600 N | LOW CONFIDENCE: search extract only, zone 40N assumed, and the URL is the likely file, not a confirmed one. Falls 3 km from Meiduk. | [src](https://data.gov.ir/dataset/b920be3c-7c77-41ec-a174-2d7f5f5aec81/resource/dffa4fd3-e3e5-458c-a8ed-a9af0c96b0ce/download/1.doc) |
| Kuh-e Zar (Torbat-e Heydarieh) (کوه زر تربت حیدریه) | 35.3444 | 58.9036 | IOCG (specularite-Au) | Khaf-Kashmar-Bardaskan | 5000 | 35 20 40 N, 58 54 13 E | Read from a search extract of Mindat. A second Mindat entry gives 35 19 59 N, 58 57 0 E, 4.4 km away. | [src](https://www.mindat.org/feature-34014.html) |
| Hamech (همچ) | 32.4042 | 58.9417 | porphyry / epithermal prospect | Lut block | 6500 | 58 53' to 59 00', 32 22'30'' to 32 26'00'' | Centre of the study box. The abstract swaps the words latitude and longitude. | [src](https://doi.org/10.22067/econg.v10i1.62625) |
| Mazraeh (مزرعه) | 38.6333 | 47.0667 | skarn Cu-Fe-Au | Alborz-Azerbaijan (Arasbaran) | 7500 | 47 00' and 47 08', 38 40' and 38 36' | Centre of the study box, 20 km N of Ahar. Not the same as Mazraeh Shadi. | [src](https://doi.org/10.22067/econg.v12i1.73242) |
| Kale Kafi (کالکافی) | 33.5358 | 54.5444 | porphyry Cu-Mo-Au | Urumieh-Dokhtar (Anarak) | 8000 | 33.535833, 54.544444 | Two USGS layers disagree: major-deposits gives 33.4667, 54.55, 7.7 km away. No independent check. | [src](https://mrdata.usgs.gov/porcu/show-porcu.php?rec_id=309) |
| Maherabad (ماهرآباد) | 32.4829 | 58.8922 | porphyry Cu-Au | Lut block | 8000 | 32 31'45'' to 32 26'12'' N, 58 57'18'' to 58 49'46'' E | Centre of the study box. | [src](https://ijcm.du.ac.ir/article_940_76d9cab95c06238a604b6261d583a969.pdf) |
| Glojeh (گلوجه) | 37.0108 | 48.3072 | epithermal polymetallic | Tarom-Hashtjin | 10000 | 37 00 39 N, 48 18 26 E, the VILLAGE of Golojeh | Village, not the orebody. Papers place the deposit about 45 km N of Zanjan. | [src](https://en.wikipedia.org/wiki/Golojeh,_Zanjan) |
| Nabijan (نبیجان) | 38.7583 | 46.925 | unknown | Alborz-Azerbaijan (Arasbaran) | 11000 | box 46 48'-47 03' E, 38 45'-38 46' N | Centre of the study box, 20 km SW of Kaleibar. | [src](https://ijp.ui.ac.ir/article_21955_8b4f37db26c4834ec149b41825e2b953.pdf) |
| Hizejan-Sharafabad (هیزه‌جان - شرف‌آباد) | 38.631 | 46.4052 | epithermal veins | Alborz-Azerbaijan (Arasbaran) | 20000 | UTM 38: 610192 E, 4292744 N to 634422 E, 4260783 N | Centre of a large box. The box works out at about 774 km2 but the paper says about 350 km2. | [src](https://content.scirp.org/pdf/ojg_2016041915345719.pdf) |

**Points from USGS MRDS only.** Six Iranian MRDS records could be checked against confirmed positions. The errors were 2.3 km (Sungun), 3 km (Sarcheshmeh), 4 km (Aghdarreh), 28 km (Zarshuran), 29 km (Meiduk), and about 350 km for a duplicate "Sar Chesmeh Mine" record. A given MRDS point may therefore be good or badly wrong. All are entered at 30,000 m and should not be used as training points without checking on imagery. Their Persian names are my own transliterations of the English record, not names read in a Persian source.

| Occurrence | Lat | Lon | Belt | Metals | Source |
|---|---|---|---|---|---|
| Takab occurrence (تکاب) | 36.49863 | 47.05128 | Takab (N Sanandaj-Sirjan) | Au | [MRDS](https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id=10206920) |
| Zarkouh (زرکوه) | 35.66531 | 53.66782 | Central Iran / Semnan | Au | [MRDS](https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id=10303942) |
| Shiz (شیز) | 36.23195 | 46.26799 | Takab / Saqqez | Au | [MRDS](https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id=10304383) |
| Hosseinabad (حسین‌آباد) | 33.76546 | 49.1012 | Sanandaj-Sirjan (Arak) | Au,W | [MRDS](https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id=10231032) |
| Astaneh (آستانه) | 33.88205 | 49.43449 | Sanandaj-Sirjan (Arak) | Au | [MRDS](https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id=10182641) |
| Revesht (روشت) | 33.69876 | 49.25119 | Sanandaj-Sirjan (Arak) | Cu,Au,W | [MRDS](https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id=10134422) |
| Nukan (نوکان) | 36.54851 | 59.28429 | NE Iran | Au,Pb,Ag,Zn | [MRDS](https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id=10208322) |
| Dehmollah (ده‌ملا) | 36.28186 | 54.7678 | Alborz (Shahrud) | Cu,Au | [MRDS](https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id=10134238) |
| Dizejin (دیزجین) | 36.6319 | 49.21794 | Tarom-Hashtjin | Cu,Au | [MRDS](https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id=10279833) |
| Qaleh Zari (قلعه زری) | 31.8321 | 59.00095 | Lut block | Cu,Au,Ag | [MRDS](https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id=10231076) |

**Grade, size and discovery, where a source was found**

| Deposit | Size and grade | Discovery | Source |
|---|---|---|---|
| Zarshuran | about 110 t Au at 4.5 g/t; a 2020 company figure of 155 t at 2.63 g/t was seen in a search extract | not found | [SEG review](https://doi.org/10.5382/rev.20.09) |
| Aghdarreh | about 24.5 t Au at 3.7 g/t | not found | [SEG review](https://doi.org/10.5382/rev.20.09) |
| Muteh | Chah Khatun 1.79 Mt at 2.85 g/t; Senjedeh 1.76 Mt at 2.57 g/t | ancient (Sassanian/Islamic) diggings led to rediscovery; explored 1955-66 and 1980-85 | [Moritz et al. 2006](https://www.unige.ch/sciences/terre/research/Groups/mineral_resources/archive/pub_archive/moritz_muteh_seg_2006.pdf) |
| Masjed Daghi | 272 Mt at 0.31% Cu and 0.6 ppm Au | Geological Survey (GSI) exploration from 2000 | [Frontiers 2025](https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2025.1603296/full) |
| Shadan | 27 Mt at 0.55 g/t Au (from an unpublished report) | not found | [Minerals 2023](https://www.mdpi.com/2075-163X/13/4/471) |
| Chah Zard | about 2.5 Mt at 1.7 g/t Au and 12.7 g/t Ag | not found | [UTAS record](https://figshare.utas.edu.au/articles/journal_contribution/Geological_setting_and_timing_of_the_Chah_Zard_breccia-hosted_epithermal_gold-silver_deposit_in_the_Tethyan_belt_of_Iran/22887719) |
| Touzlar | 1.5 Mt at 2.2 g/t Au and 0.3% Cu | not found | [OGR 2014](https://doi.org/10.1016/j.oregeorev.2014.05.013) |
| Barika | 8.3 g/t Au and 420 g/t Ag in the stratiform ore | not found | [Econ. Geol. J.](https://econg.um.ac.ir/article_31717.html) |
| South Qabaqloujeh | not found | found in 2008 in a GSI regional campaign | [AAG](https://aag.scu.ac.ir/article_15848.html) |
| Arghash / Cheshmeh Zard | about 2 Mt at 1.9 g/t Au. A GSI feasibility figure for oxide ore only is 138,880 t at about 3.76 g/t (search extract; the decimal point is missing in the source) | not found; 13 trenches and 14 holes (1,350 m) by 1381 | [Econ. Geol. J. 2015](https://doi.org/10.22067/econg.v7i2.41616), [GSI report](https://data.gov.ir/dataset/4181eea1-aca0-4767-99a4-678f95c073c5/resource/3e5b57e7-04d6-42b4-b3ab-9393f4ac21ae/download/g-tarhe_talaee_arghash_sheshmeh_zard_1381.doc) |
| Sari Gunay (Dashkasan) | 14 Mt at 1.9 g/t Au, quoted from GSI | not found | [Moritz et al. 2006](https://www.unige.ch/sciences/terre/research/Groups/mineral_resources/archive/pub_archive/moritz_muteh_seg_2006.pdf) |
| Latala | 0.55 g/t Au, 0.63% Cu, about 1.5 t Au; 17 boreholes, 16 trenches, 477 samples (search extract) | not found | [data.gov.ir report](https://data.gov.ir/dataset/a999112c-b8e6-444b-8f76-79f09acbcc1d/resource/618ffb62-421a-4d6c-ab36-935485d0ce1b/download/fmatnlatala.doc) |
| Kuh-e Zar (Torbat) | more than 3 Mt at 3.02 ppm Au (cut-off 0.7 ppm) | not found | [Econ. Geol. J. 2010](https://doi.org/10.22067/econg.v1i1.3681) |
| Godar Sorkh | up to 9.9 ppm, mean 0.3 ppm Au | not found | [Econ. Geol. J.](https://econg.um.ac.ir/article_40607.html) |

**Named deposits with only a relative position (no coordinate found, not in the CSV)**

| Deposit | Type | Position given | Source |
|---|---|---|---|
| Khunik (خونیک) | epithermal breccia | 106 km S of Birjand | [Econ. Geol. J.](https://econg.um.ac.ir/article_33951.html?lang=en) |
| Chah Zard (چاه زرد) | epithermal breccia | about 100 km SW of Yazd | [UTAS record](https://figshare.utas.edu.au/articles/journal_contribution/Geological_setting_and_timing_of_the_Chah_Zard_breccia-hosted_epithermal_gold-silver_deposit_in_the_Tethyan_belt_of_Iran/22887719) |
| Zartorosht (زرترشت) | orogenic | SW of Sabzevaran (old name of Jiroft) | [SID paper](https://sid.ir/fileserver/jf/55413876811.pdf) |
| Chahnaly (چاه‌نعلی) | epithermal | NW of Bazman volcano | [USGS](https://pubs.usgs.gov/publication/70170212) |
| Arghash (ارغش) | epithermal veins | 41 to 45 km SW of Neyshabur | [IJCM](https://ijcm.du.ac.ir/article_896.html) |
| Shadan (شادان) | porphyry Au-Cu | Khusf County; 4.1 km from Khopik and 24.7 km from Maherabad (search extract of Mindat; likely page) | [Mindat](https://zh.mindat.org/locentry-1570972.html) |
| Sharafabad (شرف‌آباد) | epithermal | 30 km NW of Varzaqan (search extract) | [SID paper](https://sid.ir/fileserver/jf/55413887120.pdf) |
| Qolqoleh (قلقله), Hamzeh-Qarnein (حمزه‌قرنین) | orogenic | about 50 km and 40 km SW of Saqqez (search extract) | [UOK record](https://research.uok.ac.ir/_Pages/Research.aspx?Id=57250) |
| Godar Sorkh (گدار سرخ) | orogenic | 20 km SW of Muteh | [Econ. Geol. J.](https://econg.um.ac.ir/article_40607.html) |
| Tareek Darreh (تاریک دره) | intrusion-related | 40 km N of Torbat-e Jam | [Nezafati](https://revistas.unal.edu.co/index.php/geocol/article/download/21687/v35n1Nezafati) |
| Dalli (دالی) | porphyry Cu-Au | 40 km NW of Delijan | [Econ. Geol. J.](https://econg.um.ac.ir/article_30890.html) |
| Sari Noo / Kuh-e Nab (ساری نو) | porphyry Au-Cu | N of Marand | [IJCM](https://ijcm.du.ac.ir/article_1893_8cff45cb0dca1a08de577a8362a518b1.pdf) |
| Barout Aghaji (باروت آغاجی) | gold-quartz veins | NW of Zanjan | [JAES-X 2023](https://doi.org/10.1016/j.jaesx.2023.100139) |
| Lakhshak (لخشک) | orogenic Au-Sb | SE Iran | [preprint](https://www.researchsquare.com/article/rs-4138263/latest.pdf) |
| Se-Bandun (سه بندون), Bijvard (بیجورد) | epithermal | N of Bardaskan | [GSJ](https://doi.org/10.22071/gsj.2017.77437.1030) |
| Tikmehdash 2 (تیکمه‌داش ۲) | epithermal | SE of Bostanabad | [Econ. Geol. J.](https://doi.org/10.22067/econg.2025.1147) |

Some Persian names in this table (for example Chahnaly) are my own transliterations, so try spelling variants when searching.

**Leads seen on OpenStreetMap, not in the CSV**
- A quarry named only "طلا" (gold) is mapped at [33.7792, 50.2759](https://www.openstreetmap.org/?mlat=33.7792&mlon=50.2759#map=14/33.7792/50.2759), 46 km west of Muteh. It may be a company name. It could also be Akhtarchi, a gold mine near [Khomein](https://doi.org/10.5377/nexo.v33i02.10787), but nothing confirms that.
- The Vejnəli gold mine at [38.9239, 46.5296](https://www.openstreetmap.org/way/1133524750) lies in Azerbaijan, just across the Aras from the Arasbaran belt.

**Coordinates found and rejected**
- USGS porphyry and major-deposits layers for Sungun (38.81, 46.37) are 31 km from the mine shown by [OSM](https://www.openstreetmap.org/way/360616591) and [Wikidata](https://www.wikidata.org/wiki/Q7640251). The same USGS layer is right to about 1 km for Meiduk and Sarcheshmeh.
- USGS "Dallil" ([porphyry layer](https://mrdata.usgs.gov/porcu/), 34.55, 49.2667) conflicts with "40 km NW of Delijan" ([Econ. Geol. J.](https://econg.um.ac.ir/article_30890.html)).
- The Shahr-e Babak epithermal prospect is printed as 30°27'54.80"N, 54°31'47"E in the [EGU 2023 abstract](https://doi.org/10.5194/egusphere-egu23-3961). The same abstract says the site is NE of Shahr-e Babak, but that longitude falls well to its west, so it is probably a misprint. It was left out of the CSV.
- USGS mineral-facilities layer ("minfac", read through the [USGS map service](https://mrdata.usgs.gov/)), record 5377 "Moteh Mine" (32.66, 51.671), is 143 km from the pits mapped by [OSM](https://www.openstreetmap.org/way/458548358).

### Inferences
- For checking whether the app sees anything real, use the rows with accuracy of 2 km or better, and place the exact pit by eye on imagery first.
- Every confirmed point is a known mine or prospect. Large pits (Sungun, Sarcheshmeh, Zarshuran, Muteh) will look anomalous because of the digging itself, so a detection there does not show the app could have found the deposit before mining.
- Belts to rank first by number of deposits in this table: Takab, Saqqez-Sardasht-Piranshahr, Arasbaran, Muteh, Torud-Chah Shirin, Khaf-Kashmar-Bardaskan, the Lut block and Bazman-Taftan.
- The table is far too small and too imprecise to train a national model. It supports checking and ranking by analogy.

### Gaps
- No open national list of gold deposits with coordinates was reachable. The official sites ngdir.ir, gsi.ir, cadastre.mimt.gov.ir and data.gov.ir all timed out from this machine.
- Many more deposits have maps with grid labels inside paper figures. Reading them off one by one is the most direct way to extend the CSV.
- UTM zone is assumed, not stated, for Kervian, Kabudan and Latala.
- Host rock is not given per deposit in the table. Where it was read, it is in the signs section below. For the rest it was not collected.
- Two more coordinates were seen and rejected, but no page link was kept: a second Mindat "Mooteh" entry (33°34'40"N, 50°19'58"E, 38 km west of the pits) and the UTM profile points for Bazman 3, which fall at latitude 33.4 in every zone.
- Also named in what I read, with no usable link for a position: Mazraeh Shadi and Andaryan (Varzaqan area), Shavi (Baneh area), Churan (70 km NE of Sirjan), Akhtarchi (Khomein area).
- Sari Gunay, Zavarian and Zaglic were reordered from scrambled Persian digits.
- For 11 of the 14 deposits in the size table, no discovery year or method was found.

## What are the legal route and the penalties in 2025-2026?

### Takeaway
Looking at free satellite images needs no permit that I could find, but drilling or extracting without an exploration permit is a criminal matter, and owning or using a metal detector without a Cultural Heritage permit is itself an offence. The cadastre reopened in stages from Shahrivar 1405, and at least one province now asks applicants for a technical-and-financial competence certificate. This is a reading of public pages, not legal advice.

### Cited Findings

**Gold's legal class**
- Article 3 of the Mining Law (amended 22 Aban 1390) names gold (طلا) among class 2 minerals. [Article 3](https://davoudabadi.ir/page/9351264/ماده-3-قانون-معادن)

**Getting an exploration permit (پروانه اکتشاف)**
- Source for this block: the Mining Law bylaw of 11 Tir 1392 as published on [Mizan](https://www.mizanonline.ir/fa/news/4750730/آیین-نامه-اجرایی-قانون-معادن-اصلاحات) (page dated 2 Dey 1402, last amendment shown is from 1396).
  - A private person must be 18 or older, show technical and financial capacity, and not be banned. One registration request or exploration permit at a time.
  - A free area is one not registered before, or one released by the ministry.
  - Steps: registration within 7 working days, next-stage request within 10 days, plan and payment within 1 month.
  - Class 2 metals (group 6): up to 250 km², in four stages of 6 months, 6 months, 1 year and 1 year. A final report then leads to the discovery certificate (گواهی کشف). The page does not name gold in this group.
- Article 24: before a permit, the ministry asks other agencies about roads and railways, cities, dams and qanats, forests and pastures, sacred and historic sites, military sites, national parks and protected areas, and radioactive areas. Agencies have 2 months, silence counts as consent, and the permit should issue within 3 months. [Article 24](https://davoudabadi.ir/page/6593017/ماده-24-قانون-معادن), [amendment text](https://www.ravihesab.com/53149)

**Cadastre (کاداستر) status in 1405**
- Registration restarted as a pilot on 22 Shahrivar 1405 in North Khorasan, Zanjan, and Sistan and Baluchestan. [Khabar Online, 14 Shahrivar 1405](https://www.khabaronline.ir/news/2270306/)
- West Azerbaijan opened on 17 Aban 1405, only for holders of a valid certificate of technical and financial competence (گواهی صلاحیت فنی و مالی), and only for free areas. Blocked areas stay excluded "until further notice". [IRIB, 14 Aban 1405](https://www.irib-news.ir/fa/news/5958193/)
- A third-party guide says the public cadastre map shows free and occupied areas, uses WGS84 UTM zones 38 to 41, accepts SHP and KML uploads, and that the land fee was about 10 to 15 million rial per km² in 1402. Not verified. [Pishkhanak](https://pishkhanak.com/blog/iran-mining-cadastre-system-guide)

**Penalties for unlicensed work**
- Article 19: anyone who drills for exploration or extracts without a permit is treated as having seized public property. The offence counts as flagrant, police must stop it, and the ministry must claim damages. Obstructing licensed work carries 1 to 6 months in prison or a fine of twice the damage. [Article 19](https://davoudabadi.ir/page/7543269/ماده-19-قانون-معادن)
- Enforcement is active. On 5 Mordad 1405 three unlicensed gold workshops in East Azerbaijan were reported sealed, and the provincial mining chief said only mine owners or their contractors may recover gold from soil or concentrate. [Mehr](https://www.mehrnews.com/news/6899079/)
- In Kaleibar, 15 illegal diggers were arrested with 2 t of gold-bearing rock (headline read in search results). [Mashregh](https://www.mashreghnews.ir/news/1832156)

**Metal detectors (فلزیاب)**
- A single-article law of 1379: making, buying, selling, keeping, advertising or using one needs a permit from the Cultural Heritage Organization, and the penalty is confiscation. The only exemption is for state agencies doing their own duties. No exemption for mining or exploration was seen. A 1382 bylaw adds an extra permission inside environmental protected areas. [Text and commentary](https://www.heyvalaw.com/web/articles/view/5847/مجازات-حمل-و-نگهداری-فلزیاب.html)
- Judges disagree on which court hears these cases: the majority view is the state discretionary-punishments body (تعزیرات حکومتی), a minority says Criminal Court Two. [Judicial session, 23 Tir 1401](https://edalatsara.com/neshast/صلاحیت-رسیدگی-پروندههای-مربوط-به-فلزیاب)

**Treasure hunting (گنج‌یابی)**
- Penal Code Article 562: digging for historical property carries 6 months to 3 years in prison, plus confiscation of finds and tools. The maximum applies at registered or religious sites, and buying or selling such finds carries the same range. [Article 562](https://davoudabadi.ir/page/6813074/ماده-562-قانون-مجازات-اسلامی)

### Inferences
- The app should show the legal step next to every target: check the cadastre map, then request registration, then sample under a permit. It should not guide anyone to dig.
- Many Iranian gold deposits sit on ancient workings (Muteh is one). Old diggings are a good exploration clue and also exactly where Article 562 risk is highest.
- A metal detector should not be suggested as a tool in the app without this warning.
- Article 19 names drilling and extraction. Whether picking up a few surface rock chips without a permit is allowed was not settled by any page I read, so the app should not say that it is.

### Gaps
- Whether the Mining Law itself was amended in 1404-1405: reform was reported in committee ([Bourse Press](https://boursepress.ir/news/197220/), search extract), and no passed amendment was found.
- No current official fee or price list, and no 1405 list of open provinces beyond the four above.
- No special ban, quota or separate permit for gold exploration was found, but absence from these pages is not proof.
- The official law databases (rc.majlis.ir, faolex) were unreachable or blocked, so the articles above come from law-firm and news copies. A lawyer or the provincial mining office (سازمان صمت) should confirm them.

## Where remote sensing pointed to targets in Iran, how many were confirmed in the field?

### Takeaway
No Iranian study I could read reports a full count of targets tested against targets that failed, so no honest national success rate exists here. The nearest numbers are 7 of 10 samples at or above 100 ppb Au on one sheet, and gold in about 82% of guided boreholes at one already-known deposit. Both come from spots already known or picked as mineralised, so a new area would probably do worse.

### Cited Findings

**Followed by assays or drilling**

| Study | What was tested | Result | Limits | Source |
|---|---|---|---|---|
| Saveh sheet | 10 rock samples from selected zones | Au in ppb: 389.7, 29.5, 1134, 136.8, 1499, 0.01, 100, 152, 1575, 86. That is 3 of 10 at 1 g/t or more, 7 of 10 at 100 ppb or more | mineralised spots were chosen, not random | [Rezaei et al.](https://journals.pan.pl/Content/86081/PDF/rezaei-i-inni.pdf) |
| Siahcheshmeh | model-guided drilling | gold-bearing intervals in about 82% of boreholes | known deposit; abstract only | [OGR 2025](https://doi.org/10.1016/j.oregeorev.2025.107066) |
| Kabudan | 3 boreholes on the main induced-polarisation (IP) anomaly | up to 8 ppm Au | ground geophysics chose the holes; known prospect | [Sci. Rep. 2026](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12972122/fullTextXML) |
| Kervian | IP anomalies | those in phyllite/carbonate carried over 1 g/t; **those in altered mylonite had no commercial gold** | known deposit; a useful failure case | [JME](https://jme.shahroodut.ac.ir/article_2052_be78331d92b1fc4065bafd268da6ad14.pdf) |
| Zailik | 3 boreholes | paper says they confirmed the targets | no hit rate | [AAG](https://aag.scu.ac.ir/article_18601_0bf0b26798f42e0ca56680ec6f103daa.pdf) |
| Bab-Zangoeie (copper) | drilling of proposed targets | confirmed | copper, not gold | [JEG](https://doi.org/10.52547/jeg.15.2.337) |
| Daraloo-Sarmeshk (copper, ASTER) | ground checks | "in all cases, proved to be positive" | checks alteration in a copper belt, not gold grade | [OGR 2015](https://doi.org/10.1016/j.oregeorev.2015.04.010) |

**Checked only against known deposits, or in the field without gold assays**
- Ahar-Arasbaran: 5 areas visited, 120 rock samples, 30 XRD. Map accuracy 76.66%, kappa 0.71, on 30 GPS points. That is accuracy for alteration classes. No gold assays appeared in the part I read (about the first 57%). [Remote Sensing 2020](https://www.mdpi.com/2072-4292/12/1/105)
- Saqqez: three fuzzy models matched seven known prospects with scores of 85.65, 85.29 and 78.47%. No new target was tested. [EOGE](https://doi.org/10.22059/eoge.2019.263180.1027)
- Torbat-e Heydarieh: the fault buffer covers 28% of the area but holds only 10 of 27 known occurrences (37%), so distance to faults was a weak predictor there. [JME](https://jme.shahroodut.ac.ir/article_324_b0a714f7e7e7881639c16bcd543ba9a5.pdf)
- Feyz-Abad: three targets, map called "valid" from field observation, no counts. [JME](https://jme.shahroodut.ac.ir/article_983_87cc900d47dcfef613230adf694ef555.pdf)
- Zaglic: the 90.24% figure is alteration-class accuracy, not gold. [Econ. Geol. J.](https://doi.org/10.22067/econg.2025.1138)
- Muteh ASTER: some mapped zones visited and sampled, no numbers. [EGU 2016](https://meetingorganizer.copernicus.org/EGU2016/EGU2016-9519-1.pdf)
- For scale, a real regional survey near Ahar used 620 stream-sediment, 422 BLEG and 84 rock samples. [Resource Geology](https://doi.org/10.1111/rge.12098)

### Inferences
- High percentages in Iranian papers are mostly accuracy of alteration maps, or agreement with deposits already known. They must not be shown in the app as a chance of finding gold.
- Studies that failed are probably published less often, so the real rate is likely lower than these numbers suggest.
- Kervian shows why the app should weight host rock along with alteration: the same kind of anomaly carried gold in one rock and none in another.
- A sensible wording for the app: "resembles the surface pattern of type X, not tested".

### Gaps
- No case was found of a new Iranian gold deposit discovered from satellite data alone. This was not searched exhaustively.
- For Siahcheshmeh, Bab-Zangoeie and Daraloo only abstracts were read.
- What radar (SAR) adds was not tested against gold assays in any Iranian study found. At Hizejan it was used only to draw lineaments ([OJG 2016](https://content.scirp.org/pdf/ojg_2016041915345719.pdf)).

## Which Iranian geology, geochemistry and geophysics data can a private person get, and at what price?

### Takeaway
The 1:100,000 geological maps are posted on the national geoscience site NGDIR, and many state exploration reports are free on data.gov.ir. Digital layers are sold through NGDIR. No price was found. Neither site loaded from this machine (timeouts, cause unknown), so the user should try both on a normal connection without a VPN.

### Cited Findings
- **NGDIR map pages** carry the 1:100,000 sheet as an attachment, some with the report, for example [Moalleman](https://www.ngdir.ir/contents/2275/) and [Varzaqan](https://www.ngdir.ir/contents/2399/) (search extracts).
- **NGDIR digital layers** can be "received and bought" through webgis.ngdir.ir and the metadata site csw.ngdir.ir. [NGDIR, Kabudan sheet](https://www.ngdir.ir/contents/2811/) (search extract)
- **data.gov.ir** hosts state exploration reports as free downloads (found through search, not opened):
  - [Zarshuran final technical report](https://data.gov.ir/dataset/543d9709-501b-45bb-a55a-565cd28511c1/resource/522eba58-9379-421d-b7e3-1dbe00e783bd/download/final_technical_report__zarshuran_gold_project.doc)
  - [South Qabaqloujeh final report](https://catalog.data.gov.ir/dataset/a593b9a7-4ee1-4341-b44d-ac1ae431296b/resource/249431cf-e257-4caa-bc72-2ee8ba21072f/download/southern_ghabaqloujeh_final.pdf)
  - [Cheshmeh Zard](https://data.gov.ir/dataset/fc9ba2fb-3cba-4a5f-babd-e183e01c4741/resource/eb36ecda-80ad-42bd-963b-cb8f06407234/download/chshme_zard.pdf), [Kasnazan](https://data.gov.ir/dataset/0d39e7b0-a297-438c-ad71-170ea6ba3903/resource/4a06179e-c54c-44d8-9aa7-b1d257b782cc/download/kasnazan.pdf), [Garmab](https://data.gov.ir/dataset/6b6aac00-d06b-4663-8ebe-aef618dbd7d3/resource/791386a5-ff72-416f-bd13-00efb10c17b5/download/report_garmab.pdf), [Marzban](https://data.gov.ir/dataset/93245146-c282-4e99-a121-44632c3adb34/resource/176d6d70-709a-42d0-ba75-23e875fe76e0/download/marzban-_report.pdf)
  - [BLEG gold survey report](https://data.gov.ir/dataset/1a8374f7-d84a-4311-ade1-27194eac4413/resource/26381624-c67b-44b2-aed9-f20815201237/download/bleg_report.doc) (Anar/Yazd)
- **New data is due.** The Seventh Development Plan obliges GSI to collect, standardise and publish all base data. Of 420 planned maps, 70 were done and about 120 were due that year. Under 650,000 line-km of airborne geophysics had been flown against a target of 2 million. [Mehr, 27 Mordad 1404](https://www.mehrnews.com/news/6563369/)
- **Recent GSI work:** 35 sheets sampled with over 40,000 samples; 37 sheet reports for Kurdistan and Mahabad with 922 anomaly zones; 82,000 line-km flown at Bardaskan-Kashmar giving 48 zones. [Mehr, 29 Mehr 1404](https://www.mehrnews.com/news/6629826/)

### Inferences
- The most valuable single download for the user is the set of Kurdistan and Mahabad geochemistry reports (922 anomaly zones), because pathfinder elements are what satellites cannot see. Whether they are public yet is not known.
- The data.gov.ir reports probably hold borehole, trench and grid coordinates that would fix many gaps in the CSV.
- Suggested order for the user: data.gov.ir, NGDIR map pages, webgis.ngdir.ir, then a written request to GSI or the provincial mining office.

### Gaps
- **Price: not found.** One undated news item says NGDIR downloads cost "very little". No tariff was seen.
- Whether a private person can buy raw geochemistry tables or gridded airborne data was not confirmed.
- ngdir.ir, gsi.ir, data.gov.ir and ganj.irandoc.ac.ir all timed out from here, so none of the listed files was opened.

## What surface signs mark each deposit type, and which can a satellite see?

### Takeaway
Satellites see alteration minerals and structures, never gold and never the pathfinder elements. The best remote targets in Iran are types with wide alteration halos: porphyry, high-sulphidation epithermal and large silica caps. Narrow orogenic and epithermal veins are the hardest.

### Cited Findings

| Type | Iranian examples | Host and structure | Alteration and minerals | Pathfinders | Source |
|---|---|---|---|---|---|
| Carlin-like | Zarshuran, Aghdarreh, Arabshah | carbonate, black schist, reef limestone; active geothermal field | silicification | As, Sb, Hg | [SEG review](https://doi.org/10.5382/rev.20.09), [Arabshah](https://aag.scu.ac.ir/article_12709.html) |
| Orogenic | Saqqez belt, Zartorosht, Godar Sorkh | shear zones in greenschist-facies rocks; Zartorosht veins on E-W normal faults, Godar Sorkh N45W | sericite, carbonate, chlorite, silica, pyrite, arsenopyrite | Au, As, Bi, Hg in Saqqez stream sediments | [Zartorosht](https://doi.org/10.1016/j.oregeorev.2021.104600), [Godar Sorkh](https://econg.um.ac.ir/article_40607.html), [Saqqez](https://doi.org/10.19111/bmre.82761) |
| Epithermal, low/intermediate sulphidation | Chahnaly, Sari Gunay, Glojeh, Chah Zard, Tikmehdash 2 | volcanic rocks; Chahnaly breccias trend 030, Glojeh veins NW-SE, Tikmehdash NE-SW | chalcedony, adularia; phyllic, argillic and silicic zones | As, Sb; As-Te at Chah Zard | [Chahnaly](https://doi.org/10.2113/econgeo.111.3.619), [Sari Gunay](https://doi.org/10.2113/gsecongeo.101.8.1455), [Glojeh](https://econg.um.ac.ir/article_29530_en.html), [Chah Zard](https://doi.org/10.1144/geochem2020-031), [Tikmehdash](https://doi.org/10.22067/econg.2025.1147) |
| Epithermal, high sulphidation | Touzlar | E-W extensional structures in volcanic and subvolcanic rocks | massive silicified zones and breccia-quartz veins inside a hydrothermal alteration zone | not read | [OGR 2014](https://doi.org/10.1016/j.oregeorev.2014.05.013) |
| Epithermal breccia | Khunik | hydrothermal breccia about 730 by 750 m | see source | Au 2-4600 ppb, Sb 6.9-133.5, As 0.5-158, Hg 0.2-4.95 ppm | [Econ. Geol. J.](https://doi.org/10.22067/econg.v11i3.71480) |
| Intrusion-related | Hired, Tareek Darreh, Astaneh | Hired: reduced ilmenite-series granitoid; Tareek Darreh: E-W veins; Astaneh: crossing NE-SW and NW-SE lineaments | pyrrhotite, arsenopyrite; Astaneh: sericite, clays, jarosite | Au-Cu-Bi-Te-Ag at Tareek Darreh | [Hired](https://aag.scu.ac.ir/article_11561.html), [Tareek Darreh](https://revistas.unal.edu.co/index.php/geocol/article/download/21687/v35n1Nezafati), [Astaneh](https://doi.org/10.1080/19479832.2021.1915395) |
| Porphyry Cu-Au | Shadan, Masjed Daghi | Shadan sheeted veins at 315-345° | potassic core, propylitic rim (Masjed Daghi) | Cu, Au | [Shadan](https://www.mdpi.com/2075-163X/13/4/471), [Masjed Daghi](https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2025.1603296/full) |
| IOCG | Kuh-e Zar (Torbat) | Eocene tuff and lava cut by Oligo-Miocene granitoids; veins, stockwork and breccia in strike-slip fault zones | wide propylitic (chlorite) zone, silica only at the ore, small argillic and albite patches; specularite, goethite, limonite, malachite | Cu, Pb, Ba minerals with the gold | [Econ. Geol. J. 2010](https://doi.org/10.22067/econg.v1i1.3681) |
| Au-rich VMS | Barika | sheared metaandesite, greenschist facies | pyrite, sphalerite, galena, stibnite, sulphosalts | Ag, Sb, Zn, Pb | [Econ. Geol. J.](https://econg.um.ac.ir/article_31717.html) |

**Size of the targets**
- Tikmehdash 2 veins are 0.1 to 3 m thick and 30 to 500 m long. [Econ. Geol. J.](https://doi.org/10.22067/econg.2025.1147)
- Shahr-e Babak jasperoids are under 120 m long and about 10 m wide, trend E-W, and carry 1.5 g/t. [EGU 2023](https://doi.org/10.5194/egusphere-egu23-3961)

**What satellites were used for**
- ASTER work in the Ahar-Arasbaran area mapped alteration classes and checked them with field samples and XRD. [Remote Sensing 2020](https://www.mdpi.com/2072-4292/12/1/105)
- Radar (ASAR) at Hizejan was used to extract lineaments, mostly NW-SE. [OJG 2016](https://content.scirp.org/pdf/ojg_2016041915345719.pdf)

### Inferences

| Sign | Visible from free satellites? |
|---|---|
| Iron oxides, jarosite staining | Yes, Sentinel-2 and Landsat, if rock is bare |
| Sericite, kaolinite, alunite (phyllic, argillic) | Yes, ASTER SWIR (archive to 2008) and hyperspectral scenes |
| Chlorite, epidote, carbonate (propylitic) | Partly; easily confused with unaltered basic rocks and limestone |
| Silica caps, jasperoid | Partly, ASTER thermal at 90 m; often too small |
| Faults, shear zones, lineaments | Yes, radar and elevation data |
| Specularite, sheeted veins, breccia texture | Rarely; high-resolution imagery at best |
| Adularia, pyrite, arsenopyrite | No in practice |
| As, Sb, Hg, Te, Bi and gold itself | No. Needs soil, stream or rock samples |

- A vein 0.1 to 3 m thick fills at most a tenth of a 30 m ASTER pixel's width, so the app can find the altered halo, not the vein.
- Vein direction differs from deposit to deposit (E-W, NE-SW, NW-SE, N45W), so no single national fault direction should be favoured. A direction rule only makes sense inside one belt.
- The satellite table above is general remote-sensing knowledge applied to these signs. The sensor details belong to `satellite_methods.md` in this folder.

### Gaps
- Most signs come from abstracts, not full papers, so widths of the alteration halos are mostly missing.
- No source was found that measures, for Iranian gold deposits, how often each alteration type occurs without any gold. That false-alarm rate is the most useful missing number for the app.
- Pathfinder values for most deposits, and alteration minerals for Touzlar, were not read.
