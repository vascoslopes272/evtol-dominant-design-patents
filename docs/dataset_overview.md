# eVTOL_dataset, file by file



## `eVTOL_dataset/`



### `01_query/`



#### `patseer_1639_2026-06-08.xlsx` (764.4 KB)

The PatSeer export of that query: bibliographic data, family, legal status and citation counts of each family. The patent texts (abstract, description, claims) and the PatSeer scores and classifications are not included. Source: PatSeer (Gridlogics).

**One row per:** patent family

**Depends on:** `query_thesis.txt`

Sheet “Sheet1”, 1 639 rows · 58 columns

| column | example | filled |
|---|---|---|
| `Record Number` | US2022267016A1 | 100 % |
| `Title` | ELECTRICALLY POWERED ROTARY-WING AIRCRAFT | 100 % |
| `CPC` | H02J2105/32; H02J7/80; B64D27/34; B64D27/31; B64D31/16; B64D27/357; B… | 100 % |
| `PDF Link` | PDF Link | 99 % |
| `Record Type` | Application | 100 % |
| `Publication/Issue Date` | 2022-08-25 00:00:00 | 100 % |
| `Filing/Application Date` | 2022-02-16 00:00:00 | 100 % |
| `Estimated Expiry Date` | 2042-02-21 00:00:00 | 100 % |
| `EFAM Earliest Priority Date` | 2021-02-25 00:00:00 | 100 % |
| `EFAM Earliest Publication Date` | 2022-08-25 00:00:00 | 100 % |
| `Priority Dates (All)` | 25-Feb-2021 | 100 % |
| `Application No.` | US202217673595A | 100 % |
| `Priority Country Code` | EP | 100 % |
| `Priority Year` | 2021 | 100 % |
| `Register Legal Status` | Patented Case | 57 % |
| `Register Legal Status Date` | 17-Apr-2024 | 57 % |
| `Number Of Claims` | 13 | 100 % |
| `No. of Independent Claims` | 1 | 100 % |
| `No. of Assignees` | 1 | 100 % |
| `Assignee` | AIRBUS HELICOPTERS DEUTSCHLAND GMBH (DE) | 100 % |
| `Assignee Original` | AIRBUS HELICOPTERS DEUTSCHLAND GMBH (DE) | 100 % |
| `Assignee Country` | DE | 97 % |
| `Current Assignee` | AIRBUS URBAN MOBILITY GMBH  ( DE ) | 100 % |
| `Current Owner` | AIRBUS URBAN MOBILITY GMBH | 100 % |
| `Inventors` | LANZENDOERFER SILVIO  (DE); PREISSER GERO  (DE); GEISS MICHAEL  (DE) | 98 % |
| `No. of Inventors` | 3 | 100 % |
| `IPC Original (ICO)` | B64C39/00 | 3 % |
| `Simple Family Members` | US11975852B2 / US2022267016A1  EP4049930A1 / EP4049930B1 | 93 % |
| `Simple Family ID` | 75223306 | 100 % |
| `Simple Family Publication Dates` | 07-May-2024 / 25-Aug-2022  31-Aug-2022 / 06-Dec-2023 | 93 % |
| `SFAM All countries` | US, EP | 100 % |
| `Family Legal Status(Dead/Alive)` | ALIVE | 100 % |
| `No. of Simple Family Members` | 4 | 100 % |
| `Backward Citation Count` | 5 | 100 % |
| `No. of Forward Citations (Individual)` | 2 | 100 % |
| `No. of Forward Citations (All Simple Family Members)` | 4 | 100 % |
| `No. of Forward Citing Families` | 3 | 100 % |
| `No.of non self citations(forward citation)` | 3 | 100 % |
| `No.of non self citations(backward citation)` | 5 | 100 % |
| `No. of References` | 2 | 100 % |
| `Legal Status Current` | ACTIVE - GRANTED | 100 % |
| `Legal Status (Dead/Alive)` | ALIVE | 100 % |
| `Region` | AMERICAS | 100 % |
| `Publication Country` | US | 100 % |
| `Application No. Original` | US17673595 | 100 % |
| `Priority Date (Record)` | 2021-02-25 00:00:00 | 100 % |
| `PCT Application Number` | WO2019IL051433 | 13 % |
| `PCT Application Date` | 30-Dec-2019 | 13 % |
| `PCT Publication Number` | WO2020141513A2 | 9 % |
| `PCT Publication Date` | 24-Nov-2022 | 1 % |
| `SFAM Earliest Priority date` | 2021-02-25 00:00:00 | 100 % |
| `SFAM Earliest Publication Date` | 2022-08-25 00:00:00 | 100 % |
| `Assignee City` | DONAUWORTH | 69 % |
| `Inventor Country` |  DE-3 | 81 % |
| `First Named Inventor` | LANZENDOERFER SILVIO  ( DE ) | 98 % |
| `Applicant` | AIRBUS HELICOPTERS DEUTSCHLAND GMBH (DONAUWORTH) | 100 % |
| `Assignee Type` | FIRM | 100 % |
| `No. of Extended Family Members` | 4 | 100 % |

#### `query_thesis.txt` (1.0 KB)

The PatSeer query, in one line, as PatSeer accepts it. It returns the 1 639 patent families.

### `02_gold_standard/`



#### `21_census_candidates.csv` (201.5 KB)

Who could enter the census of mature eVTOL programmes, and why each one entered or not. Long table: `list` says which list a row comes from.

**One row per:** candidate and list

**Depends on:** `06_external` (directory and AAM index), file 44, file 45. For the `census` rows the `outcome` also depends on files 25 and 27

419 rows · 9 columns

| column | example | filled |
|---|---|---|
| `list` | census | 100 % |
| **derived** | | |
| `company` | Pivotal | 100 % |
| `aircraft` | BlackFly V2 | 96 % |
| `category` | Hoverbike/PFD | 83 % |
| `first_flight_year` | 2014.0 | 76 % |
| `trl` | 7.0 | 42 % |
| `outcome` | missing, with patent | 19 % |
| `reason` | academic or private actor | 17 % |
| `details` | {"criterion": "VFS TRL 7", "trl7_sentence": "The aircraft has made se… | 100 % |

#### `22_searches_described.md` (6.9 KB)

The ten PatSeer searches (companies, programmes, multicopters), each with a description and its query.

**Depends on:** file 21

#### `23_search_query.txt` (5.5 KB)

The ten queries joined with OR.

**Depends on:** file 22

#### `25_search_hits_per_aircraft.csv` (1.6 KB)

How many families each search returned for each census aircraft.

**One row per:** aircraft and search

**Depends on:** files 21, 23, 27

35 rows · 4 columns

| column | example | filled |
|---|---|---|
| `search` | census | 100 % |
| `aircraft` | BlackFly V2 | 100 % |
| **derived** | | |
| `company` | Pivotal | 100 % |
| `n_families` | 0 | 100 % |

#### `26_search_triage.xlsx` (1.9 MB)

Automatic triage of the exported families using keywords and PatentSBERTa only: whether the family is in the dataset, which keyword groups it matches, a keyword verdict, SBERT estimates and a review priority. The `coder_` columns are left for a reading. Sheets: `triage`, `regexes`, `codebook`.

**One row per:** patent family

**Depends on:** file 24, `01_query` export, files 27, 29 (to mark families already decided)

Sheet “triage”, 2 679 rows · 67 columns

| column | example | filled |
|---|---|---|
| `Record Number` | EP4335754A1 | 100 % |
| `Simple Family ID` | 83283077 | 100 % |
| `Title` | AIRCRAFT GROUND HANDLING APPARATUS AND AIRCRAFT | 100 % |
| `Assignee` | VOLOCOPTER GMBH (DE) | 100 % |
| `Priority Year` | 2022 | 100 % |
| `Publication/Issue Date` | 2024-03-13 00:00:00 | 100 % |
| `CPC` | B64F1/364; B64F1/125; B64F1/227; B64F1/31 | 75 % |
| `PDF Link` | PDF Link | 99 % |
| `Simple Family Members` | EP4335754A1 | 99 % |
| `Abstract` | We describe a ground handling apparatus (1) for an aircraft (20), in … | 97 % |
| `in_dataset` | False | 100 % |
| `author_decision_recorded` | False | 100 % |
| `kw_electric_field` | abstract | 42 % |
| `kw_electric_evidence` | We describe a ground handling apparatus (1) for an aircraft (20), in … | 42 % |
| `kw_electric_n` | 42 | 100 % |
| `kw_vtol_field` | abstract | 47 % |
| `kw_vtol_evidence` | We describe a ground handling apparatus (1) for an aircraft (20), in … | 47 % |
| `kw_vtol_n` | 21 | 100 % |
| `kw_passenger_field` | abstract | 71 % |
| `kw_passenger_evidence` | iii) a passenger access device that provides at least one step (19) f… | 71 % |
| `kw_passenger_n` | 40 | 100 % |
| `kw_multicopter_field` | abstract | 39 % |
| `kw_multicopter_evidence` | We describe a ground handling apparatus (1) for an aircraft (20), in … | 39 % |
| `kw_multicopter_n` | 17 | 100 % |
| `kw_uav_field` | description | 34 % |
| `kw_uav_evidence` | Models or drones can have fun, made on the basis of this miniaturized… | 34 % |
| `kw_uav_n` | 0 | 100 % |
| `kw_helicopter_field` | description | 32 % |
| `kw_helicopter_evidence` | Compared to gasoline-powered aircraft such as helicopters, however, t… | 32 % |
| `kw_helicopter_n` | 0 | 100 % |
| `kw_wing_field` | abstract | 51 % |
| `kw_wing_evidence` | Comprising a fuselage and wings located on the two sides of the fusel… | 51 % |
| `kw_wing_n` | 0 | 100 % |
| `kw_component_field` | abstract | 85 % |
| `kw_component_evidence` | ii) a battery swapping device for extracting and inserting a battery … | 85 % |
| `kw_component_n` | 113 | 100 % |
| `kw_electric` | strong | 100 % |
| `kw_vtol` | strong | 100 % |
| `kw_passenger` | strong | 100 % |
| `kw_multicopter` | strong | 100 % |
| `kw_verdict` | in | 100 % |
| `sbert_scope` | Architectural Subsystem Enabler | 90 % |
| `sbert_scope_conf` | 0.5213 | 90 % |
| `sbert_field` | Control/Avionics | 90 % |
| `sbert_field_conf` | 0.4531 | 90 % |
| `sbert_target` | Redundancy/Safety | 90 % |
| `sbert_target_conf` | 0.4364 | 90 % |
| `sbert_avg_conf` | 0.4703 | 90 % |
| `sbert_arch` | DS | 90 % |
| `sbert_arch_conf` | 0.3 | 90 % |
| `sbert_arch_margin` | 0.0103 | 90 % |
| `sbert_arch_flagged` | True | 90 % |
| `sbert_domain_aux` | crewed multicopter | 90 % |
| `sbert_domain_aux_conf` | 0.4922 | 90 % |
| `sbert_complete_aircraft` | True | 100 % |
| `flag_keywords` | True | 100 % |
| `flag_sbert` | True | 100 % |
| `core_strong` | True | 100 % |
| `review_priority` | 1 | 100 % |
| `to_review` | True | 100 % |
| `coder_shows_crewed_aircraft` | n | 2 % |
| `coder_architecture` | MR | 1 % |
| `coder_vfs_design` | Volocopter 2X | 1 % |
| `coder_in_627` | n | 1 % |
| `coder_design_key` | volocopter_DE102018133096A1 | 1 % |
| `coder_in_domain` | yes | 1 % |
| `coder_notes` | DE102018133096A1 is the same design | 1 % |

Sheet “regexes”, 8 rows · 2 columns

| column | example | filled |
|---|---|---|
| `flag` | electric | 100 % |
| `regex` | \belectri\w*\W+(?:\w+\W+){0,2}(?:motor/propuls/driv/power/engine/roto… | 100 % |

Sheet “codebook”, 11 rows · 2 columns

| column | example | filled |
|---|---|---|
| `column` | in_dataset | 100 % |
| `meaning` | the family is one of the 1 639 of the dataset | 100 % |

#### `27_author_answers.csv` (13.4 KB)

The author's answers on the review pages, in order of step (column `step`).

**One row per:** answer

**Depends on:** files 21, 25 and the design ids of file 45

231 rows · 6 columns

| column | example | filled |
|---|---|---|
| `step` | pool | 100 % |
| `item` | SHy4 | 100 % |
| **derived** | | |
| `company` | Joby Aviation | 68 % |
| `answer` | family | 92 % |
| `families` | US2021125515A1 | 7 % |
| `note` | The only Volocopter family of the pool in the window (US2015012154A1,… | 12 % |

#### `28_query_misses.xlsx` (9.8 KB)

Which clause of the query leaves out each family: winged programmes that were missed, and multicopter families. Rule based.

**One row per:** patent family

**Depends on:** file 23, files 27 and 29 (the families checked are those matched to a census aircraft). The query clauses are rules written by hand, and the multicopter sheet uses the author's reading of the pool of file 24, which is not published as a file

Sheet “winged_missed”, 14 rows · 18 columns

| column | example | filled |
|---|---|---|
| `aircraft` | EHang EH216-S | 100 % |
| `family` | CN214267937U | 100 % |
| `record_in_export` | CN214267937U | 100 % |
| `title` | Constant-strength arm and multi-rotor manned aircraft with same | 100 % |
| `text_chars` | 29077 | 100 % |
| `1 CPC B64C29` | False | 100 % |
| `2 architecture words (W5)` | True | 100 % |
| `3 electric (CPC B64D27/30-34 or words)` | False | 100 % |
| `4 no excluded CPC` | True | 100 % |
| `5 no combustion or fuel-cell words (TA)` | True | 100 % |
| `6 no UAV, unmanned, drone (TA)` | True | 100 % |
| `7 no excluded title words` | True | 100 % |
| `fails` | 1 CPC B64C29 / 3 electric (CPC B64D27/30-34 or words) | 86 % |
| `UAV hit` |  | 0 % |
| `title hit` | METHOD; METHOD | 21 % |
| `excluded CPC` | B64D45/00 | 14 % |
| `fuel hit` |  | 0 % |
| `CPC` | Y02T50/40 | 100 % |

Sheet “multicopters”, 17 rows · 17 columns

| column | example | filled |
|---|---|---|
| `Record Number` | CN220996738U | 100 % |
| `coder_vfs_design` | Aridge (XPeng) Land Aircraft Carrier | 88 % |
| `coder_in_627` | n | 100 % |
| `Title` | Flight power system, multi-rotor aircraft and hovercar | 100 % |
| `A1 CPC B64C29` | False | 100 % |
| `B1 scope (27/08 no 29, or U10/1 + crew)` | False | 100 % |
| `B2 multicopter words (TACD)` | True | 100 % |
| `B3 crew words (TA)` | False | 100 % |
| `4 architecture words (TACD)` | True | 100 % |
| `5 electric (CPC or TACD)` | False | 100 % |
| `6 year 2005-2026` | True | 100 % |
| `N1 not excluded CPC` | True | 100 % |
| `N2 not combustion (TA)` | True | 100 % |
| `N3 not UAV without crew (TA)` | True | 100 % |
| `N4 not helicopter words (TA)` | True | 100 % |
| `N5 not component title` | True | 100 % |
| `branch B` | False | 100 % |

#### `29_gold_standard.csv` (16.0 KB)

The gold standard: every census aircraft, its programme and the result (`captured`; `outside, patent found`: a patent of the aircraft exists but its design is not in the dataset, because the query did not return its family or the domain gate excluded it; `no patent found`; `search pending`: two aircraft, V600 and SHy4, were not searched and do not enter the shares).

**One row per:** census aircraft

**Depends on:** files 21, 25, 27

69 rows · 16 columns

| column | example | filled |
|---|---|---|
| `entered_by` | census (index or TRL 7) | 100 % |
| `criterion` | VFS TRL 7 | 100 % |
| **derived** | | |
| `company` | Pivotal | 100 % |
| `aircraft` | BlackFly V2 | 100 % |
| `category` | Hoverbike/PFD | 100 % |
| `first_flight_year` | 2014 | 100 % |
| `aircraft_outcome` | outside, patent found | 100 % |
| `design_ids` | CN111301676A_ad1 | 42 % |
| `family` | US2014097290A1 | 17 % |
| `url` | https://evtol.news/opener-blackfly-v2 | 100 % |
| `programme` | pivotal / Hoverbike/PFD | 100 % |
| `programme_size` | 1 | 100 % |
| `programme_outcome` | outside, patent found | 100 % |
| `decided_by` | BlackFly V2 | 100 % |
| `mixed` | yes | 13 % |
| `tier` | TRL 7 or higher | 100 % |

### `03_patents/`



#### `30_wizard_input_suggestions.xlsx` (3.8 MB)

The suggestions the wizard loads with a batch, in the long format (patent, section, sub-dimension, field, definition, options, value, confidence, source, image path, needs review). The `Source` column says where each suggestion comes from (`siglip`, `sbert`, `ensemble`, `patseer`, among others).

**One row per:** suggested field of a patent, figure or aircraft

**Depends on:** `01_query` export, `05_images`

Sheet “Review”, 56 187 rows · 11 columns

| column | example | filled |
|---|---|---|
| `Patent_ID` | US2021331794A1 | 100 % |
| `Section` | T1 | 100 % |
| `Sub_Dimension` | Patent Title | 100 % |
| `Field` | title | 100 % |
| `Definition` | Patent Title | 100 % |
| `Options` | true/false | 37 % |
| `Value` | Aeronautical Apparatus | 83 % |
| `Confidence` | 0.5714 | 36 % |
| `Source` | sbert | 68 % |
| `Image_Path` | 05_images/crops/Batch_01/US2021331794A1_78221758/US20210331794A1_D000… | 51 % |
| `Needs_Review` | 1 | 35 % |

#### `31_patent_text_extraction.csv` (2.6 MB)

What a script read in the text of each patent (name, powertrain, take-off, UAV, with the quoted sentence and a confidence). The author's final value sits next to it in the `_human` and `_final` columns.

**One row per:** patent family

**Depends on:** `01_query` export, file 32 (the `wizard_*` columns and the duplicate links are read from the record), `06_external/61_evtol_news_directory` (part of the aircraft names)

1 639 rows · 164 columns

| column | example | filled |
|---|---|---|
| **derived** | | |
| `patent_id` | US2020223542A1 | 100 % |
| `batch` | Batch_01 | 100 % |
| `company_canonical` | AMSL Innovations | 100 % |
| `assignee_raw` | AMSL INNOVATIONS PL (AU) | 100 % |
| `prototype_label` | Unclassified | 100 % |
| **T1** | | |
| `title` | WING TILT ACTUATION SYSTEM FOR ELECTRIC VERTICAL TAKE-OFF AND LANDING… | 100 % |
| `pdf_link` | https://api.patseer.com/data/pdf/IBa9A%24%24%24okAbue5Cn7xXnRn3%24%24… | 99 % |
| `wizard_approved` | True | 100 % |
| `wizard_disapprove_reason` | No Aircraft Image | 32 % |
| `wizard_aircraft_name` | AMSL INNOVATIONS | 63 % |
| `wizard_duplicate_type` | 1 | 27 % |
| `wizard_duplicate_of` | US2020223542A1 | 27 % |
| `wizard_arch_count` | 1 | 100 % |
| `wizard_variant_types` | TP / TP | 4 % |
| `wizard_edge_tags` | UAVSimilar | 4 % |
| `duplicate_root` | US2020223542A1 | 25 % |
| `duplicate_root_note` | you answered this duplicate yourself — kept | 25 % |
| `duplicate_root_aircraft` | 4 | 2 % |
| `duplicate_root_variant` | b | 1 % |
| `duplicate_ambiguous` | False | 25 % |
| `aircraft_group` | Amsl Innovations | 100 % |
| `aircraft_group_source` | wizard | 100 % |
| `aircraft_group_note` | D3 of US2022306289A1 (Honda Motor 2) — different aircraft, new number | 1 % |
| `aircraft_group_variants` | AERHART LLC 2a; AERHART LLC 2b | 4 % |
| `aircraft_name_variant_proposals` | CityAirbus; Vahana | 1 % |
| **derived** | | |
| `aircraft_name` | Vertiia | 23 % |
| `aircraft_name_source` | gazetteer | 23 % |
| `aircraft_name_confidence` | 0.95 | 23 % |
| `aircraft_name_in_text` | No | 23 % |
| `aircraft_name_section` | Summary of invention | 2 % |
| `aircraft_name_quote` | The high-speed remote advantage of Fixed Wing AirVehicle combines, an… | 2 % |
| `aircraft_name_alternatives` | CityAirbus; Vahana | 15 % |
| `aircraft_name_human` | Vertiia | 28 % |
| `aircraft_name_human_variants` | AIrbus Defence 3a; AIrbus Defence 3b; AIrbus Defence 3c; AIrbus Defen… | 1 % |
| `name_uncertain` |  | 0 % |
| `aircraft_name_final` | Vertiia | 100 % |
| `aircraft_name_final_variants` | AERHART LLC 2a; AERHART LLC 2b | 5 % |
| `is_electric` | Yes | 100 % |
| `is_electric_source` | keyword | 100 % |
| `powertrain` | BatteryElectric | 100 % |
| `powertrain_source` | keyword | 100 % |
| `powertrain_confidence` | 0.8 | 100 % |
| `powertrain_section` | Summary of invention | 100 % |
| `powertrain_quote` | In particular, the present invention relates to a wing tilt actuation… | 81 % |
| `powertrain_other` | Piston | 22 % |
| `powertrain_other_quote` | Claims: The aircraft according to claim 37 , wherein the thrust drive… | 22 % |
| `is_electric_human` | Yes | 11 % |
| `is_electric_human_variants` | No; No; No; No; No | 1 % |
| `electric_uncertain` | TRUE | 0 % |
| `is_electric_final` | Yes | 100 % |
| `is_electric_final_variants` | Yes; Yes | 5 % |
| `electric_similar_human` | ElectricSimilar | 2 % |
| `electric_similar_human_variants` |  | 0 % |
| `electric_similar_final` | ElectricSimilar | 5 % |
| `electric_similar_final_variants` | ;  | 5 % |
| `takeoff_mode` | VTOL | 96 % |
| `takeoff_source` | keyword | 96 % |
| `takeoff_confidence` | 0.8 | 96 % |
| `takeoff_section` | Title | 96 % |
| `takeoff_quote` | WING TILT ACTUATION SYSTEM FOR ELECTRIC VERTICAL TAKE-OFF AND LANDING… | 96 % |
| `takeoff_human` | VTOL | 8 % |
| `takeoff_human_variants` | VTOL; VTOL; VTOL; VTOL; VTOL | 1 % |
| `takeoff_uncertain` |  | 0 % |
| `takeoff_final` | VTOL | 98 % |
| `takeoff_final_variants` | VTOL; VTOL | 5 % |
| `uav_hint` | UAV | 12 % |
| `uav_source` | keyword | 12 % |
| `uav_confidence` | 0.8 | 12 % |
| `uav_section` | Description of drawings | 12 % |
| `uav_quote` | 1 is an illustration of a prior-art, four-propeller drone in which th… | 12 % |
| `uav_human` | No | 5 % |
| `uav_human_variants` | UAVSimilar; UAVSimilar | 1 % |
| `uav_uncertain` |  | 0 % |
| `uav_final` | No | 10 % |
| `uav_final_variants` | UAVSimilar; UAVSimilar | 5 % |
| `review_queue` |  | 0 % |
| `name_review` | False | 100 % |
| `electric_review` | False | 100 % |
| `takeoff_review` | False | 100 % |
| `uav_review` | False | 100 % |
| `needs_review` | True | 100 % |
| `review_reason` | proposed real name not found in patent text; proposed name is company… | 90 % |
| `review_status` | done | 18 % |
| `reviewed_by` | Vasco Lopes | 14 % |
| `reviewed_at` | 2026-09-09 | 18 % |
| `notes` |  | 0 % |
| `pub_office` | US | 100 % |
| `assignee_country` | AU | 97 % |
| `assignee_country_source` | assignee_string | 97 % |
| `region` | Asia-Pacific | 100 % |
| **T1** | | |
| `app_year` | 2018 | 100 % |
| `pub_year` | 2020 | 100 % |
| `industry_primary` | General_Unspecified | 100 % |
| `industry_source` | sbert | 100 % |
| `industry_confidence` | 0.3 | 100 % |
| `pax` | 2 | 1 % |
| `mtow_kg` | 3170.61 | 0 % |
| `payload_kg` |  | 0 % |
| `cruise_speed_kmh` | 648.2 | 0 % |
| `max_speed_kmh` |  | 0 % |
| `range_km` | 2000 | 0 % |
| `endurance_min` |  | 0 % |
| `spec_source` | regex | 1 % |
| `spec_confidence` | 0.4 | 1 % |
| `blades_primary` | 2 | 1 % |
| `blades_all` | 2 (Lift); 4 | 1 % |
| `blades_min` | 2 | 1 % |
| `blades_max` | 4 | 1 % |
| `blades_distinct` | 0 | 100 % |
| `blade_count_source` | regex | 1 % |
| `blade_count_confidence` | 0.65 | 1 % |
| `scope` | Architectural Subsystem Enabler | 100 % |
| `scope_source` | sbert | 100 % |
| `scope_confidence` | 0.6524 | 100 % |
| `innovation_field` | Mechanical/Kinematic | 100 % |
| `innovation_field_source` | sbert | 100 % |
| `innovation_field_confidence` | 0.6432 | 100 % |
| `architecture_primary` | CVT | 100 % |
| `architecture_primary_label` | Combined (fixed lift + tilting cruise) | 100 % |
| `architecture_all` | Combined (fixed lift + tilting cruise); Tilt-Wing | 100 % |
| `architecture_count` | 2 | 100 % |
| `architecture_pure` | False | 100 % |
| `architecture_source` | sbert | 100 % |
| `architecture_confidence` | 0.6715 | 100 % |
| `specificity` | ArchitectureGeneric | 100 % |
| `specificity_confidence` | 0.69 | 100 % |
| `specificity_score` | 0 | 100 % |
| `specificity_reason` | subsystem-enabler scope (-2); 10/20 figures show a complete aircraft … | 100 % |
| `aircraft_link` | CompanyAttributed | 23 % |
| `generic_language_density` | 2.116 | 100 % |
| `generic_language_level` | medium | 100 % |
| `figures_total` | 20 | 100 % |
| `figures_whole_aircraft` | 10 | 100 % |
| `figures_subsystem` | 7 | 100 % |
| `figures_detail` | 1 | 100 % |
| `figures_diagram` | 2 | 100 % |
| `figures_other` | 0 | 100 % |
| `whole_aircraft_share` | 0.5 | 76 % |
| `legal_stage` | Granted | 100 % |
| `legal_stage_source` | legal_status | 100 % |
| `legal_stage_confidence` | 0.95 | 100 % |
| `kind_code` | A1 | 99 % |
| `legal_status_raw` | ACTIVE - GRANTED | 100 % |
| `right_active` | True | 100 % |
| `forward_citations` | 28 | 100 % |
| `backward_citations` | 28 | 100 % |
| `forward_citations_per_year` | 4.667 | 100 % |
| `forward_citations_in_corpus` | 4 | 100 % |
| `backward_citations_in_corpus` | 11 | 100 % |
| `self_citations_in_corpus` | 0 | 100 % |
| `in_corpus_forward_share` | 0.143 | 76 % |
| `years_since_publication` | 6 | 100 % |
| `grant_lag_years` |  | 0 % |
| `priority_year` | 2017 | 100 % |
| `record_type` | Application | 100 % |
| `snapshot_date` | 2026-06-08 | 100 % |
| `family_id` | 65809451 | 100 % |
| `family_size` | 92 | 100 % |
| `claim_count` | 21 | 100 % |
| `figure_count` |  | 0 % |
| `forward_citation_percentile` | 0.7761 | 100 % |
| `impact_tier` | Medium | 100 % |
| `maturity_tier` | Established | 100 % |
| `powertrain_review` | engine_generator | 6 % |

#### `32_master_labels.xlsx` (5.1 MB)

Every label of the dataset in the long format the wizard reads and saves: patent, section, sub-dimension, field, value, source and image path. The `Source` column says whether a value was typed by the author (`human`) or taken from the PatSeer record (`patseer`). It is the source of files 33, 41, 42 and 43.

**One row per:** field of a patent, figure or aircraft

**Depends on:** file 30, file 31, `05_images`

Sheet “Review”, 129 521 rows · 7 columns

| column | example | filled |
|---|---|---|
| `Patent_ID` | US2021331794A1 | 100 % |
| `Section` | T1 | 100 % |
| `Sub_Dimension` | T1 — Approval Status | 100 % |
| `Field` | isApproved | 100 % |
| `Value` | True | 98 % |
| `Source` | patseer | 38 % |
| `Image_Path` | 05_images/crops/Batch_01/US2021331794A1_78221758/US20210331794A1_D000… | 27 % |

#### `33_patents.csv` (237.2 KB)

The patent-level labels of file 32 as a table: the author's verdict (approved, reason, duplicate of what, aircraft name) and the final decisions on electric, take-off and UAV.

**One row per:** patent family

**Depends on:** file 31, file 32

1 639 rows · 26 columns

| column | example | filled |
|---|---|---|
| **derived** | | |
| `patent_id` | US2021331794A1 | 100 % |
| `company` | Aerhart | 100 % |
| `aircraft_name` | US2021331794A1_ad1 | 100 % |
| `is_approved` | True | 100 % |
| `reason` | Similar: UAV | 47 % |
| `is_representative` | True | 100 % |
| `similar_tag` | UAVSimilar | 14 % |
| **G1** | | |
| `edgeTags` | UAVSimilar | 9 % |
| `topType` | TP | 42 % |
| **derived** | | |
| `n_approved` | 1 | 100 % |
| `same_aircraft_as` | US2021331794A1_ad1 | 26 % |
| `ad` | 1 | 100 % |
| `batch` | Batch_01 | 100 % |
| **T1** | | |
| `assignee` | AERHART LLC (US) | 68 % |
| `pub_year` | 2021 | 68 % |
| **derived** | | |
| `dup_type` | 2 | 28 % |
| `dup_type_name` | D2 | 28 % |
| `dup_of` | US2021331794A1 | 28 % |
| `dup_root` | US2021331794A1 | 28 % |
| `dup_of_missing` | False | 100 % |
| `uav_final` | No | 10 % |
| `uav_uncertain` |  | 0 % |
| `is_electric_final` | Yes | 68 % |
| `powertrain_review` | engine_generator | 6 % |
| `takeoff_final` | VTOL | 68 % |
| `takeoff_uncertain` |  | 0 % |

#### `34_codebook.md` (28.5 KB)

The rules the author followed to label, written as a codebook: the six stages (T1, T2, G1, M1, M2, M3), the five principles, the rules of the procedure (order of patents, duplicates, main figure, what is judged in cruise), every dimension with its options and the twelve locks. Every value in file 32 comes from these options.

**One row per:** rule

### `04_aircraft/`



#### `41_figures.csv` (1.2 MB)

The figure-level labels of file 32 (`T2`) as a table: state, view, parts, aircraft. The image files are linked in `index.csv`.

**One row per:** assessed figure

**Depends on:** file 32, `05_images`

5 815 rows · 26 columns

| column | example | filled |
|---|---|---|
| **derived** | | |
| `aircraft_id` | AT503689A1_ad1 | 100 % |
| `patent_id` | AT503689A1 | 100 % |
| `ad` | 1 | 100 % |
| `batch` | Batch_02 | 100 % |
| `company` | Individual Inventor | 100 % |
| `fig_key` | 2 | 98 % |
| `block` | Image: AT503689A1_fig_01_crop_0_F2.png | 100 % |
| `image_file` | AT503689A1_fig_01_crop_0_F2.png | 100 % |
| `status` | approved | 100 % |
| `arch` | 1 | 33 % |
| `is_main` | False | 33 % |
| `per` | Side | 33 % |
| `acSty` | Line Drawing | 33 % |
| `acCol` | B/W (Monochrome) | 33 % |
| `bgSty` | Solid Fill | 33 % |
| `bgCol` | White | 33 % |
| `parts` | Whole Vehicle Layout | 33 % |
| `qualityFlag` | clean | 33 % |
| `acState` | Hover | 33 % |
| `stateNote` | not invariant | 0 % |
| `hasLegends` | False | 33 % |
| `dupOf` | USD1017462S FIG. 2 | 2 % |
| `comment` | parts: flow deflector | 0 % |
| `fig_tags` | Image label is not correspponding | 0 % |
| `rotation_deg` | 0 | 33 % |
| `is_primary` | True | 100 % |

#### `42_aircraft.csv` (1.3 MB)

The aircraft-level labels of file 32 (G1, M1, M2, M3) as a table, with the domain answers. Approved patents only.

**One row per:** aircraft (patent variant)

**Depends on:** file 32, file 31 (electric, take-off, UAV, powertrain and name columns), file 41, `05_images` (`main_figure`)

1 219 rows · 405 columns

| column | example | filled |
|---|---|---|
| **derived** | | |
| `aircraft_id` | US2021331794A1_ad1 | 100 % |
| `patent_id` | US2021331794A1 | 100 % |
| `ad` | 1 | 100 % |
| `n_variants` | 1 | 100 % |
| `batch` | Batch_01 | 100 % |
| `company` | Aerhart | 100 % |
| `aircraft_name` | US2021331794A1_ad1 | 100 % |
| `name_is_real` | False | 100 % |
| `variant` | 1 | 100 % |
| `variant_id` | US2021331794A1 | 100 % |
| **T1** | | |
| `assignee` | AERHART LLC (US) | 100 % |
| `title` | Aeronautical Apparatus | 100 % |
| `app_year` | 2021 | 100 % |
| `pub_year` | 2021 | 100 % |
| `pdf_link` | https://api.patseer.com/data/pdf/IBa9A%24%24%24okAbue5Cn7xXnRnx2ZhDjB… | 98 % |
| **derived** | | |
| `is_approved` | True | 100 % |
| `reason` |  | 0 % |
| `reason_source` |  | 0 % |
| `sub_reason` |  | 0 % |
| `reason_human` |  | 0 % |
| `reason_sbert` |  | 0 % |
| `reason_note` |  | 0 % |
| `is_duplicate` | False | 100 % |
| `dup_type` | 2 | 38 % |
| `dup_type_name` | D2 | 38 % |
| `dup_of` | US2021331794A1 | 38 % |
| `dup_root` | US2021331794A1 | 38 % |
| `is_primary` | True | 100 % |
| `same_aircraft_as` | US2021331794A1_ad1 | 35 % |
| `points_to_ad` | 1 | 35 % |
| `labels_inherited_from` | US2021331794A1 | 35 % |
| `dup_of_missing` | False | 100 % |
| `n_figures` | 13 | 100 % |
| `n_approved` | 1 | 100 % |
| `n_approved_this_variant` | 1 | 100 % |
| `n_fig_placeholders` | 3 | 100 % |
| `main_figure` | 05_images/crops/Batch_01/US2021331794A1_78221758/US20210331794A1_D000… | 100 % |
| `img_not_reflect` | False | 100 % |
| **META** | | |
| `t1_humanUncertain` | False | 98 % |
| `t1_uncertainNote` | Some fields may be unanswered cause there is only one image usable | 0 % |
| `t1_quickOverride` | False | 98 % |
| `t1_quickNote` | Aircraft supported by other UAVs... Not to be used  | 0 % |
| **G1** | | |
| `topType` | TP | 65 % |
| `edgeTags` | UAVSimilar | 14 % |
| `uav_final` | No | 16 % |
| `uav_uncertain` |  | 0 % |
| `is_electric_final` | Yes | 100 % |
| `electric_uncertain` | True | 0 % |
| `electric_similar_final` | ElectricSimilar | 8 % |
| `powertrain_review` | engine_generator | 10 % |
| `takeoff_final` | VTOL | 100 % |
| `takeoff_uncertain` |  | 0 % |
| `identity_from` | US2021331794A1 | 100 % |
| `arch_gt` | TP | 65 % |
| `arch_gt_provenance` | confirmed | 65 % |
| `arch_gt_visible` | yes | 65 % |
| `g1_humanUncertain` | False | 65 % |
| `g1_uncertainNote` | not a common  multicopter | 5 % |
| `g1_quickOverride` | False | 65 % |
| `g1_quickNote` | Convertiplane | 0 % |
| **derived** | | |
| `overrides` | M2 | 1 % |
| **M1** | | |
| `fusShape` | Circular | 63 % |
| `fusShapeOtherNote` | unknow, but seems like a large sqared fuselage that converges to a no… | 1 % |
| `fusKin` | Fixed | 63 % |
| `gearArch` | Wheeled Gear | 63 % |
| `latSym` | True | 65 % |
| `dinoUnderstanding` | Hard | 65 % |
| `boomsPresent` | False | 65 % |
| `boom1_count` | 1 | 30 % |
| `boom1_attach` | Fuselage | 29 % |
| `boom1_attachOth` | connected to the structural booms | 0 % |
| `boom1_wingRel` | Bridge | 19 % |
| `boom1_wingRelOth` | at the tipp of the wing, paralell to it | 1 % |
| `boom1_wingIdx` | Multi | 6 % |
| `boom1_span` | MidSpan | 19 % |
| `boom1_long` | Fore | 11 % |
| `boom1_longOth` | in the  middle of the fuselage | 0 % |
| `boom1_orient` | Long | 30 % |
| `boom1_orientOth` | CONNECTED TO THE BOTTOM OF THE FUSELAGE IN A SQUARE SHAPE HOLDS 4 PRO… | 1 % |
| `boom1_sym` | True | 30 % |
| `boom1_circSym` | False | 30 % |
| `boom1_hasProps` | True | 29 % |
| `boom1_tilts` | True | 28 % |
| `boom1_retracts` | False | 17 % |
| `boom1_onFixedPart` | True | 0 % |
| `boom2_count` | 1 | 15 % |
| `boom2_attach` | Fuselage | 15 % |
| `boom2_attachOth` | connnects fuselage ot the booms that have propellers | 0 % |
| `boom2_wingRel` | Aft | 11 % |
| `boom2_wingIdx` | W1 | 2 % |
| `boom2_span` | MidSpan | 11 % |
| `boom2_long` | Aft | 5 % |
| `boom2_orient` | Long | 15 % |
| `boom2_orientOth` | circular, holded by the 3 booms of group one | 0 % |
| `boom2_sym` | True | 15 % |
| `boom2_circSym` | False | 15 % |
| `boom2_hasProps` | True | 15 % |
| `boom2_tilts` | True | 14 % |
| `boom2_retracts` | False | 9 % |
| `boom2_onFixedPart` | True | 0 % |
| `boom3_count` | 1 | 4 % |
| `boom3_attach` | Fuselage | 4 % |
| `boom3_attachOth` | to the boom group 2 | 0 % |
| `boom3_wingRel` | Fore | 3 % |
| `boom3_wingIdx` | W2 | 1 % |
| `boom3_span` | MidSpan | 3 % |
| `boom3_long` | Mid | 1 % |
| `boom3_orient` | Lat | 4 % |
| `boom3_sym` | True | 4 % |
| `boom3_circSym` | False | 4 % |
| `boom3_hasProps` | True | 4 % |
| `boom3_tilts` | True | 4 % |
| `boom3_retracts` | False | 2 % |
| `boom4_count` | 1 | 1 % |
| `boom4_attach` | Wings | 1 % |
| `boom4_attachOth` | to the longitudinal booms | 0 % |
| `boom4_wingRel` | Aft | 1 % |
| `boom4_wingIdx` | W2 | 0 % |
| `boom4_span` | MidSpan | 1 % |
| `boom4_long` | Aft | 0 % |
| `boom4_orient` | Long | 1 % |
| `boom4_sym` | True | 1 % |
| `boom4_circSym` | False | 1 % |
| `boom4_hasProps` | True | 1 % |
| `boom4_tilts` | False | 1 % |
| `boom4_retracts` | False | 1 % |
| `boom5_count` | 1 | 0 % |
| `boom5_attach` | Wings | 0 % |
| `boom5_wingRel` | Straddle | 0 % |
| `boom5_wingIdx` | W1 | 0 % |
| `boom5_span` | Outboard | 0 % |
| `boom5_orient` | Long | 0 % |
| `boom5_sym` | True | 0 % |
| `boom5_circSym` | False | 0 % |
| `boom5_hasProps` | True | 0 % |
| `boom5_tilts` | True | 0 % |
| `boom5_retracts` | False | 0 % |
| `boom6_count` | 1 | 0 % |
| `boom6_attach` | Wings | 0 % |
| `boom6_wingRel` | Aft | 0 % |
| `boom6_wingIdx` | W1 | 0 % |
| `boom6_span` | MidSpan | 0 % |
| `boom6_orient` | Long | 0 % |
| `boom6_sym` | True | 0 % |
| `boom6_circSym` | False | 0 % |
| `boom6_hasProps` | True | 0 % |
| `boom6_tilts` | False | 0 % |
| `boom6_retracts` | False | 0 % |
| `wingNotes` | Wings in X form | 2 % |
| `boomNotes` | booms in x form mounted on top of the cabin | 2 % |
| `fusNotes` | 2 fuselages | 1 % |
| `empNotes` | on both wingtip booms | 4 % |
| `gearNotes` | retractable | 0 % |
| `m1_humanUncertain` | False | 65 % |
| `m1_uncertainNote` | wingtip rotates witht the propeller | 0 % |
| `m1_quickOverride` | False | 65 % |
| **M2** | | |
| `wingConf` | W | 57 % |
| `wingConfOtherNote` | wings in x shape | 4 % |
| `wCount` | 2 | 65 % |
| `empType` | VertFin | 63 % |
| `empTypeOtherNote` | INVERTED CONVENTIONAL | 1 % |
| `empTilts` | False | 65 % |
| `wing1_role` | Main | 60 % |
| `wing1_tilt` | Fixed | 55 % |
| `wing1_posV` | High | 55 % |
| `wing1_posL` | Fwd | 55 % |
| `wing1_plan` | Str | 57 % |
| `wing1_plan_otherNote` | Complex | 2 % |
| `wing1_tipJoin` | False | 31 % |
| `wing2_role` | Tandem | 19 % |
| `wing2_role_otherNote` | on top of the main aircraft, much bigger than the main one | 0 % |
| `wing2_tilt` | Fixed | 19 % |
| `wing2_posV` | High | 19 % |
| `wing2_posL` | Aft | 19 % |
| `wing2_plan` | Str | 19 % |
| `wing2_plan_otherNote` | Complex | 1 % |
| `wing2_tipJoin` | False | 11 % |
| `wing3_role` | Aft | 2 % |
| `wing3_tilt` | Fixed | 2 % |
| `wing3_posV` | High | 2 % |
| `wing3_posL` | Aft | 2 % |
| `wing3_plan` | Str | 2 % |
| `wing3_plan_otherNote` | it serves as rotor for hover | 0 % |
| `wing3_tipJoin` | True | 1 % |
| `m2_humanUncertain` | False | 65 % |
| `m2_uncertainNote` | aft wing can seem bigger, either way the front wing was chosen as the… | 1 % |
| `m2_quickOverride` | False | 65 % |
| `m2_quickNote` | stoped rotor wing | 0 % |
| **derived** | | |
| `propulsor_units` | 4 | 63 % |
| `propulsor_units_note` | HB: the codebook excludes hoverbikes and PFVs from propulsor counts | 3 % |
| **M3** | | |
| `fuselage_count` | 0 | 65 % |
| `fuselage_sym` | False | 65 % |
| `fuselage_ntypes` | 1 | 65 % |
| `fuselage_zone` | Aft | 18 % |
| `fuselage_quickOverride` | False | 65 % |
| `fuselage_quickCount` | 2 | 0 % |
| `fuselage_notes` | non-visible on the image, may abnother duplicate image show it | 1 % |
| `fuselage_chord` | Back | 18 % |
| `fuselage_orient` | Horizontal | 18 % |
| `fuselage_bmech` | Open | 18 % |
| `fuselage_rmech` | Fixed | 18 % |
| `fuselage_propKin` | Fixed | 18 % |
| `fuselage_ctrlOnly` | False | 6 % |
| `fuselage_t1_count` | 1 | 6 % |
| `fuselage_t1_chord` | Front | 6 % |
| `fuselage_t1_orient` | Vertical | 6 % |
| `fuselage_t1_bmech` | Open | 6 % |
| `fuselage_t1_rmech` | Fixed | 6 % |
| `fuselage_t1_propKin` | Fixed | 6 % |
| `fuselage_t1_ctrlOnly` | False | 4 % |
| `fuselage_t1_zone` | FusFront | 6 % |
| `fuselage_t2_count` | 1 | 6 % |
| `fuselage_t2_chord` | Front | 6 % |
| `fuselage_t2_orient` | Vertical | 6 % |
| `fuselage_t2_bmech` | Open | 6 % |
| `fuselage_t2_rmech` | Fixed | 6 % |
| `fuselage_t2_propKin` | Fixed | 6 % |
| `fuselage_t2_ctrlOnly` | False | 4 % |
| `fuselage_t2_zone` | FusRear | 6 % |
| `fuselage_t3_count` | 3 | 0 % |
| `fuselage_t3_chord` | Front | 0 % |
| `fuselage_t3_orient` | Horizontal | 0 % |
| `fuselage_t3_bmech` | Ducted | 0 % |
| `fuselage_t3_rmech` | Fixed | 0 % |
| `fuselage_t3_propKin` | Fixed | 0 % |
| `fuselage_t3_ctrlOnly` | False | 0 % |
| `fuselage_t3_zone` | Aft | 0 % |
| **derived** | | |
| `wing_thrust_carrier` | wing | 58 % |
| `wing_borne_units` | 4 | 54 % |
| `wing_borne_units_note` | wingless | 12 % |
| `wing_boom_candidate` | False | 58 % |
| **M3** | | |
| `wing1_count` | 2 | 55 % |
| `wing1_sym` | True | 55 % |
| `wing1_ntypes` | 1 | 55 % |
| `wing1_zoneChord` | LE | 30 % |
| `wing1_zoneSpan` | Wingtip | 30 % |
| `wing1_quickOverride` | False | 55 % |
| `wing1_quickCount` | 2 | 0 % |
| `wing1_notes` | 2 propellers stacked vertically (one over  and the other under the wi… | 1 % |
| `wing1_chord` | Front | 30 % |
| `wing1_orient` | Mixed | 30 % |
| `wing1_bmech` | Open | 30 % |
| `wing1_rmech` | Fixed | 30 % |
| `wing1_propKin` | Tilt | 30 % |
| `wing1_propKinOth` | the propeller inside the "nacelle" roatets to go from hover to cruise | 0 % |
| `wing1_ctrlOnly` | False | 11 % |
| `wing1_t1_count` | 8 | 3 % |
| `wing1_t1_chord` | Front | 3 % |
| `wing1_t1_orient` | Horizontal | 3 % |
| `wing1_t1_bmech` | Open | 3 % |
| `wing1_t1_rmech` | Fixed | 3 % |
| `wing1_t1_propKin` | Fixed | 3 % |
| `wing1_t1_propKinOth` | THIS SECTIO OF THE WING TILTS  | 0 % |
| `wing1_t1_ctrlOnly` | False | 1 % |
| `wing1_t1_zoneChord` | LE | 3 % |
| `wing1_t1_zoneSpan` | FullSpan | 3 % |
| `wing1_t2_count` | 8 | 3 % |
| `wing1_t2_chord` | Front | 3 % |
| `wing1_t2_orient` | Vertical | 3 % |
| `wing1_t2_bmech` | Open | 3 % |
| `wing1_t2_rmech` | Fixed | 3 % |
| `wing1_t2_propKin` | Fixed | 3 % |
| `wing1_t2_ctrlOnly` | False | 1 % |
| `wing1_t2_zoneChord` | Above | 3 % |
| `wing1_t2_zoneSpan` | FullSpan | 3 % |
| `wing1_t3_count` | 2 | 0 % |
| `wing1_t3_chord` | Front | 0 % |
| `wing1_t3_orient` | Horizontal | 0 % |
| `wing1_t3_bmech` | Ducted | 0 % |
| `wing1_t3_rmech` | Fixed | 0 % |
| `wing1_t3_propKin` | Tilt | 0 % |
| `wing1_t3_ctrlOnly` | False | 0 % |
| `wing1_t3_zoneChord` | TE | 0 % |
| `wing1_t3_zoneSpan` | MidSpan | 0 % |
| `wing2_count` | 2 | 19 % |
| `wing2_sym` | True | 19 % |
| `wing2_ntypes` | 1 | 19 % |
| `wing2_zoneChord` | LE | 10 % |
| `wing2_zoneSpan` | Wingtip | 10 % |
| `wing2_quickOverride` | False | 19 % |
| `wing2_quickCount` | 1 | 0 % |
| `wing2_notes` | Each "propulsor unit", and there are 4, has 4 propellers "inside" | 0 % |
| `wing2_chord` | Front | 10 % |
| `wing2_orient` | Mixed | 10 % |
| `wing2_bmech` | Open | 10 % |
| `wing2_rmech` | Fixed | 10 % |
| `wing2_propKin` | Tilt | 10 % |
| `wing2_propKinOth` | the propeller inside the "nacelle" roatets to go from hover to cruise | 0 % |
| `wing2_ctrlOnly` | False | 4 % |
| `wing2_t1_count` | 2 | 0 % |
| `wing2_t1_chord` | Front | 0 % |
| `wing2_t1_orient` | Mixed | 0 % |
| `wing2_t1_bmech` | Open | 0 % |
| `wing2_t1_rmech` | Fixed | 0 % |
| `wing2_t1_propKin` | Fixed | 0 % |
| `wing2_t1_ctrlOnly` | False | 0 % |
| `wing2_t1_zoneChord` | LE | 0 % |
| `wing2_t1_zoneSpan` | Inboard | 0 % |
| `wing2_t2_count` | 2 | 0 % |
| `wing2_t2_chord` | Front | 0 % |
| `wing2_t2_orient` | Mixed | 0 % |
| `wing2_t2_bmech` | Open | 0 % |
| `wing2_t2_rmech` | Fixed | 0 % |
| `wing2_t2_propKin` | Fixed | 0 % |
| `wing2_t2_ctrlOnly` | False | 0 % |
| `wing2_t2_zoneChord` | LE | 0 % |
| `wing2_t2_zoneSpan` | Wingtip | 0 % |
| `wing3_count` | 0 | 2 % |
| `wing3_sym` | True | 2 % |
| `wing3_ntypes` | 1 | 2 % |
| `wing3_zoneChord` | LE | 1 % |
| `wing3_zoneSpan` | Wingtip | 1 % |
| `wing3_quickOverride` | False | 2 % |
| `wing3_quickCount` | 1 | 0 % |
| `wing3_notes` | it is its own propeller that stops in cruise mode | 0 % |
| `wing3_chord` | Front | 1 % |
| `wing3_orient` | Mixed | 1 % |
| `wing3_bmech` | Open | 1 % |
| `wing3_rmech` | Fixed | 1 % |
| `wing3_propKin` | Tilt | 1 % |
| `wing3_ctrlOnly` | False | 0 % |
| `emp_count` | 0 | 45 % |
| `emp_sym` | False | 45 % |
| `emp_ntypes` | 1 | 45 % |
| `emp_zone` | Tip | 10 % |
| `emp_quickOverride` | False | 45 % |
| `emp_notes` | diectional stabilizer propeller | 1 % |
| `emp_chord` | Back | 10 % |
| `emp_orient` | Horizontal | 10 % |
| `emp_bmech` | Ducted | 10 % |
| `emp_rmech` | Fixed | 10 % |
| `emp_propKin` | Fixed | 10 % |
| `emp_ctrlOnly` | True | 4 % |
| `emp_t1_count` | 2 | 0 % |
| `emp_t1_chord` | Front | 0 % |
| `emp_t1_orient` | Vertical | 0 % |
| `emp_t1_bmech` | Ducted | 0 % |
| `emp_t1_rmech` | Fixed | 0 % |
| `emp_t1_propKin` | Fixed | 0 % |
| `emp_t1_zone` | StackH | 0 % |
| `emp_t2_count` | 1 | 0 % |
| `emp_t2_chord` | Back | 0 % |
| `emp_t2_orient` | Horizontal | 0 % |
| `emp_t2_bmech` | Open | 0 % |
| `emp_t2_rmech` | Fixed | 0 % |
| `emp_t2_propKin` | Fixed | 0 % |
| `emp_t2_zone` | Tip | 0 % |
| **derived** | | |
| `boom_thrust_state` | none | 65 % |
| **M3** | | |
| `boom_count` | 0 | 65 % |
| `boom_sym` | True | 65 % |
| `boom_ntypes` | 1 | 65 % |
| `boom_quickOverride` | False | 65 % |
| `boom_quickCount` | 10 | 0 % |
| `boom_notes` | squared shape, one in eahc corner, having both the aing and ht efusel… | 1 % |
| `boom_chord` | Front | 12 % |
| `boom_orient` | Mixed | 12 % |
| `boom_bmech` | Open | 12 % |
| `boom_rmech` | Fixed | 12 % |
| `boom_propKin` | Fixed | 12 % |
| `boom_ctrlOnly` | False | 5 % |
| `boom_t1_count` | 2 | 15 % |
| `boom_t1_chord` | Front | 15 % |
| `boom_t1_orient` | Mixed | 15 % |
| `boom_t1_bmech` | Open | 15 % |
| `boom_t1_rmech` | Fixed | 15 % |
| `boom_t1_propKin` | Fixed | 15 % |
| `boom_t1_ctrlOnly` | False | 6 % |
| `boom_t2_count` | 2 | 15 % |
| `boom_t2_chord` | Front | 15 % |
| `boom_t2_orient` | Mixed | 15 % |
| `boom_t2_bmech` | Open | 15 % |
| `boom_t2_rmech` | Fixed | 15 % |
| `boom_t2_propKin` | Fixed | 15 % |
| `boom_t2_ctrlOnly` | False | 6 % |
| `boom_t3_count` | 2 | 4 % |
| `boom_t3_chord` | Front | 4 % |
| `boom_t3_orient` | Mixed | 4 % |
| `boom_t3_bmech` | Open | 4 % |
| `boom_t3_rmech` | Fixed | 4 % |
| `boom_t3_propKin` | Fixed | 4 % |
| `boom_t3_ctrlOnly` | False | 2 % |
| `boom_t4_count` | 2 | 2 % |
| `boom_t4_chord` | Front | 2 % |
| `boom_t4_orient` | Vertical | 2 % |
| `boom_t4_bmech` | Ducted | 2 % |
| `boom_t4_rmech` | Fixed | 2 % |
| `boom_t4_propKin` | Fixed | 2 % |
| `boom_t4_ctrlOnly` | False | 1 % |
| `boom_t5_count` | 2 | 0 % |
| `boom_t5_chord` | Front | 0 % |
| `boom_t5_orient` | Mixed | 0 % |
| `boom_t5_bmech` | Open | 0 % |
| `boom_t5_rmech` | Fixed | 0 % |
| `boom_t5_propKin` | Fixed | 0 % |
| `boom_t5_ctrlOnly` | False | 0 % |
| `boom_t6_count` | 2 | 0 % |
| `boom_t6_chord` | Front | 0 % |
| `boom_t6_orient` | Vertical | 0 % |
| `boom_t6_bmech` | Open | 0 % |
| `boom_t6_rmech` | Fixed | 0 % |
| `boom_t6_propKin` | Fixed | 0 % |
| `boom_t6_ctrlOnly` | False | 0 % |
| `m3_humanUncertain` | False | 65 % |
| `m3_uncertainNote` | tehre is no image showing the rotors turned, but by seeing the other … | 0 % |
| `is_design` | True | 100 % |

#### `43_architecture_image_and_text.csv` (64.0 KB)

The architecture class of each primary aircraft in two readings: `architecture_from_image` (what the author labelled from the main figure in the wizard) and `architecture_from_text` (what the patent text states, checked by the author). `visible_in_figures` says whether that architecture can be seen in the figures, and `note` marks the uncertain cases. The analysis uses these classes as the reference to evaluate the image models.

**One row per:** primary aircraft

**Depends on:** file 42 (columns `topType`, `arch_gt`, `arch_gt_visible`, `g1_humanUncertain`)

797 rows · 8 columns

| column | example | filled |
|---|---|---|
| **derived** | | |
| `aircraft_id` | US2021331794A1_ad1 | 100 % |
| `patent_id` | US2021331794A1 | 100 % |
| `company` | Aerhart | 100 % |
| `aircraft_name` | US2021331794A1_ad1 | 100 % |
| `architecture_from_image` | TP | 100 % |
| `architecture_from_text` | TP | 100 % |
| `visible_in_figures` | yes | 100 % |
| `note` | image label marked uncertain in the wizard | 8 % |

#### `44_trl.csv` (208.5 KB)

The technology readiness level (TRL) of each aircraft with everything behind it. `trl` is the final value: the script reading of the evtol.news directory page (`directory_page`, `directory_sentence`, `script_trl`), replaced by `author_trl` where the author reviewed it (`trl_source` says which). The `evidence_*` columns hold a second TRL from web sources for the programmes with public evidence, with its basis, a confidence (`high`, `medium`, `default`), the quoted sentence and the source. The `programme_status` and `company_status` columns say whether the programme and the company are active or ended, with the date and the source. The scale of the levels is in the README of `04_aircraft`.

**One row per:** aircraft

**Depends on:** file 42, `06_external/61_evtol_news_directory` (pages and patent links) and the web pages cited in the source columns

798 rows · 29 columns

| column | example | filled |
|---|---|---|
| **derived** | | |
| `aircraft_id` | US2021331794A1_ad1 | 100 % |
| `patent_id` | US2021331794A1 | 100 % |
| `aircraft_name` | US2021331794A1_ad1 | 100 % |
| `company` | Aerhart | 100 % |
| `directory_page` | airbus-helicopters | 10 % |
| `directory_sentence` | The vehicle is designed to fly autonomously. | 10 % |
| `script_trl` | 2 | 100 % |
| `author_trl` | 6 | 6 % |
| `trl` | 2 | 100 % |
| `trl_source` | script | 100 % |
| `evidence_trl` | 2 | 100 % |
| `evidence_basis` | patent only | 100 % |
| `evidence_confidence` | default | 100 % |
| `evidence_quote` | (no public evidence of hardware found; not linked to evtol.news) | 100 % |
| `evidence_source` | evtol.news/airbus-helicopters / evtol.news/airbus-helicopters-cityair… | 13 % |
| `programme_trl` | 2 | 100 % |
| `arch_match` | yes | 13 % |
| `public_arch` | Vectored thrust (S4, tilt rotor) | 1 % |
| `evidence_note` | no untethered forward or wingborne flight stated; page cites a 2025 a… | 8 % |
| `programme_status` | not tracked | 100 % |
| `status_since` | 2025-01 | 14 % |
| `status_confidence` | high | 13 % |
| `status_evidence` | Airbus to 'pause' CityAirbus NextGen development (Vertical Magazine, … | 15 % |
| `status_source` | evtol.news/airbus-helicopters-cityairbus-nextgen-prototype | 15 % |
| `status_note` | the flight test campaign continued through March 2025 | 6 % |
| `company_status` | paused | 4 % |
| `company_status_since` | 2025-09 | 4 % |
| `company_status_evidence` | Hyundai Pausing Work on Supernal Air Taxi Program | 4 % |
| `company_status_source` | https://www.flyingmag.com/hyundai-supernal-electric-air-taxi-pause/ | 4 % |

#### `45_designs.csv` (58.4 KB)

The 619 analysed designs. Which aircraft are designs, and their architecture and company, come from the labels in file 32 (through file 42, column `is_design`). The final TRL and its source come from file 44. Priority year and firm are added from the patent records.

**One row per:** design

**Depends on:** file 42 (design ids, `architecture`, `company`, `is_design`), file 44 (`final_trl`, `trl_source`), file 31 (`priority_year`, `firm`)

619 rows · 9 columns

| column | example | filled |
|---|---|---|
| **derived** | | |
| `aircraft_id` | US2021331794A1_ad1 | 100 % |
| `patent_id` | US2021331794A1 | 100 % |
| `aircraft_name` | US2021331794A1_ad1 | 100 % |
| `company` | Aerhart | 100 % |
| `firm` | Aerhart | 71 % |
| `architecture` | TP | 100 % |
| `priority_year` | 2018 | 100 % |
| `final_trl` | 2 | 100 % |
| `trl_source` | script | 100 % |

### `05_images/` (29 623 files, 2.4 GB)



- `approved`: 1 909 files
- `crops`: 12 262 files
- `raw_pages`: 15 452 files

### `06_external/`



#### `06_external/61_evtol_news_directory/`



##### `directory_accuracy.csv` (1.2 KB)

How often the script rules agree with the author on those pages (domain flag by group and weighted by group size, development year, TRL on the 46 reviewed designs, and the company map on the 24 companies of the current index), with the Wilson 95 % interval.

**One row per:** rule and check

**Depends on:** `directory_rule_vs_author.csv`, file 44, `aam_index_company_map.csv`

9 rows · 7 columns

| column | example | filled |
|---|---|---|
| `input` | Domain flag: pages kept in the domain | 100 % |
| `method` | script rules | 100 % |
| `agree` | 77 | 89 % |
| `of_n` | 88 | 100 % |
| `share_pct` | 87.5 | 100 % |
| `interval_95_pct` | 79.0-92.9 | 89 % |
| `what_it_measures` | the published flag against the author's answer on the reviewed pages | 100 % |

##### `directory_aircraft.csv` (1.3 MB)

The evtol.news directory, one row per aircraft page: the page data (title, company, status, specifications), the domain flags (`domain_*`, with `domain_in_domain` the decision), the development year (`year_script`, the author's `year_author` where reviewed, `year_final`) and the TRL sentences the scripts found (`trl_script`, `trl7`).

**One row per:** directory page

**Depends on:** the public pages of evtol.news, `directory_year_sentences.csv`, `directory_patent_links.csv` (column `domain_patented`) and the author's rulings on single pages (domain, year)

1 229 rows · 49 columns

| column | example | filled |
|---|---|---|
| `slug_key` | 3d-molier-cargo-quadrocopter-drone-concept-design | 100 % |
| `slug` | 3d-molier-cargo-quadrocopter-drone-concept-design | 100 % |
| `url` | https://evtol.news/3d-molier-cargo-quadrocopter-drone-concept-design | 100 % |
| `list_name` | 3D Molier Cargo Quadrocopter Drone | 100 % |
| `list_status` | concept design | 63 % |
| `evtol_class` | WM | 100 % |
| `list_pos` | 0 | 100 % |
| **T1** | | |
| `title` | 3D Molier Cargo Quadrocopter Drone (concept design) | 100 % |
| `model` | Cargo Quadrocopter Drone | 99 % |
| `status` | concept design | 63 % |
| **derived** | | |
| `company` | 3D Molier | 99 % |
| `location` | Panama, Republic of Panama | 98 % |
| `website` | www.3dsmolier.com | 92 % |
| `spec_aircraft_type` | Hybrid-electric or electric heavy-lift VTOL intermodal cargo concept … | 90 % |
| `spec_piloting` | Autonomous or remote | 83 % |
| `spec_capacity` | Intermodal cargo containers | 70 % |
| `spec_cruise_speed` | 124 mph (200 km/h, 110 kt) | 62 % |
| `spec_range` | +200 km (+125 miles) | 45 % |
| `spec_flight_time` | Unknown | 29 % |
| `spec_propellers` | 8 propellers | 81 % |
| `spec_electric_motors` | 8 electric motors | 83 % |
| `spec_power_source` | Hybrid-electric or batteries | 83 % |
| `spec_fuselage` | Carbon fiber composite | 77 % |
| `spec_wings` | 1 high long main wing | 39 % |
| `spec_windows` | The entire nose of the aircraft is clear allowing forward, left, righ… | 45 % |
| `spec_landing_gear` | Lands on the bottom of its fuselage | 89 % |
| `spec_safety_features` | Distributed Electric Propulsion (DEP), provides safety through redund… | 82 % |
| `spec_tail` | 1 horizontal stabilizer | 32 % |
| `n_images` | 5 | 100 % |
| `page_status` | ok | 100 % |
| `n_classes` | 1 | 100 % |
| `evtol_class_main` | WM | 100 % |
| `gofly` | False | 100 % |
| `domain_class5` | WM | 100 % |
| `domain_status` | concept design | 66 % |
| `domain_status_group` | concept design | 100 % |
| `domain_not_combustion` | True | 100 % |
| `domain_crewed` | False | 100 % |
| `domain_in_domain` | False | 100 % |
| `domain_patented` | False | 100 % |
| `year_script` | 2018 | 89 % |
| `year_sentence` | Video: 4Front Robotics , Your Alberta (Government of Alberta), Feb. 2… | 89 % |
| `year_author` | 2024 | 7 % |
| `year_final` | 2018 | 89 % |
| `year_source` | script | 100 % |
| `trl_script` | 2 | 100 % |
| `trl_script_sentence` | The Navig8 designation is a family of UAV’s which are highly maneuver… | 85 % |
| `trl7` | 0 | 100 % |
| `trl7_sentence` | Aerofugia announced on June 12, 2024 that the AE200 technology demons… | 2 % |

##### `directory_patent_links.csv` (20.1 KB)

Which aircraft of the dataset correspond to which directory pages, and how the match was made (`match`).

**One row per:** aircraft of the dataset

**Depends on:** file 42, `directory_aircraft.csv`

108 rows · 13 columns

| column | example | filled |
|---|---|---|
| **derived** | | |
| `aircraft_id` | US2018244367A1_ad1 | 100 % |
| `patent_id` | US2018244367A1 | 100 % |
| `aircraft_name` | CityAirbus | 100 % |
| `family` | CityAirbus | 100 % |
| `company` | Airbus | 100 % |
| **G1** | | |
| `topType` | MR | 100 % |
| `match` | name+company | 100 % |
| `n_pages` | 4 | 100 % |
| `slug_keys` | airbus-helicopters/airbus-helicopters-cityairbus-nextgen-prototype/ai… | 92 % |
| `page_titles` | Airbus Helicopters CityAirbus (technology demonstrator) / Airbus Heli… | 92 % |
| `page_classes` | WM/WM/WM/WM | 92 % |
| `use` | yes | 100 % |
| `note` | not in the directory index | 8 % |

##### `directory_rule_vs_author.csv` (22.8 KB)

The pages the author reviewed to check the script rules: for the domain flag and for the development year, the script answer, the author answer and whether they agree. A page with no changed answer was accepted.

**One row per:** reviewed page and question

**Depends on:** `directory_aircraft.csv`

247 rows · 8 columns

| column | example | filled |
|---|---|---|
| `question` | domain | 100 % |
| `slug_key` | a3-by-airbus | 100 % |
| `sample` | patent-linked, excluded | 100 % |
| `script_value` | out | 99 % |
| `author_value` | in | 100 % |
| `agree` | False | 99 % |
| `within_1_year` | True | 33 % |
| `sentence` | Video: Vertical Flight Society (VFS) 3rd Annual Design Build Vertical… | 32 % |

##### `directory_year_sentences.csv` (4.1 MB)



14 148 rows · 7 columns

| column | example | filled |
|---|---|---|
| `evidence_id` | E0001.01 | 100 % |
| `page_id` | P0001 | 100 % |
| `slug_key` | 3d-molier-cargo-quadrocopter-drone-concept-design | 100 % |
| `is_resource` | False | 100 % |
| `years` | 2005 | 100 % |
| `sentence` | The 3D Molier company was founded in 2005 by Andrey Simonenko in the … | 100 % |
| `link` | https://evtol.news/3d-molier-cargo-quadrocopter-drone-concept-design#… | 100 % |

#### `06_external/62_aam_index/`



##### `aam_index_company_map.csv` (2.2 KB)

Which dataset company each index company is (`company_canonical`), the match the script proposed (`script_match`), the author's choice (`author`) and a flag for companies outside the domain.

**One row per:** company of the index

**Depends on:** the published index, companies of file 45

43 rows · 6 columns

| column | example | filled |
|---|---|---|
| `oem` | Ehang | 100 % |
| `script_match` | Volocopter | 42 % |
| `author` | Guangzhou Ehang Intelligent Technology | 60 % |
| `company_canonical` | Guangzhou Ehang Intelligent Technology | 60 % |
| `note` | not in the patent corpus | 30 % |
| `domain_flag` | out: not VTOL (EL-9, blown-lift STOL) | 9 % |

#### `06_external/63_context_series/`

Context series, one file each: `aviation_patent_baselines.csv` (PatSeer families by earliest priority year, 1997 to 2026, for B64, section B and two B64 variants, with WIPO world and China from 2000 to 2023) and `aviation_b64_by_priority_year.csv` (aviation patent families by year, for scale), `grant_status_by_priority_year.csv` and `grant_lag_summary.csv` (how many families are granted, pending or dead, and the time to grant), `market_forecasts.csv` (forecasts of the sector), `sector_events.csv` (dated events). PatSeer series count families by earliest priority year, WIPO series by applicant origin and first filing year, so they are context and not to be added together. Use windows ending in 2023 at the latest, because 2024 to 2026 are incomplete.

##### `aviation_b64_by_priority_year.csv` (1.2 KB)



28 rows · 7 columns

| column | example | filled |
|---|---|---|
| `year` | 1999 | 100 % |
| `cpc_world` | 3030 | 100 % |
| `ipc_world` | 3503 | 100 % |
| `cpc_offices` | 2301 | 100 % |
| `ipc_offices` | 2488 | 100 % |
| `all_offices` | 699200 | 100 % |
| `cpcB_offices` | 127031 | 100 % |

##### `aviation_patent_baselines.csv` (1.9 KB)



30 rows · 11 columns

| column | example | filled |
|---|---|---|
| `year` | 1997 | 100 % |
| `patseer_b64` | 1447 | 90 % |
| `patseer_section_b` | 93016 | 90 % |
| `patseer_b64_excl_b64c29` | 1198 | 100 % |
| `patseer_b64_excl_b64u` | 1207 | 100 % |
| `wipo_world` | 760142 | 80 % |
| `wipo_china` | 23079 | 80 % |
| `wipo_world_excl_china` | 737063 | 80 % |
| `china_share_pct` | 3.0 | 80 % |
| `b64_per_10k_world_families` | 19.04 | 80 % |
| `section_b_share_pct` | 12.2 | 80 % |

##### `grant_lag_summary.csv` (274 B)



11 rows · 2 columns

| column | example | filled |
|---|---|---|
| `Unnamed: 0` | granted_families | 100 % |
| `value` | 888.0 | 100 % |

##### `grant_status_by_priority_year.csv` (710 B)



29 rows · 7 columns

| column | example | filled |
|---|---|---|
| `priority_year` | 1998 | 100 % |
| `dead` | 1 | 100 % |
| `granted` | 0 | 100 % |
| `pending` | 0 | 100 % |
| `n` | 1 | 100 % |
| `pending_pct` | 0.0 | 100 % |
| `age_years` | 28 | 100 % |

##### `market_forecasts.csv` (702 B)



5 rows · 8 columns

| column | example | filled |
|---|---|---|
| `publisher` | IMARC Group | 100 % |
| `base_year` | 2025 | 80 % |
| `base_value_usd_bn` | 15.5 | 80 % |
| `value_2034_usd_bn` | 39.0 | 100 % |
| `cagr_pct` | 10.50 | 100 % |
| `cagr_period` | 2026-2034 | 100 % |
| `url` | https://www.imarcgroup.com/evtol-aircraft-market | 100 % |
| `accessed` | 2026-09-27 | 100 % |

##### `sector_events.csv` (6.2 KB)



15 rows · 4 columns

| column | example | filled |
|---|---|---|
| `date` | 2011-10-21 | 100 % |
| `event` | first crewed multicopter | 100 % |
| `source_url` | https://evtol.news/volocopter-vc1-vc2/ | 100 % |
| `note` | e-volo (now Volocopter) VC1, flown by Thomas Senkel in south-west Ger… | 100 % |

### `07_results/`



#### `07_results/71_label_reliability/`



##### `reliability_replicas.csv` (1.4 MB)

The value of every result in each replica of each run, with the number of codes, designs and architecture labels changed in that replica and the number of values that had no allowed alternative.

**One row per:** replica

**Depends on:** files 42 (perturbed), 41, 31 and 44 (kept as they are)

1 000 rows · 234 columns

| column | example | filled |
|---|---|---|
| `replica` | 0 | 100 % |
| `codes changed` | 3368 | 100 % |
| `designs changed` | 596 | 100 % |
| `redraws` | 0 | 100 % |
| `designs redrawn` | 0 | 100 % |
| `designs kept after 20 redraws` | 0 | 100 % |
| `values with no allowed alternative` | 180 | 100 % |
| `architecture labels changed` | 92 | 100 % |
| `designs` | 619 | 100 % |
| `seconds` | 224.8 | 100 % |
| `designs analysed` | 619 | 100 % |
| `1 | top share | number of wings (winged designs)` | 0.62 | 100 % |
| `1 | varies (under 80 %) | number of wings (winged designs)` | True | 100 % |
| `1 | top share | tail type` | 0.25 | 100 % |
| `1 | varies (under 80 %) | tail type` | True | 100 % |
| `1 | top share | fuselage motion hover to cruise` | 0.73 | 100 % |
| `1 | varies (under 80 %) | fuselage motion hover to cruise` | True | 100 % |
| `1 | top share | wing configuration` | 0.76 | 100 % |
| `1 | varies (under 80 %) | wing configuration` | True | 100 % |
| `1 | top share | landing-gear type` | 0.58 | 100 % |
| `1 | varies (under 80 %) | landing-gear type` | True | 100 % |
| `1 | top share | left-right symmetry` | 0.83 | 100 % |
| `1 | varies (under 80 %) | left-right symmetry` | False | 100 % |
| `1 | top share | fuselage shape` | 0.55 | 100 % |
| `1 | varies (under 80 %) | fuselage shape` | True | 100 % |
| `1 | top share | booms present` | 0.54 | 100 % |
| `1 | varies (under 80 %) | booms present` | True | 100 % |
| `1 | top share | propulsor units per aircraft (band)` | 0.25 | 100 % |
| `1 | varies (under 80 %) | propulsor units per aircraft (band)` | True | 100 % |
| `1 | top share | places carrying propulsor units per aircraft` | 0.47 | 100 % |
| `1 | varies (under 80 %) | places carrying propulsor units per aircraft` | True | 100 % |
| `1 | top share | propulsor enclosure (any ducted)` | 0.53 | 100 % |
| `1 | varies (under 80 %) | propulsor enclosure (any ducted)` | True | 100 % |
| `1 | dimensions that vary (count)` | 10 | 100 % |
| `1 | dimensions read (count)` | 11 | 100 % |
| `1 | dimensions that vary, landing gear left out (count)` | 9 | 100 % |
| `1 | dimensions read, landing gear left out (count)` | 10 | 100 % |
| `1 | wing configuration fixed at 80 % (winged architectures)` | 1 | 100 % |
| `1 | wing configuration, winged architectures read` | 6 | 100 % |
| `2 | configurations | A` | 12 | 100 % |
| `2 | effective number 1D | A` | 8.8 | 100 % |
| `2 | effective number 2D | A` | 7.2 | 100 % |
| `2 | largest share | A` | 0.218 | 100 % |
| `2 | configurations | A·W·T` | 50 | 100 % |
| `2 | effective number 1D | A·W·T` | 26.8 | 100 % |
| `2 | effective number 2D | A·W·T` | 19.1 | 100 % |
| `2 | largest share | A·W·T` | 0.12 | 100 % |
| `2 | configurations | A·U` | 47 | 100 % |
| `2 | effective number 1D | A·U` | 30.9 | 100 % |
| `2 | effective number 2D | A·U` | 23.1 | 100 % |
| `2 | largest share | A·U` | 0.093 | 100 % |
| `3 | all designs | 1 share | A` | False | 100 % |
| `3 | all designs | 1 share | A·W·T` | False | 100 % |
| `3 | all designs | 1 share | A·U` | False | 100 % |
| `4 | all designs | 1 share | F` | False | 100 % |
| `3 | all designs | 2 balance | A` | True | 100 % |
| `3 | all designs | 2 balance | A·W·T` | False | 100 % |
| `3 | all designs | 2 balance | A·U` | False | 100 % |
| `4 | all designs | 2 balance | F` | True | 100 % |
| `3 | all designs | 3 disparity | A` | False | 100 % |
| `3 | all designs | 3 disparity | A·W·T` | False | 100 % |
| `3 | all designs | 3 disparity | A·U` | False | 100 % |
| `4 | all designs | 3 disparity | F` | False | 100 % |
| `3 | all designs | all three | A` | False | 100 % |
| `3 | all designs | all three | A·W·T` | False | 100 % |
| `3 | all designs | all three | A·U` | False | 100 % |
| `4 | all designs | all three | F` | False | 100 % |
| `3 | actively protected | 1 share | A` | False | 100 % |
| `3 | actively protected | 1 share | A·W·T` | False | 100 % |
| `3 | actively protected | 1 share | A·U` | False | 100 % |
| `4 | actively protected | 1 share | F` | False | 100 % |
| `3 | actively protected | 2 balance | A` | True | 100 % |
| `3 | actively protected | 2 balance | A·W·T` | False | 100 % |
| `3 | actively protected | 2 balance | A·U` | False | 100 % |
| `4 | actively protected | 2 balance | F` | True | 100 % |
| `3 | actively protected | 3 disparity | A` | False | 100 % |
| `3 | actively protected | 3 disparity | A·W·T` | False | 100 % |
| `3 | actively protected | 3 disparity | A·U` | False | 100 % |
| `4 | actively protected | 3 disparity | F` | False | 100 % |
| `3 | actively protected | all three | A` | False | 100 % |
| `3 | actively protected | all three | A·W·T` | False | 100 % |
| `3 | actively protected | all three | A·U` | False | 100 % |
| `4 | actively protected | all three | F` | False | 100 % |
| `3 | all designs | largest share | A` | 0.319 | 100 % |
| `3 | all designs | 2D 2020-23 | A` | 5.7 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A` | 5.81 | 100 % |
| `3 | all designs | dQ 2020-23 | A` | -0.0133 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A` | -0.0182 | 100 % |
| `3 | all designs | largest share | A·W·T` | 0.191 | 100 % |
| `3 | all designs | 2D 2020-23 | A·W·T` | 13.04 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·W·T` | 12.35 | 100 % |
| `3 | all designs | dQ 2020-23 | A·W·T` | -0.0107 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·W·T` | -0.0162 | 100 % |
| `3 | all designs | largest share | A·U` | 0.191 | 100 % |
| `3 | all designs | 2D 2020-23 | A·U` | 15.79 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·U` | 14.04 | 100 % |
| `3 | all designs | dQ 2020-23 | A·U` | -0.0107 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·U` | -0.0157 | 100 % |
| `4 | all designs | F share 2020` | 0.391 | 100 % |
| `4 | all designs | F above 50 % in 2020` | False | 100 % |
| `4 | all designs | F share 2021` | 0.41700000000000004 | 100 % |
| `4 | all designs | F above 50 % in 2021` | False | 100 % |
| `4 | all designs | largest share | F` | 0.41700000000000004 | 100 % |
| `4 | all designs | 2D 2020-23 | F` | 4.53 | 100 % |
| `4 | all designs | 2D band low 2020-23 | F` | 4.87 | 100 % |
| `4 | all designs | dQ 2020-23 | F` | -0.0133 | 100 % |
| `4 | all designs | dQ band low 2020-23 | F` | -0.0182 | 100 % |
| `3 | actively protected | largest share | A` | 0.35200000000000004 | 100 % |
| `3 | actively protected | 2D 2020-23 | A` | 5.57 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A` | 5.82 | 100 % |
| `3 | actively protected | dQ 2020-23 | A` | -0.0153 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A` | -0.0182 | 100 % |
| `3 | actively protected | largest share | A·W·T` | 0.188 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·W·T` | 13.47 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·W·T` | 12.45 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·W·T` | -0.0132 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·W·T` | -0.018 | 100 % |
| `3 | actively protected | largest share | A·U` | 0.16699999999999998 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·U` | 15.66 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·U` | 14.09 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·U` | -0.0132 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·U` | -0.0169 | 100 % |
| `4 | actively protected | F share 2020` | 0.426 | 100 % |
| `4 | actively protected | F above 50 % in 2020` | False | 100 % |
| `4 | actively protected | F share 2021` | 0.424 | 100 % |
| `4 | actively protected | F above 50 % in 2021` | False | 100 % |
| `4 | actively protected | largest share | F` | 0.426 | 100 % |
| `4 | actively protected | 2D 2020-23 | F` | 4.39 | 100 % |
| `4 | actively protected | 2D band low 2020-23 | F` | 4.83 | 100 % |
| `4 | actively protected | dQ 2020-23 | F` | -0.0153 | 100 % |
| `4 | actively protected | dQ band low 2020-23 | F` | -0.0182 | 100 % |
| `8 | F share 2020-23 | North America` | 0.3896 | 100 % |
| `8 | F share 2020-23 | Europe` | 0.4444 | 100 % |
| `8 | F share 2020-23 | Asia-Pacific` | 0.3587 | 100 % |
| `8 | region x F 2020-23, p | all assignees` | 0.5608 | 100 % |
| `8 | region x F 2020-23, p (Holm) | all assignees` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | all assignees` | False | 100 % |
| `8 | region x F 2020-23, p | without the largest assignee` | 0.4843 | 100 % |
| `8 | region x F 2020-23, p (Holm) | without the largest assignee` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | without the largest assignee` | False | 100 % |
| `8 | largest assignee left out` | Bell / Textron | 100 % |
| `5 | rho | SLC` | 0.364 | 100 % |
| `5 | p (Holm) | SLC` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | rho 2016-23 | SLC` | 0.802 | 100 % |
| `5 | p 2016-23 (Holm) | SLC` | 0.14886650520609468 | 100 % |
| `5 | rho | TP` | -0.511 | 100 % |
| `5 | p (Holm) | TP` | 0.38920513858183214 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TP` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TP` | False | 100 % |
| `5 | rho 2016-23 | TP` | -0.238 | 100 % |
| `5 | p 2016-23 (Holm) | TP` | 1.0 | 100 % |
| `5 | rho | CVT` | 0.123 | 100 % |
| `5 | p (Holm) | CVT` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | rho 2016-23 | CVT` | 0.429 | 100 % |
| `5 | p 2016-23 (Holm) | CVT` | 1.0 | 100 % |
| `5 | rho | TW` | -0.3 | 100 % |
| `5 | p (Holm) | TW` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | rho 2016-23 | TW` | -0.595 | 100 % |
| `5 | p 2016-23 (Holm) | TW` | 0.9562384491103407 | 100 % |
| `5 | rho | MR` | 0.108 | 100 % |
| `5 | p (Holm) | MR` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | rho 2016-23 | MR` | -0.476 | 100 % |
| `5 | p 2016-23 (Holm) | MR` | 1.0 | 100 % |
| `5 | rho | TF` | -0.103 | 55 % |
| `5 | p (Holm) | TF` | 1.0 | 55 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TF` | False | 55 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TF` | False | 55 % |
| `5 | rho 2016-23 | TF` | -0.491 | 55 % |
| `5 | p 2016-23 (Holm) | TF` | 1.0 | 55 % |
| `5 | rho | PTC` | 0.371 | 48 % |
| `5 | p (Holm) | PTC` | 1.0 | 48 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PTC` | False | 48 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PTC` | False | 48 % |
| `5 | rho 2016-23 | PTC` | -0.252 | 48 % |
| `5 | p 2016-23 (Holm) | PTC` | 1.0 | 48 % |
| `5 | architectures tested` | SLC,TP,CVT,HB,TW,MR,PFV,DS,TF | 100 % |
| `6 | rho | propulsors on booms in CVT` | 0.23 | 100 % |
| `6 | p (Holm) | propulsors on booms in CVT` | 0.11020073251739929 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors on booms in CVT` | False | 100 % |
| `6 | sign | propulsors on booms in CVT` | 1 | 100 % |
| `6 | rho | ducted in CVT` | -0.1 | 100 % |
| `6 | p (Holm) | ducted in CVT` | 0.7155068732636771 | 100 % |
| `6 | significant (Holm p < 0.05) | ducted in CVT` | False | 100 % |
| `6 | sign | ducted in CVT` | -1 | 100 % |
| `6 | rho | propulsors in TP` | 0.35 | 100 % |
| `6 | p (Holm) | propulsors in TP` | 0.0001596677292855264 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in TP` | True | 100 % |
| `6 | sign | propulsors in TP` | 1 | 100 % |
| `6 | rho | propulsors in CVT` | 0.25 | 100 % |
| `6 | p (Holm) | propulsors in CVT` | 0.046695270352150875 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in CVT` | True | 100 % |
| `6 | sign | propulsors in CVT` | 1 | 100 % |
| `7 | p | 2016-19` | 0.019947011073874355 | 100 % |
| `7 | p without the largest assignee | 2016-19` | 0.687469825621305 | 100 % |
| `7 | differ (p < 0.05) | 2016-19` | True | 100 % |
| `7 | differ without the largest (p < 0.05) | 2016-19` | False | 100 % |
| `7 | largest returning assignee | 2016-19` | Bell / Textron | 100 % |
| `7 | p | 2020-23` | 0.17209662836205736 | 100 % |
| `7 | p without the largest assignee | 2020-23` | 0.602882289356927 | 100 % |
| `7 | differ (p < 0.05) | 2020-23` | False | 100 % |
| `7 | differ without the largest (p < 0.05) | 2020-23` | False | 100 % |
| `7 | largest returning assignee | 2020-23` | Bell / Textron | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | DS` | False | 26 % |
| `5 | falls (rho < 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PFV` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SRW` | False | 1 % |
| `5 | p (Holm) | DS` | 0.866480164340293 | 26 % |
| `5 | p (Holm) | HB` | 1.0 | 100 % |
| `5 | p (Holm) | PFV` | 1.0 | 100 % |
| `5 | p (Holm) | SRW` | 1.0 | 1 % |
| `5 | p 2016-23 (Holm) | DS` | 1.0 | 26 % |
| `5 | p 2016-23 (Holm) | HB` | 1.0 | 100 % |
| `5 | p 2016-23 (Holm) | PFV` | 1.0 | 100 % |
| `5 | p 2016-23 (Holm) | SRW` | 1.0 | 1 % |
| `5 | rho 2016-23 | DS` | 0.31 | 26 % |
| `5 | rho 2016-23 | HB` | -0.419 | 100 % |
| `5 | rho 2016-23 | PFV` | -0.024 | 100 % |
| `5 | rho 2016-23 | SRW` | 0.072 | 1 % |
| `5 | rho | DS` | 0.417 | 26 % |
| `5 | rho | HB` | -0.028 | 100 % |
| `5 | rho | PFV` | -0.094 | 100 % |
| `5 | rho | SRW` | 0.399 | 1 % |
| `5 | rises (rho > 0, Holm p < 0.05) | DS` | False | 26 % |
| `5 | rises (rho > 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PFV` | False | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SRW` | False | 1 % |

##### `reliability_replicas_05pc_10000perms.csv` (178.4 KB)



120 rows · 222 columns

| column | example | filled |
|---|---|---|
| `replica` | 0 | 100 % |
| `codes changed` | 1109 | 100 % |
| `designs changed` | 490 | 100 % |
| `redraws` | 0 | 100 % |
| `designs redrawn` | 0 | 100 % |
| `designs kept after 20 redraws` | 0 | 100 % |
| `values with no allowed alternative` | 60 | 100 % |
| `architecture labels changed` | 37 | 100 % |
| `designs` | 619 | 100 % |
| `seconds` | 4419.0 | 100 % |
| `designs analysed` | 619 | 100 % |
| `1 | top share | number of wings (winged designs)` | 0.65 | 100 % |
| `1 | varies (under 80 %) | number of wings (winged designs)` | True | 100 % |
| `1 | top share | tail type` | 0.29 | 100 % |
| `1 | varies (under 80 %) | tail type` | True | 100 % |
| `1 | top share | fuselage motion hover to cruise` | 0.79 | 100 % |
| `1 | varies (under 80 %) | fuselage motion hover to cruise` | True | 100 % |
| `1 | top share | wing configuration` | 0.83 | 100 % |
| `1 | varies (under 80 %) | wing configuration` | False | 100 % |
| `1 | top share | landing-gear type` | 0.64 | 100 % |
| `1 | varies (under 80 %) | landing-gear type` | True | 100 % |
| `1 | top share | left-right symmetry` | 0.9 | 100 % |
| `1 | varies (under 80 %) | left-right symmetry` | False | 100 % |
| `1 | top share | fuselage shape` | 0.62 | 100 % |
| `1 | varies (under 80 %) | fuselage shape` | True | 100 % |
| `1 | top share | booms present` | 0.54 | 100 % |
| `1 | varies (under 80 %) | booms present` | True | 100 % |
| `1 | top share | propulsor units per aircraft (band)` | 0.23 | 100 % |
| `1 | varies (under 80 %) | propulsor units per aircraft (band)` | True | 100 % |
| `1 | top share | places carrying propulsor units per aircraft` | 0.48 | 100 % |
| `1 | varies (under 80 %) | places carrying propulsor units per aircraft` | True | 100 % |
| `1 | top share | propulsor enclosure (any ducted)` | 0.59 | 100 % |
| `1 | varies (under 80 %) | propulsor enclosure (any ducted)` | True | 100 % |
| `1 | dimensions that vary (count)` | 9 | 100 % |
| `1 | dimensions read (count)` | 11 | 100 % |
| `1 | dimensions that vary, landing gear left out (count)` | 8 | 100 % |
| `1 | dimensions read, landing gear left out (count)` | 10 | 100 % |
| `1 | wing configuration fixed at 80 % (winged architectures)` | 4 | 100 % |
| `1 | wing configuration, winged architectures read` | 6 | 100 % |
| `2 | configurations | A` | 12 | 100 % |
| `2 | effective number 1D | A` | 8.3 | 100 % |
| `2 | effective number 2D | A` | 6.5 | 100 % |
| `2 | largest share | A` | 0.234 | 100 % |
| `2 | configurations | A·W·T` | 51 | 100 % |
| `2 | effective number 1D | A·W·T` | 22.3 | 100 % |
| `2 | effective number 2D | A·W·T` | 14.6 | 100 % |
| `2 | largest share | A·W·T` | 0.14 | 100 % |
| `2 | configurations | A·U` | 47 | 100 % |
| `2 | effective number 1D | A·U` | 32.5 | 100 % |
| `2 | effective number 2D | A·U` | 25.6 | 100 % |
| `2 | largest share | A·U` | 0.086 | 100 % |
| `3 | all designs | 1 share | A` | False | 100 % |
| `3 | all designs | 1 share | A·W·T` | False | 100 % |
| `3 | all designs | 1 share | A·U` | False | 100 % |
| `4 | all designs | 1 share | F` | False | 100 % |
| `3 | all designs | 2 balance | A` | True | 100 % |
| `3 | all designs | 2 balance | A·W·T` | False | 100 % |
| `3 | all designs | 2 balance | A·U` | False | 100 % |
| `4 | all designs | 2 balance | F` | True | 100 % |
| `3 | all designs | 3 disparity | A` | False | 100 % |
| `3 | all designs | 3 disparity | A·W·T` | False | 100 % |
| `3 | all designs | 3 disparity | A·U` | False | 100 % |
| `4 | all designs | 3 disparity | F` | False | 100 % |
| `3 | all designs | all three | A` | False | 100 % |
| `3 | all designs | all three | A·W·T` | False | 100 % |
| `3 | all designs | all three | A·U` | False | 100 % |
| `4 | all designs | all three | F` | False | 100 % |
| `3 | actively protected | 1 share | A` | False | 100 % |
| `3 | actively protected | 1 share | A·W·T` | False | 100 % |
| `3 | actively protected | 1 share | A·U` | False | 100 % |
| `4 | actively protected | 1 share | F` | False | 100 % |
| `3 | actively protected | 2 balance | A` | True | 100 % |
| `3 | actively protected | 2 balance | A·W·T` | True | 100 % |
| `3 | actively protected | 2 balance | A·U` | True | 100 % |
| `4 | actively protected | 2 balance | F` | True | 100 % |
| `3 | actively protected | 3 disparity | A` | True | 100 % |
| `3 | actively protected | 3 disparity | A·W·T` | True | 100 % |
| `3 | actively protected | 3 disparity | A·U` | False | 100 % |
| `4 | actively protected | 3 disparity | F` | True | 100 % |
| `3 | actively protected | all three | A` | False | 100 % |
| `3 | actively protected | all three | A·W·T` | False | 100 % |
| `3 | actively protected | all three | A·U` | False | 100 % |
| `4 | actively protected | all three | F` | False | 100 % |
| `3 | all designs | largest share | A` | 0.319 | 100 % |
| `3 | all designs | 2D 2020-23 | A` | 5.06 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A` | 5.32 | 100 % |
| `3 | all designs | dQ 2020-23 | A` | -0.0148 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A` | -0.0191 | 100 % |
| `3 | all designs | largest share | A·W·T` | 0.23800000000000002 | 100 % |
| `3 | all designs | 2D 2020-23 | A·W·T` | 10.17 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·W·T` | 10.14 | 100 % |
| `3 | all designs | dQ 2020-23 | A·W·T` | -0.0145 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·W·T` | -0.019 | 100 % |
| `3 | all designs | largest share | A·U` | 0.191 | 100 % |
| `3 | all designs | 2D 2020-23 | A·U` | 15.76 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·U` | 15.14 | 100 % |
| `3 | all designs | dQ 2020-23 | A·U` | -0.0145 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·U` | -0.0195 | 100 % |
| `4 | all designs | F share 2020` | 0.449 | 100 % |
| `4 | all designs | F above 50 % in 2020` | False | 100 % |
| `4 | all designs | F share 2021` | 0.528 | 100 % |
| `4 | all designs | F above 50 % in 2021` | True | 100 % |
| `4 | all designs | largest share | F` | 0.528 | 100 % |
| `4 | all designs | 2D 2020-23 | F` | 3.63 | 100 % |
| `4 | all designs | 2D band low 2020-23 | F` | 4.14 | 100 % |
| `4 | all designs | dQ 2020-23 | F` | -0.0148 | 100 % |
| `4 | all designs | dQ band low 2020-23 | F` | -0.0191 | 100 % |
| `3 | actively protected | largest share | A` | 0.373 | 100 % |
| `3 | actively protected | 2D 2020-23 | A` | 4.88 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A` | 5.14 | 100 % |
| `3 | actively protected | dQ 2020-23 | A` | -0.0209 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A` | -0.0208 | 100 % |
| `3 | actively protected | largest share | A·W·T` | 0.233 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·W·T` | 9.96 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·W·T` | 10.29 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·W·T` | -0.0212 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·W·T` | -0.021 | 100 % |
| `3 | actively protected | largest share | A·U` | 0.209 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·U` | 15.01 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·U` | 15.03 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·U` | -0.0212 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·U` | -0.0213 | 100 % |
| `4 | actively protected | F share 2020` | 0.48100000000000004 | 100 % |
| `4 | actively protected | F above 50 % in 2020` | False | 100 % |
| `4 | actively protected | F share 2021` | 0.5589999999999999 | 100 % |
| `4 | actively protected | F above 50 % in 2021` | True | 100 % |
| `4 | actively protected | largest share | F` | 0.5589999999999999 | 100 % |
| `4 | actively protected | 2D 2020-23 | F` | 3.49 | 100 % |
| `4 | actively protected | 2D band low 2020-23 | F` | 3.97 | 100 % |
| `4 | actively protected | dQ 2020-23 | F` | -0.0209 | 100 % |
| `4 | actively protected | dQ band low 2020-23 | F` | -0.0208 | 100 % |
| `8 | F share 2020-23 | North America` | 0.4805 | 100 % |
| `8 | F share 2020-23 | Europe` | 0.5397 | 100 % |
| `8 | F share 2020-23 | Asia-Pacific` | 0.4022 | 100 % |
| `8 | region x F 2020-23, p | all assignees` | 0.2292 | 100 % |
| `8 | region x F 2020-23, p (Holm) | all assignees` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | all assignees` | False | 100 % |
| `8 | region x F 2020-23, p | without the largest assignee` | 0.2213 | 100 % |
| `8 | region x F 2020-23, p (Holm) | without the largest assignee` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | without the largest assignee` | False | 100 % |
| `8 | largest assignee left out` | Bell / Textron | 100 % |
| `5 | rho | SLC` | 0.374 | 100 % |
| `5 | p (Holm) | SLC` | 0.8593200192424428 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | rho 2016-23 | SLC` | 0.643 | 100 % |
| `5 | p 2016-23 (Holm) | SLC` | 0.6844711281013854 | 100 % |
| `5 | rho | TP` | -0.776 | 100 % |
| `5 | p (Holm) | TP` | 0.0032956133085066393 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TP` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TP` | True | 100 % |
| `5 | rho 2016-23 | TP` | -0.467 | 100 % |
| `5 | p 2016-23 (Holm) | TP` | 1.0 | 100 % |
| `5 | rho | CVT` | 0.383 | 100 % |
| `5 | p (Holm) | CVT` | 0.8593200192424428 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | rho 2016-23 | CVT` | 0.548 | 100 % |
| `5 | p 2016-23 (Holm) | CVT` | 0.9601538552333795 | 100 % |
| `5 | rho | TW` | -0.256 | 100 % |
| `5 | p (Holm) | TW` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | rho 2016-23 | TW` | -0.595 | 100 % |
| `5 | p 2016-23 (Holm) | TW` | 0.8367086429715481 | 100 % |
| `5 | rho | MR` | 0.157 | 100 % |
| `5 | p (Holm) | MR` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | rho 2016-23 | MR` | -0.467 | 100 % |
| `5 | p 2016-23 (Holm) | MR` | 1.0 | 100 % |
| `5 | rho | TF` | 0.052 | 97 % |
| `5 | p (Holm) | TF` | 1.0 | 97 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TF` | False | 97 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TF` | False | 97 % |
| `5 | rho 2016-23 | TF` | -0.429 | 97 % |
| `5 | p 2016-23 (Holm) | TF` | 1.0 | 97 % |
| `5 | rho | PTC` | 0.474 | 92 % |
| `5 | p (Holm) | PTC` | 0.44716955695540783 | 92 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PTC` | False | 92 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PTC` | False | 92 % |
| `5 | rho 2016-23 | PTC` | 0.204 | 92 % |
| `5 | p 2016-23 (Holm) | PTC` | 1.0 | 92 % |
| `5 | architectures tested` | SLC,TP,CVT,TW,MR,HB,TF,PTC | 100 % |
| `6 | rho | propulsors on booms in CVT` | 0.2 | 100 % |
| `6 | p (Holm) | propulsors on booms in CVT` | 0.16500585298150658 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors on booms in CVT` | False | 100 % |
| `6 | sign | propulsors on booms in CVT` | 1 | 100 % |
| `6 | rho | ducted in CVT` | -0.16 | 100 % |
| `6 | p (Holm) | ducted in CVT` | 0.3483914286326696 | 100 % |
| `6 | significant (Holm p < 0.05) | ducted in CVT` | False | 100 % |
| `6 | sign | ducted in CVT` | -1 | 100 % |
| `6 | rho | propulsors in TP` | 0.44 | 100 % |
| `6 | p (Holm) | propulsors in TP` | 7.042384396029045e-07 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in TP` | True | 100 % |
| `6 | sign | propulsors in TP` | 1 | 100 % |
| `6 | rho | propulsors in CVT` | 0.21 | 100 % |
| `6 | p (Holm) | propulsors in CVT` | 0.07735258135566711 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in CVT` | False | 100 % |
| `6 | sign | propulsors in CVT` | 1 | 100 % |
| `7 | p | 2016-19` | 0.0509738937395257 | 100 % |
| `7 | p without the largest assignee | 2016-19` | 0.48423665089657697 | 100 % |
| `7 | differ (p < 0.05) | 2016-19` | False | 100 % |
| `7 | differ without the largest (p < 0.05) | 2016-19` | False | 100 % |
| `7 | largest returning assignee | 2016-19` | Bell / Textron | 100 % |
| `7 | p | 2020-23` | 0.029732088817222578 | 100 % |
| `7 | p without the largest assignee | 2020-23` | 0.2920138702142832 | 100 % |
| `7 | differ (p < 0.05) | 2020-23` | True | 100 % |
| `7 | differ without the largest (p < 0.05) | 2020-23` | False | 100 % |
| `7 | largest returning assignee | 2020-23` | Bell / Textron | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | HB` | False | 98 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PFV` | False | 12 % |
| `5 | p (Holm) | HB` | 1.0 | 98 % |
| `5 | p (Holm) | PFV` | 0.013111684056751382 | 12 % |
| `5 | p 2016-23 (Holm) | HB` | 1.0 | 98 % |
| `5 | p 2016-23 (Holm) | PFV` | 1.0 | 12 % |
| `5 | rho 2016-23 | HB` | -0.452 | 98 % |
| `5 | rho 2016-23 | PFV` | 0.012 | 12 % |
| `5 | rho | HB` | 0.224 | 98 % |
| `5 | rho | PFV` | 0.721 | 12 % |
| `5 | rises (rho > 0, Holm p < 0.05) | HB` | False | 98 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PFV` | True | 12 % |

##### `reliability_replicas_10pc_10000perms.csv` (181.8 KB)



120 rows · 228 columns

| column | example | filled |
|---|---|---|
| `replica` | 0 | 100 % |
| `codes changed` | 2259 | 100 % |
| `designs changed` | 587 | 100 % |
| `redraws` | 0 | 100 % |
| `designs redrawn` | 0 | 100 % |
| `designs kept after 20 redraws` | 0 | 100 % |
| `values with no allowed alternative` | 128 | 100 % |
| `architecture labels changed` | 58 | 100 % |
| `designs` | 619 | 100 % |
| `seconds` | 2347.5 | 100 % |
| `designs analysed` | 619 | 100 % |
| `1 | top share | number of wings (winged designs)` | 0.64 | 100 % |
| `1 | varies (under 80 %) | number of wings (winged designs)` | True | 100 % |
| `1 | top share | tail type` | 0.27 | 100 % |
| `1 | varies (under 80 %) | tail type` | True | 100 % |
| `1 | top share | fuselage motion hover to cruise` | 0.77 | 100 % |
| `1 | varies (under 80 %) | fuselage motion hover to cruise` | True | 100 % |
| `1 | top share | wing configuration` | 0.79 | 100 % |
| `1 | varies (under 80 %) | wing configuration` | True | 100 % |
| `1 | top share | landing-gear type` | 0.61 | 100 % |
| `1 | varies (under 80 %) | landing-gear type` | True | 100 % |
| `1 | top share | left-right symmetry` | 0.86 | 100 % |
| `1 | varies (under 80 %) | left-right symmetry` | False | 100 % |
| `1 | top share | fuselage shape` | 0.59 | 100 % |
| `1 | varies (under 80 %) | fuselage shape` | True | 100 % |
| `1 | top share | booms present` | 0.54 | 100 % |
| `1 | varies (under 80 %) | booms present` | True | 100 % |
| `1 | top share | propulsor units per aircraft (band)` | 0.23 | 100 % |
| `1 | varies (under 80 %) | propulsor units per aircraft (band)` | True | 100 % |
| `1 | top share | places carrying propulsor units per aircraft` | 0.47 | 100 % |
| `1 | varies (under 80 %) | places carrying propulsor units per aircraft` | True | 100 % |
| `1 | top share | propulsor enclosure (any ducted)` | 0.5 | 100 % |
| `1 | varies (under 80 %) | propulsor enclosure (any ducted)` | True | 100 % |
| `1 | dimensions that vary (count)` | 10 | 100 % |
| `1 | dimensions read (count)` | 11 | 100 % |
| `1 | dimensions that vary, landing gear left out (count)` | 9 | 100 % |
| `1 | dimensions read, landing gear left out (count)` | 10 | 100 % |
| `1 | wing configuration fixed at 80 % (winged architectures)` | 2 | 100 % |
| `1 | wing configuration, winged architectures read` | 6 | 100 % |
| `2 | configurations | A` | 12 | 100 % |
| `2 | effective number 1D | A` | 8.4 | 100 % |
| `2 | effective number 2D | A` | 6.7 | 100 % |
| `2 | largest share | A` | 0.237 | 100 % |
| `2 | configurations | A·W·T` | 57 | 100 % |
| `2 | effective number 1D | A·W·T` | 25.0 | 100 % |
| `2 | effective number 2D | A·W·T` | 16.1 | 100 % |
| `2 | largest share | A·W·T` | 0.127 | 100 % |
| `2 | configurations | A·U` | 46 | 100 % |
| `2 | effective number 1D | A·U` | 31.8 | 100 % |
| `2 | effective number 2D | A·U` | 25.0 | 100 % |
| `2 | largest share | A·U` | 0.085 | 100 % |
| `3 | all designs | 1 share | A` | False | 100 % |
| `3 | all designs | 1 share | A·W·T` | False | 100 % |
| `3 | all designs | 1 share | A·U` | False | 100 % |
| `4 | all designs | 1 share | F` | False | 100 % |
| `3 | all designs | 2 balance | A` | False | 100 % |
| `3 | all designs | 2 balance | A·W·T` | False | 100 % |
| `3 | all designs | 2 balance | A·U` | False | 100 % |
| `4 | all designs | 2 balance | F` | True | 100 % |
| `3 | all designs | 3 disparity | A` | False | 100 % |
| `3 | all designs | 3 disparity | A·W·T` | True | 100 % |
| `3 | all designs | 3 disparity | A·U` | True | 100 % |
| `4 | all designs | 3 disparity | F` | False | 100 % |
| `3 | all designs | all three | A` | False | 100 % |
| `3 | all designs | all three | A·W·T` | False | 100 % |
| `3 | all designs | all three | A·U` | False | 100 % |
| `4 | all designs | all three | F` | False | 100 % |
| `3 | actively protected | 1 share | A` | False | 100 % |
| `3 | actively protected | 1 share | A·W·T` | False | 100 % |
| `3 | actively protected | 1 share | A·U` | False | 100 % |
| `4 | actively protected | 1 share | F` | False | 100 % |
| `3 | actively protected | 2 balance | A` | False | 100 % |
| `3 | actively protected | 2 balance | A·W·T` | False | 100 % |
| `3 | actively protected | 2 balance | A·U` | False | 100 % |
| `4 | actively protected | 2 balance | F` | True | 100 % |
| `3 | actively protected | 3 disparity | A` | False | 100 % |
| `3 | actively protected | 3 disparity | A·W·T` | False | 100 % |
| `3 | actively protected | 3 disparity | A·U` | False | 100 % |
| `4 | actively protected | 3 disparity | F` | False | 100 % |
| `3 | actively protected | all three | A` | False | 100 % |
| `3 | actively protected | all three | A·W·T` | False | 100 % |
| `3 | actively protected | all three | A·U` | False | 100 % |
| `4 | actively protected | all three | F` | False | 100 % |
| `3 | all designs | largest share | A` | 0.348 | 100 % |
| `3 | all designs | 2D 2020-23 | A` | 5.47 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A` | 5.43 | 100 % |
| `3 | all designs | dQ 2020-23 | A` | -0.0184 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A` | -0.0187 | 100 % |
| `3 | all designs | largest share | A·W·T` | 0.222 | 100 % |
| `3 | all designs | 2D 2020-23 | A·W·T` | 11.09 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·W·T` | 10.87 | 100 % |
| `3 | all designs | dQ 2020-23 | A·W·T` | -0.0208 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·W·T` | -0.018 | 100 % |
| `3 | all designs | largest share | A·U` | 0.154 | 100 % |
| `3 | all designs | 2D 2020-23 | A·U` | 15.84 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·U` | 14.98 | 100 % |
| `3 | all designs | dQ 2020-23 | A·U` | -0.0208 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·U` | -0.018 | 100 % |
| `4 | all designs | F share 2020` | 0.449 | 100 % |
| `4 | all designs | F above 50 % in 2020` | False | 100 % |
| `4 | all designs | F share 2021` | 0.528 | 100 % |
| `4 | all designs | F above 50 % in 2021` | True | 100 % |
| `4 | all designs | largest share | F` | 0.528 | 100 % |
| `4 | all designs | 2D 2020-23 | F` | 4.03 | 100 % |
| `4 | all designs | 2D band low 2020-23 | F` | 4.28 | 100 % |
| `4 | all designs | dQ 2020-23 | F` | -0.0184 | 100 % |
| `4 | all designs | dQ band low 2020-23 | F` | -0.0187 | 100 % |
| `3 | actively protected | largest share | A` | 0.37 | 100 % |
| `3 | actively protected | 2D 2020-23 | A` | 5.43 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A` | 5.36 | 100 % |
| `3 | actively protected | dQ 2020-23 | A` | -0.0165 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A` | -0.0201 | 100 % |
| `3 | actively protected | largest share | A·W·T` | 0.254 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·W·T` | 11.35 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·W·T` | 11.09 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·W·T` | -0.0189 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·W·T` | -0.0202 | 100 % |
| `3 | actively protected | largest share | A·U` | 0.17 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·U` | 15.28 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·U` | 15.07 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·U` | -0.0189 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·U` | -0.0202 | 100 % |
| `4 | actively protected | F share 2020` | 0.46299999999999997 | 100 % |
| `4 | actively protected | F above 50 % in 2020` | False | 100 % |
| `4 | actively protected | F share 2021` | 0.542 | 100 % |
| `4 | actively protected | F above 50 % in 2021` | True | 100 % |
| `4 | actively protected | largest share | F` | 0.542 | 100 % |
| `4 | actively protected | 2D 2020-23 | F` | 3.95 | 100 % |
| `4 | actively protected | 2D band low 2020-23 | F` | 4.19 | 100 % |
| `4 | actively protected | dQ 2020-23 | F` | -0.0165 | 100 % |
| `4 | actively protected | dQ band low 2020-23 | F` | -0.0201 | 100 % |
| `8 | F share 2020-23 | North America` | 0.4026 | 100 % |
| `8 | F share 2020-23 | Europe` | 0.5397 | 100 % |
| `8 | F share 2020-23 | Asia-Pacific` | 0.4022 | 100 % |
| `8 | region x F 2020-23, p | all assignees` | 0.1727 | 100 % |
| `8 | region x F 2020-23, p (Holm) | all assignees` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | all assignees` | False | 100 % |
| `8 | region x F 2020-23, p | without the largest assignee` | 0.2309 | 100 % |
| `8 | region x F 2020-23, p (Holm) | without the largest assignee` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | without the largest assignee` | False | 100 % |
| `8 | largest assignee left out` | Bell / Textron | 100 % |
| `5 | rho | SLC` | 0.347 | 100 % |
| `5 | p (Holm) | SLC` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | rho 2016-23 | SLC` | 0.443 | 100 % |
| `5 | p 2016-23 (Holm) | SLC` | 1.0 | 100 % |
| `5 | rho | TP` | -0.839 | 100 % |
| `5 | p (Holm) | TP` | 0.0004397882883079194 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TP` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TP` | True | 100 % |
| `5 | rho 2016-23 | TP` | -0.595 | 100 % |
| `5 | p 2016-23 (Holm) | TP` | 1.0 | 100 % |
| `5 | rho | CVT` | 0.255 | 100 % |
| `5 | p (Holm) | CVT` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | rho 2016-23 | CVT` | 0.476 | 100 % |
| `5 | p 2016-23 (Holm) | CVT` | 1.0 | 100 % |
| `5 | rho | TW` | -0.102 | 100 % |
| `5 | p (Holm) | TW` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | rho 2016-23 | TW` | -0.357 | 100 % |
| `5 | p 2016-23 (Holm) | TW` | 1.0 | 100 % |
| `5 | rho | MR` | 0.151 | 100 % |
| `5 | p (Holm) | MR` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | rho 2016-23 | MR` | -0.515 | 100 % |
| `5 | p 2016-23 (Holm) | MR` | 1.0 | 100 % |
| `5 | rho | TF` | 0.023 | 82 % |
| `5 | p (Holm) | TF` | 1.0 | 82 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TF` | False | 82 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TF` | False | 82 % |
| `5 | rho 2016-23 | TF` | 0.0 | 82 % |
| `5 | p 2016-23 (Holm) | TF` | 1.0 | 82 % |
| `5 | rho | PTC` | 0.483 | 80 % |
| `5 | p (Holm) | PTC` | 0.4654668083517083 | 80 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PTC` | False | 80 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PTC` | False | 80 % |
| `5 | rho 2016-23 | PTC` | 0.275 | 80 % |
| `5 | p 2016-23 (Holm) | PTC` | 1.0 | 80 % |
| `5 | architectures tested` | SLC,TP,CVT,TW,HB,MR,PFV,PTC,TF | 100 % |
| `6 | rho | propulsors on booms in CVT` | 0.24 | 100 % |
| `6 | p (Holm) | propulsors on booms in CVT` | 0.06602576790485062 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors on booms in CVT` | False | 100 % |
| `6 | sign | propulsors on booms in CVT` | 1 | 100 % |
| `6 | rho | ducted in CVT` | -0.05 | 100 % |
| `6 | p (Holm) | ducted in CVT` | 1.0 | 100 % |
| `6 | significant (Holm p < 0.05) | ducted in CVT` | False | 100 % |
| `6 | sign | ducted in CVT` | -1 | 100 % |
| `6 | rho | propulsors in TP` | 0.39 | 100 % |
| `6 | p (Holm) | propulsors in TP` | 2.5137290050465268e-05 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in TP` | True | 100 % |
| `6 | sign | propulsors in TP` | 1 | 100 % |
| `6 | rho | propulsors in CVT` | 0.32 | 100 % |
| `6 | p (Holm) | propulsors in CVT` | 0.0047623463050713195 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in CVT` | True | 100 % |
| `6 | sign | propulsors in CVT` | 1 | 100 % |
| `7 | p | 2016-19` | 0.013341330026632741 | 100 % |
| `7 | p without the largest assignee | 2016-19` | 0.8453599391175057 | 100 % |
| `7 | differ (p < 0.05) | 2016-19` | True | 100 % |
| `7 | differ without the largest (p < 0.05) | 2016-19` | False | 100 % |
| `7 | largest returning assignee | 2016-19` | Bell / Textron | 100 % |
| `7 | p | 2020-23` | 0.05641176436641968 | 100 % |
| `7 | p without the largest assignee | 2020-23` | 0.35886929149080415 | 100 % |
| `7 | differ (p < 0.05) | 2020-23` | False | 100 % |
| `7 | differ without the largest (p < 0.05) | 2020-23` | False | 100 % |
| `7 | largest returning assignee | 2020-23` | Bell / Textron | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | DS` | False | 2 % |
| `5 | falls (rho < 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PFV` | False | 89 % |
| `5 | p (Holm) | DS` | 1.0 | 2 % |
| `5 | p (Holm) | HB` | 1.0 | 100 % |
| `5 | p (Holm) | PFV` | 0.484766748444727 | 89 % |
| `5 | p 2016-23 (Holm) | DS` | 1.0 | 2 % |
| `5 | p 2016-23 (Holm) | HB` | 1.0 | 100 % |
| `5 | p 2016-23 (Holm) | PFV` | 1.0 | 89 % |
| `5 | rho 2016-23 | DS` | 0.071 | 2 % |
| `5 | rho 2016-23 | HB` | -0.515 | 100 % |
| `5 | rho 2016-23 | PFV` | 0.381 | 89 % |
| `5 | rho | DS` | 0.056 | 2 % |
| `5 | rho | HB` | -0.052 | 100 % |
| `5 | rho | PFV` | 0.465 | 89 % |
| `5 | rises (rho > 0, Holm p < 0.05) | DS` | False | 2 % |
| `5 | rises (rho > 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PFV` | False | 89 % |

##### `reliability_replicas_10pc_1000perms.csv` (181.7 KB)



120 rows · 228 columns

| column | example | filled |
|---|---|---|
| `replica` | 0 | 100 % |
| `codes changed` | 2259 | 100 % |
| `designs changed` | 587 | 100 % |
| `redraws` | 0 | 100 % |
| `designs redrawn` | 0 | 100 % |
| `designs kept after 20 redraws` | 0 | 100 % |
| `values with no allowed alternative` | 128 | 100 % |
| `architecture labels changed` | 58 | 100 % |
| `designs` | 619 | 100 % |
| `seconds` | 252.7 | 100 % |
| `designs analysed` | 619 | 100 % |
| `1 | top share | number of wings (winged designs)` | 0.64 | 100 % |
| `1 | varies (under 80 %) | number of wings (winged designs)` | True | 100 % |
| `1 | top share | tail type` | 0.27 | 100 % |
| `1 | varies (under 80 %) | tail type` | True | 100 % |
| `1 | top share | fuselage motion hover to cruise` | 0.77 | 100 % |
| `1 | varies (under 80 %) | fuselage motion hover to cruise` | True | 100 % |
| `1 | top share | wing configuration` | 0.79 | 100 % |
| `1 | varies (under 80 %) | wing configuration` | True | 100 % |
| `1 | top share | landing-gear type` | 0.61 | 100 % |
| `1 | varies (under 80 %) | landing-gear type` | True | 100 % |
| `1 | top share | left-right symmetry` | 0.86 | 100 % |
| `1 | varies (under 80 %) | left-right symmetry` | False | 100 % |
| `1 | top share | fuselage shape` | 0.59 | 100 % |
| `1 | varies (under 80 %) | fuselage shape` | True | 100 % |
| `1 | top share | booms present` | 0.54 | 100 % |
| `1 | varies (under 80 %) | booms present` | True | 100 % |
| `1 | top share | propulsor units per aircraft (band)` | 0.23 | 100 % |
| `1 | varies (under 80 %) | propulsor units per aircraft (band)` | True | 100 % |
| `1 | top share | places carrying propulsor units per aircraft` | 0.47 | 100 % |
| `1 | varies (under 80 %) | places carrying propulsor units per aircraft` | True | 100 % |
| `1 | top share | propulsor enclosure (any ducted)` | 0.5 | 100 % |
| `1 | varies (under 80 %) | propulsor enclosure (any ducted)` | True | 100 % |
| `1 | dimensions that vary (count)` | 10 | 100 % |
| `1 | dimensions read (count)` | 11 | 100 % |
| `1 | dimensions that vary, landing gear left out (count)` | 9 | 100 % |
| `1 | dimensions read, landing gear left out (count)` | 10 | 100 % |
| `1 | wing configuration fixed at 80 % (winged architectures)` | 2 | 100 % |
| `1 | wing configuration, winged architectures read` | 6 | 100 % |
| `2 | configurations | A` | 12 | 100 % |
| `2 | effective number 1D | A` | 8.4 | 100 % |
| `2 | effective number 2D | A` | 6.7 | 100 % |
| `2 | largest share | A` | 0.237 | 100 % |
| `2 | configurations | A·W·T` | 57 | 100 % |
| `2 | effective number 1D | A·W·T` | 25.0 | 100 % |
| `2 | effective number 2D | A·W·T` | 16.1 | 100 % |
| `2 | largest share | A·W·T` | 0.127 | 100 % |
| `2 | configurations | A·U` | 46 | 100 % |
| `2 | effective number 1D | A·U` | 31.8 | 100 % |
| `2 | effective number 2D | A·U` | 25.0 | 100 % |
| `2 | largest share | A·U` | 0.085 | 100 % |
| `3 | all designs | 1 share | A` | False | 100 % |
| `3 | all designs | 1 share | A·W·T` | False | 100 % |
| `3 | all designs | 1 share | A·U` | False | 100 % |
| `4 | all designs | 1 share | F` | False | 100 % |
| `3 | all designs | 2 balance | A` | False | 100 % |
| `3 | all designs | 2 balance | A·W·T` | False | 100 % |
| `3 | all designs | 2 balance | A·U` | False | 100 % |
| `4 | all designs | 2 balance | F` | True | 100 % |
| `3 | all designs | 3 disparity | A` | False | 100 % |
| `3 | all designs | 3 disparity | A·W·T` | True | 100 % |
| `3 | all designs | 3 disparity | A·U` | True | 100 % |
| `4 | all designs | 3 disparity | F` | False | 100 % |
| `3 | all designs | all three | A` | False | 100 % |
| `3 | all designs | all three | A·W·T` | False | 100 % |
| `3 | all designs | all three | A·U` | False | 100 % |
| `4 | all designs | all three | F` | False | 100 % |
| `3 | actively protected | 1 share | A` | False | 100 % |
| `3 | actively protected | 1 share | A·W·T` | False | 100 % |
| `3 | actively protected | 1 share | A·U` | False | 100 % |
| `4 | actively protected | 1 share | F` | False | 100 % |
| `3 | actively protected | 2 balance | A` | False | 100 % |
| `3 | actively protected | 2 balance | A·W·T` | False | 100 % |
| `3 | actively protected | 2 balance | A·U` | False | 100 % |
| `4 | actively protected | 2 balance | F` | True | 100 % |
| `3 | actively protected | 3 disparity | A` | False | 100 % |
| `3 | actively protected | 3 disparity | A·W·T` | False | 100 % |
| `3 | actively protected | 3 disparity | A·U` | False | 100 % |
| `4 | actively protected | 3 disparity | F` | False | 100 % |
| `3 | actively protected | all three | A` | False | 100 % |
| `3 | actively protected | all three | A·W·T` | False | 100 % |
| `3 | actively protected | all three | A·U` | False | 100 % |
| `4 | actively protected | all three | F` | False | 100 % |
| `3 | all designs | largest share | A` | 0.348 | 100 % |
| `3 | all designs | 2D 2020-23 | A` | 5.47 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A` | 5.41 | 100 % |
| `3 | all designs | dQ 2020-23 | A` | -0.0184 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A` | -0.0186 | 100 % |
| `3 | all designs | largest share | A·W·T` | 0.222 | 100 % |
| `3 | all designs | 2D 2020-23 | A·W·T` | 11.09 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·W·T` | 10.86 | 100 % |
| `3 | all designs | dQ 2020-23 | A·W·T` | -0.0208 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·W·T` | -0.0193 | 100 % |
| `3 | all designs | largest share | A·U` | 0.154 | 100 % |
| `3 | all designs | 2D 2020-23 | A·U` | 15.84 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·U` | 14.97 | 100 % |
| `3 | all designs | dQ 2020-23 | A·U` | -0.0208 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·U` | -0.0193 | 100 % |
| `4 | all designs | F share 2020` | 0.449 | 100 % |
| `4 | all designs | F above 50 % in 2020` | False | 100 % |
| `4 | all designs | F share 2021` | 0.528 | 100 % |
| `4 | all designs | F above 50 % in 2021` | True | 100 % |
| `4 | all designs | largest share | F` | 0.528 | 100 % |
| `4 | all designs | 2D 2020-23 | F` | 4.03 | 100 % |
| `4 | all designs | 2D band low 2020-23 | F` | 4.28 | 100 % |
| `4 | all designs | dQ 2020-23 | F` | -0.0184 | 100 % |
| `4 | all designs | dQ band low 2020-23 | F` | -0.0186 | 100 % |
| `3 | actively protected | largest share | A` | 0.37 | 100 % |
| `3 | actively protected | 2D 2020-23 | A` | 5.43 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A` | 5.34 | 100 % |
| `3 | actively protected | dQ 2020-23 | A` | -0.0165 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A` | -0.0195 | 100 % |
| `3 | actively protected | largest share | A·W·T` | 0.254 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·W·T` | 11.35 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·W·T` | 11.15 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·W·T` | -0.0189 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·W·T` | -0.02 | 100 % |
| `3 | actively protected | largest share | A·U` | 0.17 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·U` | 15.28 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·U` | 15.06 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·U` | -0.0189 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·U` | -0.02 | 100 % |
| `4 | actively protected | F share 2020` | 0.46299999999999997 | 100 % |
| `4 | actively protected | F above 50 % in 2020` | False | 100 % |
| `4 | actively protected | F share 2021` | 0.542 | 100 % |
| `4 | actively protected | F above 50 % in 2021` | True | 100 % |
| `4 | actively protected | largest share | F` | 0.542 | 100 % |
| `4 | actively protected | 2D 2020-23 | F` | 3.95 | 100 % |
| `4 | actively protected | 2D band low 2020-23 | F` | 4.16 | 100 % |
| `4 | actively protected | dQ 2020-23 | F` | -0.0165 | 100 % |
| `4 | actively protected | dQ band low 2020-23 | F` | -0.0195 | 100 % |
| `8 | F share 2020-23 | North America` | 0.4026 | 100 % |
| `8 | F share 2020-23 | Europe` | 0.5397 | 100 % |
| `8 | F share 2020-23 | Asia-Pacific` | 0.4022 | 100 % |
| `8 | region x F 2020-23, p | all assignees` | 0.1727 | 100 % |
| `8 | region x F 2020-23, p (Holm) | all assignees` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | all assignees` | False | 100 % |
| `8 | region x F 2020-23, p | without the largest assignee` | 0.2309 | 100 % |
| `8 | region x F 2020-23, p (Holm) | without the largest assignee` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | without the largest assignee` | False | 100 % |
| `8 | largest assignee left out` | Bell / Textron | 100 % |
| `5 | rho | SLC` | 0.347 | 100 % |
| `5 | p (Holm) | SLC` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | rho 2016-23 | SLC` | 0.443 | 100 % |
| `5 | p 2016-23 (Holm) | SLC` | 1.0 | 100 % |
| `5 | rho | TP` | -0.839 | 100 % |
| `5 | p (Holm) | TP` | 0.0004397882883079194 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TP` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TP` | True | 100 % |
| `5 | rho 2016-23 | TP` | -0.595 | 100 % |
| `5 | p 2016-23 (Holm) | TP` | 1.0 | 100 % |
| `5 | rho | CVT` | 0.255 | 100 % |
| `5 | p (Holm) | CVT` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | rho 2016-23 | CVT` | 0.476 | 100 % |
| `5 | p 2016-23 (Holm) | CVT` | 1.0 | 100 % |
| `5 | rho | TW` | -0.102 | 100 % |
| `5 | p (Holm) | TW` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | rho 2016-23 | TW` | -0.357 | 100 % |
| `5 | p 2016-23 (Holm) | TW` | 1.0 | 100 % |
| `5 | rho | MR` | 0.151 | 100 % |
| `5 | p (Holm) | MR` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | rho 2016-23 | MR` | -0.515 | 100 % |
| `5 | p 2016-23 (Holm) | MR` | 1.0 | 100 % |
| `5 | rho | TF` | 0.023 | 82 % |
| `5 | p (Holm) | TF` | 1.0 | 82 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TF` | False | 82 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TF` | False | 82 % |
| `5 | rho 2016-23 | TF` | 0.0 | 82 % |
| `5 | p 2016-23 (Holm) | TF` | 1.0 | 82 % |
| `5 | rho | PTC` | 0.483 | 80 % |
| `5 | p (Holm) | PTC` | 0.4654668083517083 | 80 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PTC` | False | 80 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PTC` | False | 80 % |
| `5 | rho 2016-23 | PTC` | 0.275 | 80 % |
| `5 | p 2016-23 (Holm) | PTC` | 1.0 | 80 % |
| `5 | architectures tested` | SLC,TP,CVT,TW,HB,MR,PFV,PTC,TF | 100 % |
| `6 | rho | propulsors on booms in CVT` | 0.24 | 100 % |
| `6 | p (Holm) | propulsors on booms in CVT` | 0.06602576790485062 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors on booms in CVT` | False | 100 % |
| `6 | sign | propulsors on booms in CVT` | 1 | 100 % |
| `6 | rho | ducted in CVT` | -0.05 | 100 % |
| `6 | p (Holm) | ducted in CVT` | 1.0 | 100 % |
| `6 | significant (Holm p < 0.05) | ducted in CVT` | False | 100 % |
| `6 | sign | ducted in CVT` | -1 | 100 % |
| `6 | rho | propulsors in TP` | 0.39 | 100 % |
| `6 | p (Holm) | propulsors in TP` | 2.5137290050465268e-05 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in TP` | True | 100 % |
| `6 | sign | propulsors in TP` | 1 | 100 % |
| `6 | rho | propulsors in CVT` | 0.32 | 100 % |
| `6 | p (Holm) | propulsors in CVT` | 0.0047623463050713195 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in CVT` | True | 100 % |
| `6 | sign | propulsors in CVT` | 1 | 100 % |
| `7 | p | 2016-19` | 0.013341330026632741 | 100 % |
| `7 | p without the largest assignee | 2016-19` | 0.8453599391175057 | 100 % |
| `7 | differ (p < 0.05) | 2016-19` | True | 100 % |
| `7 | differ without the largest (p < 0.05) | 2016-19` | False | 100 % |
| `7 | largest returning assignee | 2016-19` | Bell / Textron | 100 % |
| `7 | p | 2020-23` | 0.05641176436641968 | 100 % |
| `7 | p without the largest assignee | 2020-23` | 0.35886929149080415 | 100 % |
| `7 | differ (p < 0.05) | 2020-23` | False | 100 % |
| `7 | differ without the largest (p < 0.05) | 2020-23` | False | 100 % |
| `7 | largest returning assignee | 2020-23` | Bell / Textron | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | DS` | False | 2 % |
| `5 | falls (rho < 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PFV` | False | 89 % |
| `5 | p (Holm) | DS` | 1.0 | 2 % |
| `5 | p (Holm) | HB` | 1.0 | 100 % |
| `5 | p (Holm) | PFV` | 0.484766748444727 | 89 % |
| `5 | p 2016-23 (Holm) | DS` | 1.0 | 2 % |
| `5 | p 2016-23 (Holm) | HB` | 1.0 | 100 % |
| `5 | p 2016-23 (Holm) | PFV` | 1.0 | 89 % |
| `5 | rho 2016-23 | DS` | 0.071 | 2 % |
| `5 | rho 2016-23 | HB` | -0.515 | 100 % |
| `5 | rho 2016-23 | PFV` | 0.381 | 89 % |
| `5 | rho | DS` | 0.056 | 2 % |
| `5 | rho | HB` | -0.052 | 100 % |
| `5 | rho | PFV` | 0.465 | 89 % |
| `5 | rises (rho > 0, Holm p < 0.05) | DS` | False | 2 % |
| `5 | rises (rho > 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PFV` | False | 89 % |

##### `reliability_replicas_15pc_10000perms.csv` (183.9 KB)



120 rows · 234 columns

| column | example | filled |
|---|---|---|
| `replica` | 0 | 100 % |
| `codes changed` | 3368 | 100 % |
| `designs changed` | 596 | 100 % |
| `redraws` | 0 | 100 % |
| `designs redrawn` | 0 | 100 % |
| `designs kept after 20 redraws` | 0 | 100 % |
| `values with no allowed alternative` | 180 | 100 % |
| `architecture labels changed` | 92 | 100 % |
| `designs` | 619 | 100 % |
| `seconds` | 3782.0 | 100 % |
| `designs analysed` | 619 | 100 % |
| `1 | top share | number of wings (winged designs)` | 0.62 | 100 % |
| `1 | varies (under 80 %) | number of wings (winged designs)` | True | 100 % |
| `1 | top share | tail type` | 0.25 | 100 % |
| `1 | varies (under 80 %) | tail type` | True | 100 % |
| `1 | top share | fuselage motion hover to cruise` | 0.73 | 100 % |
| `1 | varies (under 80 %) | fuselage motion hover to cruise` | True | 100 % |
| `1 | top share | wing configuration` | 0.76 | 100 % |
| `1 | varies (under 80 %) | wing configuration` | True | 100 % |
| `1 | top share | landing-gear type` | 0.58 | 100 % |
| `1 | varies (under 80 %) | landing-gear type` | True | 100 % |
| `1 | top share | left-right symmetry` | 0.83 | 100 % |
| `1 | varies (under 80 %) | left-right symmetry` | False | 100 % |
| `1 | top share | fuselage shape` | 0.55 | 100 % |
| `1 | varies (under 80 %) | fuselage shape` | True | 100 % |
| `1 | top share | booms present` | 0.54 | 100 % |
| `1 | varies (under 80 %) | booms present` | True | 100 % |
| `1 | top share | propulsor units per aircraft (band)` | 0.25 | 100 % |
| `1 | varies (under 80 %) | propulsor units per aircraft (band)` | True | 100 % |
| `1 | top share | places carrying propulsor units per aircraft` | 0.47 | 100 % |
| `1 | varies (under 80 %) | places carrying propulsor units per aircraft` | True | 100 % |
| `1 | top share | propulsor enclosure (any ducted)` | 0.53 | 100 % |
| `1 | varies (under 80 %) | propulsor enclosure (any ducted)` | True | 100 % |
| `1 | dimensions that vary (count)` | 10 | 100 % |
| `1 | dimensions read (count)` | 11 | 100 % |
| `1 | dimensions that vary, landing gear left out (count)` | 9 | 100 % |
| `1 | dimensions read, landing gear left out (count)` | 10 | 100 % |
| `1 | wing configuration fixed at 80 % (winged architectures)` | 1 | 100 % |
| `1 | wing configuration, winged architectures read` | 6 | 100 % |
| `2 | configurations | A` | 12 | 100 % |
| `2 | effective number 1D | A` | 8.8 | 100 % |
| `2 | effective number 2D | A` | 7.2 | 100 % |
| `2 | largest share | A` | 0.218 | 100 % |
| `2 | configurations | A·W·T` | 50 | 100 % |
| `2 | effective number 1D | A·W·T` | 26.8 | 100 % |
| `2 | effective number 2D | A·W·T` | 19.1 | 100 % |
| `2 | largest share | A·W·T` | 0.12 | 100 % |
| `2 | configurations | A·U` | 47 | 100 % |
| `2 | effective number 1D | A·U` | 30.9 | 100 % |
| `2 | effective number 2D | A·U` | 23.1 | 100 % |
| `2 | largest share | A·U` | 0.093 | 100 % |
| `3 | all designs | 1 share | A` | False | 100 % |
| `3 | all designs | 1 share | A·W·T` | False | 100 % |
| `3 | all designs | 1 share | A·U` | False | 100 % |
| `4 | all designs | 1 share | F` | False | 100 % |
| `3 | all designs | 2 balance | A` | True | 100 % |
| `3 | all designs | 2 balance | A·W·T` | False | 100 % |
| `3 | all designs | 2 balance | A·U` | False | 100 % |
| `4 | all designs | 2 balance | F` | True | 100 % |
| `3 | all designs | 3 disparity | A` | False | 100 % |
| `3 | all designs | 3 disparity | A·W·T` | False | 100 % |
| `3 | all designs | 3 disparity | A·U` | False | 100 % |
| `4 | all designs | 3 disparity | F` | False | 100 % |
| `3 | all designs | all three | A` | False | 100 % |
| `3 | all designs | all three | A·W·T` | False | 100 % |
| `3 | all designs | all three | A·U` | False | 100 % |
| `4 | all designs | all three | F` | False | 100 % |
| `3 | actively protected | 1 share | A` | False | 100 % |
| `3 | actively protected | 1 share | A·W·T` | False | 100 % |
| `3 | actively protected | 1 share | A·U` | False | 100 % |
| `4 | actively protected | 1 share | F` | False | 100 % |
| `3 | actively protected | 2 balance | A` | True | 100 % |
| `3 | actively protected | 2 balance | A·W·T` | False | 100 % |
| `3 | actively protected | 2 balance | A·U` | False | 100 % |
| `4 | actively protected | 2 balance | F` | True | 100 % |
| `3 | actively protected | 3 disparity | A` | False | 100 % |
| `3 | actively protected | 3 disparity | A·W·T` | False | 100 % |
| `3 | actively protected | 3 disparity | A·U` | False | 100 % |
| `4 | actively protected | 3 disparity | F` | False | 100 % |
| `3 | actively protected | all three | A` | False | 100 % |
| `3 | actively protected | all three | A·W·T` | False | 100 % |
| `3 | actively protected | all three | A·U` | False | 100 % |
| `4 | actively protected | all three | F` | False | 100 % |
| `3 | all designs | largest share | A` | 0.319 | 100 % |
| `3 | all designs | 2D 2020-23 | A` | 5.7 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A` | 5.81 | 100 % |
| `3 | all designs | dQ 2020-23 | A` | -0.0133 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A` | -0.0179 | 100 % |
| `3 | all designs | largest share | A·W·T` | 0.191 | 100 % |
| `3 | all designs | 2D 2020-23 | A·W·T` | 13.04 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·W·T` | 12.35 | 100 % |
| `3 | all designs | dQ 2020-23 | A·W·T` | -0.0107 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·W·T` | -0.0174 | 100 % |
| `3 | all designs | largest share | A·U` | 0.191 | 100 % |
| `3 | all designs | 2D 2020-23 | A·U` | 15.79 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·U` | 14.09 | 100 % |
| `3 | all designs | dQ 2020-23 | A·U` | -0.0107 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·U` | -0.0169 | 100 % |
| `4 | all designs | F share 2020` | 0.391 | 100 % |
| `4 | all designs | F above 50 % in 2020` | False | 100 % |
| `4 | all designs | F share 2021` | 0.41700000000000004 | 100 % |
| `4 | all designs | F above 50 % in 2021` | False | 100 % |
| `4 | all designs | largest share | F` | 0.41700000000000004 | 100 % |
| `4 | all designs | 2D 2020-23 | F` | 4.53 | 100 % |
| `4 | all designs | 2D band low 2020-23 | F` | 4.86 | 100 % |
| `4 | all designs | dQ 2020-23 | F` | -0.0133 | 100 % |
| `4 | all designs | dQ band low 2020-23 | F` | -0.0179 | 100 % |
| `3 | actively protected | largest share | A` | 0.35200000000000004 | 100 % |
| `3 | actively protected | 2D 2020-23 | A` | 5.57 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A` | 5.81 | 100 % |
| `3 | actively protected | dQ 2020-23 | A` | -0.0153 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A` | -0.0193 | 100 % |
| `3 | actively protected | largest share | A·W·T` | 0.188 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·W·T` | 13.47 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·W·T` | 12.49 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·W·T` | -0.0132 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·W·T` | -0.0193 | 100 % |
| `3 | actively protected | largest share | A·U` | 0.16699999999999998 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·U` | 15.66 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·U` | 14.05 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·U` | -0.0132 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·U` | -0.0186 | 100 % |
| `4 | actively protected | F share 2020` | 0.426 | 100 % |
| `4 | actively protected | F above 50 % in 2020` | False | 100 % |
| `4 | actively protected | F share 2021` | 0.424 | 100 % |
| `4 | actively protected | F above 50 % in 2021` | False | 100 % |
| `4 | actively protected | largest share | F` | 0.426 | 100 % |
| `4 | actively protected | 2D 2020-23 | F` | 4.39 | 100 % |
| `4 | actively protected | 2D band low 2020-23 | F` | 4.85 | 100 % |
| `4 | actively protected | dQ 2020-23 | F` | -0.0153 | 100 % |
| `4 | actively protected | dQ band low 2020-23 | F` | -0.0193 | 100 % |
| `8 | F share 2020-23 | North America` | 0.3896 | 100 % |
| `8 | F share 2020-23 | Europe` | 0.4444 | 100 % |
| `8 | F share 2020-23 | Asia-Pacific` | 0.3587 | 100 % |
| `8 | region x F 2020-23, p | all assignees` | 0.5608 | 100 % |
| `8 | region x F 2020-23, p (Holm) | all assignees` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | all assignees` | False | 100 % |
| `8 | region x F 2020-23, p | without the largest assignee` | 0.4843 | 100 % |
| `8 | region x F 2020-23, p (Holm) | without the largest assignee` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | without the largest assignee` | False | 100 % |
| `8 | largest assignee left out` | Bell / Textron | 100 % |
| `5 | rho | SLC` | 0.364 | 100 % |
| `5 | p (Holm) | SLC` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | rho 2016-23 | SLC` | 0.802 | 100 % |
| `5 | p 2016-23 (Holm) | SLC` | 0.14886650520609468 | 100 % |
| `5 | rho | TP` | -0.511 | 100 % |
| `5 | p (Holm) | TP` | 0.38920513858183214 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TP` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TP` | False | 100 % |
| `5 | rho 2016-23 | TP` | -0.238 | 100 % |
| `5 | p 2016-23 (Holm) | TP` | 1.0 | 100 % |
| `5 | rho | CVT` | 0.123 | 100 % |
| `5 | p (Holm) | CVT` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | rho 2016-23 | CVT` | 0.429 | 100 % |
| `5 | p 2016-23 (Holm) | CVT` | 1.0 | 100 % |
| `5 | rho | TW` | -0.3 | 100 % |
| `5 | p (Holm) | TW` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | rho 2016-23 | TW` | -0.595 | 100 % |
| `5 | p 2016-23 (Holm) | TW` | 0.9562384491103407 | 100 % |
| `5 | rho | MR` | 0.108 | 100 % |
| `5 | p (Holm) | MR` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | rho 2016-23 | MR` | -0.476 | 100 % |
| `5 | p 2016-23 (Holm) | MR` | 1.0 | 100 % |
| `5 | rho | TF` | -0.103 | 60 % |
| `5 | p (Holm) | TF` | 1.0 | 60 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TF` | False | 60 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TF` | False | 60 % |
| `5 | rho 2016-23 | TF` | -0.491 | 60 % |
| `5 | p 2016-23 (Holm) | TF` | 1.0 | 60 % |
| `5 | rho | PTC` | 0.371 | 55 % |
| `5 | p (Holm) | PTC` | 1.0 | 55 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PTC` | False | 55 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PTC` | False | 55 % |
| `5 | rho 2016-23 | PTC` | -0.252 | 55 % |
| `5 | p 2016-23 (Holm) | PTC` | 1.0 | 55 % |
| `5 | architectures tested` | SLC,TP,CVT,HB,TW,MR,PFV,DS,TF | 100 % |
| `6 | rho | propulsors on booms in CVT` | 0.23 | 100 % |
| `6 | p (Holm) | propulsors on booms in CVT` | 0.11020073251739929 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors on booms in CVT` | False | 100 % |
| `6 | sign | propulsors on booms in CVT` | 1 | 100 % |
| `6 | rho | ducted in CVT` | -0.1 | 100 % |
| `6 | p (Holm) | ducted in CVT` | 0.7155068732636771 | 100 % |
| `6 | significant (Holm p < 0.05) | ducted in CVT` | False | 100 % |
| `6 | sign | ducted in CVT` | -1 | 100 % |
| `6 | rho | propulsors in TP` | 0.35 | 100 % |
| `6 | p (Holm) | propulsors in TP` | 0.0001596677292855264 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in TP` | True | 100 % |
| `6 | sign | propulsors in TP` | 1 | 100 % |
| `6 | rho | propulsors in CVT` | 0.25 | 100 % |
| `6 | p (Holm) | propulsors in CVT` | 0.046695270352150875 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in CVT` | True | 100 % |
| `6 | sign | propulsors in CVT` | 1 | 100 % |
| `7 | p | 2016-19` | 0.019947011073874355 | 100 % |
| `7 | p without the largest assignee | 2016-19` | 0.687469825621305 | 100 % |
| `7 | differ (p < 0.05) | 2016-19` | True | 100 % |
| `7 | differ without the largest (p < 0.05) | 2016-19` | False | 100 % |
| `7 | largest returning assignee | 2016-19` | Bell / Textron | 100 % |
| `7 | p | 2020-23` | 0.17209662836205736 | 100 % |
| `7 | p without the largest assignee | 2020-23` | 0.602882289356927 | 100 % |
| `7 | differ (p < 0.05) | 2020-23` | False | 100 % |
| `7 | differ without the largest (p < 0.05) | 2020-23` | False | 100 % |
| `7 | largest returning assignee | 2020-23` | Bell / Textron | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | DS` | False | 22 % |
| `5 | falls (rho < 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PFV` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SRW` | False | 2 % |
| `5 | p (Holm) | DS` | 0.866480164340293 | 22 % |
| `5 | p (Holm) | HB` | 1.0 | 100 % |
| `5 | p (Holm) | PFV` | 1.0 | 100 % |
| `5 | p (Holm) | SRW` | 1.0 | 2 % |
| `5 | p 2016-23 (Holm) | DS` | 1.0 | 22 % |
| `5 | p 2016-23 (Holm) | HB` | 1.0 | 100 % |
| `5 | p 2016-23 (Holm) | PFV` | 1.0 | 100 % |
| `5 | p 2016-23 (Holm) | SRW` | 1.0 | 2 % |
| `5 | rho 2016-23 | DS` | 0.31 | 22 % |
| `5 | rho 2016-23 | HB` | -0.419 | 100 % |
| `5 | rho 2016-23 | PFV` | -0.024 | 100 % |
| `5 | rho 2016-23 | SRW` | 0.072 | 2 % |
| `5 | rho | DS` | 0.417 | 22 % |
| `5 | rho | HB` | -0.028 | 100 % |
| `5 | rho | PFV` | -0.094 | 100 % |
| `5 | rho | SRW` | 0.399 | 2 % |
| `5 | rises (rho > 0, Holm p < 0.05) | DS` | False | 22 % |
| `5 | rises (rho > 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PFV` | False | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SRW` | False | 2 % |

##### `reliability_replicas_20pc_10000perms.csv` (184.6 KB)



120 rows · 234 columns

| column | example | filled |
|---|---|---|
| `replica` | 0 | 100 % |
| `codes changed` | 4497 | 100 % |
| `designs changed` | 607 | 100 % |
| `redraws` | 0 | 100 % |
| `designs redrawn` | 0 | 100 % |
| `designs kept after 20 redraws` | 0 | 100 % |
| `values with no allowed alternative` | 215 | 100 % |
| `architecture labels changed` | 116 | 100 % |
| `designs` | 619 | 100 % |
| `seconds` | 2203.5 | 100 % |
| `designs analysed` | 619 | 100 % |
| `1 | top share | number of wings (winged designs)` | 0.58 | 100 % |
| `1 | varies (under 80 %) | number of wings (winged designs)` | True | 100 % |
| `1 | top share | tail type` | 0.26 | 100 % |
| `1 | varies (under 80 %) | tail type` | True | 100 % |
| `1 | top share | fuselage motion hover to cruise` | 0.7 | 100 % |
| `1 | varies (under 80 %) | fuselage motion hover to cruise` | True | 100 % |
| `1 | top share | wing configuration` | 0.7 | 100 % |
| `1 | varies (under 80 %) | wing configuration` | True | 100 % |
| `1 | top share | landing-gear type` | 0.56 | 100 % |
| `1 | varies (under 80 %) | landing-gear type` | True | 100 % |
| `1 | top share | left-right symmetry` | 0.76 | 100 % |
| `1 | varies (under 80 %) | left-right symmetry` | True | 100 % |
| `1 | top share | fuselage shape` | 0.55 | 100 % |
| `1 | varies (under 80 %) | fuselage shape` | True | 100 % |
| `1 | top share | booms present` | 0.54 | 100 % |
| `1 | varies (under 80 %) | booms present` | True | 100 % |
| `1 | top share | propulsor units per aircraft (band)` | 0.26 | 100 % |
| `1 | varies (under 80 %) | propulsor units per aircraft (band)` | True | 100 % |
| `1 | top share | places carrying propulsor units per aircraft` | 0.49 | 100 % |
| `1 | varies (under 80 %) | places carrying propulsor units per aircraft` | True | 100 % |
| `1 | top share | propulsor enclosure (any ducted)` | 0.6 | 100 % |
| `1 | varies (under 80 %) | propulsor enclosure (any ducted)` | True | 100 % |
| `1 | dimensions that vary (count)` | 11 | 100 % |
| `1 | dimensions read (count)` | 11 | 100 % |
| `1 | dimensions that vary, landing gear left out (count)` | 10 | 100 % |
| `1 | dimensions read, landing gear left out (count)` | 10 | 100 % |
| `1 | wing configuration fixed at 80 % (winged architectures)` | 1 | 100 % |
| `1 | wing configuration, winged architectures read` | 7 | 100 % |
| `2 | configurations | A` | 12 | 100 % |
| `2 | effective number 1D | A` | 9.2 | 100 % |
| `2 | effective number 2D | A` | 7.7 | 100 % |
| `2 | largest share | A` | 0.202 | 100 % |
| `2 | configurations | A·W·T` | 56 | 100 % |
| `2 | effective number 1D | A·W·T` | 29.0 | 100 % |
| `2 | effective number 2D | A·W·T` | 20.6 | 100 % |
| `2 | largest share | A·W·T` | 0.104 | 100 % |
| `2 | configurations | A·U` | 49 | 100 % |
| `2 | effective number 1D | A·U` | 31.0 | 100 % |
| `2 | effective number 2D | A·U` | 22.5 | 100 % |
| `2 | largest share | A·U` | 0.089 | 100 % |
| `3 | all designs | 1 share | A` | False | 100 % |
| `3 | all designs | 1 share | A·W·T` | False | 100 % |
| `3 | all designs | 1 share | A·U` | False | 100 % |
| `4 | all designs | 1 share | F` | False | 100 % |
| `3 | all designs | 2 balance | A` | True | 100 % |
| `3 | all designs | 2 balance | A·W·T` | False | 100 % |
| `3 | all designs | 2 balance | A·U` | False | 100 % |
| `4 | all designs | 2 balance | F` | True | 100 % |
| `3 | all designs | 3 disparity | A` | False | 100 % |
| `3 | all designs | 3 disparity | A·W·T` | False | 100 % |
| `3 | all designs | 3 disparity | A·U` | False | 100 % |
| `4 | all designs | 3 disparity | F` | False | 100 % |
| `3 | all designs | all three | A` | False | 100 % |
| `3 | all designs | all three | A·W·T` | False | 100 % |
| `3 | all designs | all three | A·U` | False | 100 % |
| `4 | all designs | all three | F` | False | 100 % |
| `3 | actively protected | 1 share | A` | False | 100 % |
| `3 | actively protected | 1 share | A·W·T` | False | 100 % |
| `3 | actively protected | 1 share | A·U` | False | 100 % |
| `4 | actively protected | 1 share | F` | False | 100 % |
| `3 | actively protected | 2 balance | A` | True | 100 % |
| `3 | actively protected | 2 balance | A·W·T` | False | 100 % |
| `3 | actively protected | 2 balance | A·U` | False | 100 % |
| `4 | actively protected | 2 balance | F` | True | 100 % |
| `3 | actively protected | 3 disparity | A` | False | 100 % |
| `3 | actively protected | 3 disparity | A·W·T` | False | 100 % |
| `3 | actively protected | 3 disparity | A·U` | False | 100 % |
| `4 | actively protected | 3 disparity | F` | False | 100 % |
| `3 | actively protected | all three | A` | False | 100 % |
| `3 | actively protected | all three | A·W·T` | False | 100 % |
| `3 | actively protected | all three | A·U` | False | 100 % |
| `4 | actively protected | all three | F` | False | 100 % |
| `3 | all designs | largest share | A` | 0.304 | 100 % |
| `3 | all designs | 2D 2020-23 | A` | 6.07 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A` | 6.17 | 100 % |
| `3 | all designs | dQ 2020-23 | A` | 0.0034 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A` | -0.0144 | 100 % |
| `3 | all designs | largest share | A·W·T` | 0.235 | 100 % |
| `3 | all designs | 2D 2020-23 | A·W·T` | 13.96 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·W·T` | 13.06 | 100 % |
| `3 | all designs | dQ 2020-23 | A·W·T` | 0.0059 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·W·T` | -0.0151 | 100 % |
| `3 | all designs | largest share | A·U` | 0.17600000000000002 | 100 % |
| `3 | all designs | 2D 2020-23 | A·U` | 15.66 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·U` | 13.83 | 100 % |
| `3 | all designs | dQ 2020-23 | A·U` | 0.0059 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·U` | -0.0148 | 100 % |
| `4 | all designs | F share 2020` | 0.377 | 100 % |
| `4 | all designs | F above 50 % in 2020` | False | 100 % |
| `4 | all designs | F share 2021` | 0.444 | 100 % |
| `4 | all designs | F above 50 % in 2021` | False | 100 % |
| `4 | all designs | largest share | F` | 0.444 | 100 % |
| `4 | all designs | 2D 2020-23 | F` | 4.99 | 100 % |
| `4 | all designs | 2D band low 2020-23 | F` | 5.23 | 100 % |
| `4 | all designs | dQ 2020-23 | F` | 0.0034 | 100 % |
| `4 | all designs | dQ band low 2020-23 | F` | -0.0144 | 100 % |
| `3 | actively protected | largest share | A` | 0.322 | 100 % |
| `3 | actively protected | 2D 2020-23 | A` | 6.04 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A` | 6.13 | 100 % |
| `3 | actively protected | dQ 2020-23 | A` | 0.0035 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A` | -0.0159 | 100 % |
| `3 | actively protected | largest share | A·W·T` | 0.172 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·W·T` | 14.39 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·W·T` | 13.22 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·W·T` | 0.0056 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·W·T` | -0.0169 | 100 % |
| `3 | actively protected | largest share | A·U` | 0.188 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·U` | 15.05 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·U` | 13.49 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·U` | 0.0056 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·U` | -0.0159 | 100 % |
| `4 | actively protected | F share 2020` | 0.389 | 100 % |
| `4 | actively protected | F above 50 % in 2020` | False | 100 % |
| `4 | actively protected | F share 2021` | 0.45799999999999996 | 100 % |
| `4 | actively protected | F above 50 % in 2021` | False | 100 % |
| `4 | actively protected | largest share | F` | 0.45799999999999996 | 100 % |
| `4 | actively protected | 2D 2020-23 | F` | 4.95 | 100 % |
| `4 | actively protected | 2D band low 2020-23 | F` | 5.13 | 100 % |
| `4 | actively protected | dQ 2020-23 | F` | 0.0035 | 100 % |
| `4 | actively protected | dQ band low 2020-23 | F` | -0.0159 | 100 % |
| `8 | F share 2020-23 | North America` | 0.3506 | 100 % |
| `8 | F share 2020-23 | Europe` | 0.4286 | 100 % |
| `8 | F share 2020-23 | Asia-Pacific` | 0.3478 | 100 % |
| `8 | region x F 2020-23, p | all assignees` | 0.537 | 100 % |
| `8 | region x F 2020-23, p (Holm) | all assignees` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | all assignees` | False | 100 % |
| `8 | region x F 2020-23, p | without the largest assignee` | 0.5963 | 100 % |
| `8 | region x F 2020-23, p (Holm) | without the largest assignee` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | without the largest assignee` | False | 100 % |
| `8 | largest assignee left out` | Bell / Textron | 100 % |
| `5 | rho | SLC` | 0.529 | 100 % |
| `5 | p (Holm) | SLC` | 0.2463631340431074 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | rho 2016-23 | SLC` | 0.407 | 100 % |
| `5 | p 2016-23 (Holm) | SLC` | 1.0 | 100 % |
| `5 | rho | TP` | -0.802 | 100 % |
| `5 | p (Holm) | TP` | 0.0015002544794075307 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TP` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TP` | True | 100 % |
| `5 | rho 2016-23 | TP` | -0.252 | 100 % |
| `5 | p 2016-23 (Holm) | TP` | 1.0 | 100 % |
| `5 | rho | CVT` | 0.516 | 100 % |
| `5 | p (Holm) | CVT` | 0.2463631340431074 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | rho 2016-23 | CVT` | 0.357 | 100 % |
| `5 | p 2016-23 (Holm) | CVT` | 1.0 | 100 % |
| `5 | rho | TW` | -0.15 | 100 % |
| `5 | p (Holm) | TW` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | rho 2016-23 | TW` | -0.214 | 100 % |
| `5 | p 2016-23 (Holm) | TW` | 1.0 | 100 % |
| `5 | rho | MR` | 0.418 | 100 % |
| `5 | p (Holm) | MR` | 0.5345340197429737 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | rho 2016-23 | MR` | -0.476 | 100 % |
| `5 | p 2016-23 (Holm) | MR` | 1.0 | 100 % |
| `5 | rho | TF` | -0.007 | 37 % |
| `5 | p (Holm) | TF` | 1.0 | 37 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TF` | False | 37 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TF` | False | 37 % |
| `5 | rho 2016-23 | TF` | -0.31 | 37 % |
| `5 | p 2016-23 (Holm) | TF` | 1.0 | 37 % |
| `5 | rho | PTC` | 0.472 | 40 % |
| `5 | p (Holm) | PTC` | 0.5209168881038945 | 40 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PTC` | False | 40 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PTC` | False | 40 % |
| `5 | rho 2016-23 | PTC` | 0.19 | 40 % |
| `5 | p 2016-23 (Holm) | PTC` | 1.0 | 40 % |
| `5 | architectures tested` | SLC,TP,CVT,HB,PFV,TW,MR,DS | 100 % |
| `6 | rho | propulsors on booms in CVT` | 0.14 | 100 % |
| `6 | p (Holm) | propulsors on booms in CVT` | 0.530831361164269 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors on booms in CVT` | False | 100 % |
| `6 | sign | propulsors on booms in CVT` | 1 | 100 % |
| `6 | rho | ducted in CVT` | -0.19 | 100 % |
| `6 | p (Holm) | ducted in CVT` | 0.20448487752621866 | 100 % |
| `6 | significant (Holm p < 0.05) | ducted in CVT` | False | 100 % |
| `6 | sign | ducted in CVT` | -1 | 100 % |
| `6 | rho | propulsors in TP` | 0.2 | 100 % |
| `6 | p (Holm) | propulsors in TP` | 0.09343587474150736 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in TP` | False | 100 % |
| `6 | sign | propulsors in TP` | 1 | 100 % |
| `6 | rho | propulsors in CVT` | 0.12 | 100 % |
| `6 | p (Holm) | propulsors in CVT` | 0.556836596240778 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in CVT` | False | 100 % |
| `6 | sign | propulsors in CVT` | 1 | 100 % |
| `7 | p | 2016-19` | 0.12886472610955615 | 100 % |
| `7 | p without the largest assignee | 2016-19` | 0.9200260230282765 | 100 % |
| `7 | differ (p < 0.05) | 2016-19` | False | 100 % |
| `7 | differ without the largest (p < 0.05) | 2016-19` | False | 100 % |
| `7 | largest returning assignee | 2016-19` | Bell / Textron | 100 % |
| `7 | p | 2020-23` | 0.03573855179053557 | 100 % |
| `7 | p without the largest assignee | 2020-23` | 0.25692062977107893 | 100 % |
| `7 | differ (p < 0.05) | 2020-23` | True | 100 % |
| `7 | differ without the largest (p < 0.05) | 2020-23` | False | 100 % |
| `7 | largest returning assignee | 2020-23` | Bell / Textron | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | DS` | False | 61 % |
| `5 | falls (rho < 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PFV` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SRW` | False | 3 % |
| `5 | p (Holm) | DS` | 1.0 | 61 % |
| `5 | p (Holm) | HB` | 1.0 | 100 % |
| `5 | p (Holm) | PFV` | 1.0 | 100 % |
| `5 | p (Holm) | SRW` | 1.0 | 3 % |
| `5 | p 2016-23 (Holm) | DS` | 1.0 | 61 % |
| `5 | p 2016-23 (Holm) | HB` | 1.0 | 100 % |
| `5 | p 2016-23 (Holm) | PFV` | 1.0 | 100 % |
| `5 | p 2016-23 (Holm) | SRW` | 1.0 | 3 % |
| `5 | rho 2016-23 | DS` | 0.548 | 61 % |
| `5 | rho 2016-23 | HB` | -0.071 | 100 % |
| `5 | rho 2016-23 | PFV` | -0.347 | 100 % |
| `5 | rho 2016-23 | SRW` | -0.084 | 3 % |
| `5 | rho | DS` | 0.227 | 61 % |
| `5 | rho | HB` | 0.013 | 100 % |
| `5 | rho | PFV` | -0.173 | 100 % |
| `5 | rho | SRW` | 0.163 | 3 % |
| `5 | rises (rho > 0, Holm p < 0.05) | DS` | False | 61 % |
| `5 | rises (rho > 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PFV` | False | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SRW` | False | 3 % |

##### `reliability_replicas_20pc_1000perms.csv` (184.5 KB)



120 rows · 234 columns

| column | example | filled |
|---|---|---|
| `replica` | 0 | 100 % |
| `codes changed` | 4497 | 100 % |
| `designs changed` | 607 | 100 % |
| `redraws` | 0 | 100 % |
| `designs redrawn` | 0 | 100 % |
| `designs kept after 20 redraws` | 0 | 100 % |
| `values with no allowed alternative` | 215 | 100 % |
| `architecture labels changed` | 116 | 100 % |
| `designs` | 619 | 100 % |
| `seconds` | 244.8 | 100 % |
| `designs analysed` | 619 | 100 % |
| `1 | top share | number of wings (winged designs)` | 0.58 | 100 % |
| `1 | varies (under 80 %) | number of wings (winged designs)` | True | 100 % |
| `1 | top share | tail type` | 0.26 | 100 % |
| `1 | varies (under 80 %) | tail type` | True | 100 % |
| `1 | top share | fuselage motion hover to cruise` | 0.7 | 100 % |
| `1 | varies (under 80 %) | fuselage motion hover to cruise` | True | 100 % |
| `1 | top share | wing configuration` | 0.7 | 100 % |
| `1 | varies (under 80 %) | wing configuration` | True | 100 % |
| `1 | top share | landing-gear type` | 0.56 | 100 % |
| `1 | varies (under 80 %) | landing-gear type` | True | 100 % |
| `1 | top share | left-right symmetry` | 0.76 | 100 % |
| `1 | varies (under 80 %) | left-right symmetry` | True | 100 % |
| `1 | top share | fuselage shape` | 0.55 | 100 % |
| `1 | varies (under 80 %) | fuselage shape` | True | 100 % |
| `1 | top share | booms present` | 0.54 | 100 % |
| `1 | varies (under 80 %) | booms present` | True | 100 % |
| `1 | top share | propulsor units per aircraft (band)` | 0.26 | 100 % |
| `1 | varies (under 80 %) | propulsor units per aircraft (band)` | True | 100 % |
| `1 | top share | places carrying propulsor units per aircraft` | 0.49 | 100 % |
| `1 | varies (under 80 %) | places carrying propulsor units per aircraft` | True | 100 % |
| `1 | top share | propulsor enclosure (any ducted)` | 0.6 | 100 % |
| `1 | varies (under 80 %) | propulsor enclosure (any ducted)` | True | 100 % |
| `1 | dimensions that vary (count)` | 11 | 100 % |
| `1 | dimensions read (count)` | 11 | 100 % |
| `1 | dimensions that vary, landing gear left out (count)` | 10 | 100 % |
| `1 | dimensions read, landing gear left out (count)` | 10 | 100 % |
| `1 | wing configuration fixed at 80 % (winged architectures)` | 1 | 100 % |
| `1 | wing configuration, winged architectures read` | 7 | 100 % |
| `2 | configurations | A` | 12 | 100 % |
| `2 | effective number 1D | A` | 9.2 | 100 % |
| `2 | effective number 2D | A` | 7.7 | 100 % |
| `2 | largest share | A` | 0.202 | 100 % |
| `2 | configurations | A·W·T` | 56 | 100 % |
| `2 | effective number 1D | A·W·T` | 29.0 | 100 % |
| `2 | effective number 2D | A·W·T` | 20.6 | 100 % |
| `2 | largest share | A·W·T` | 0.104 | 100 % |
| `2 | configurations | A·U` | 49 | 100 % |
| `2 | effective number 1D | A·U` | 31.0 | 100 % |
| `2 | effective number 2D | A·U` | 22.5 | 100 % |
| `2 | largest share | A·U` | 0.089 | 100 % |
| `3 | all designs | 1 share | A` | False | 100 % |
| `3 | all designs | 1 share | A·W·T` | False | 100 % |
| `3 | all designs | 1 share | A·U` | False | 100 % |
| `4 | all designs | 1 share | F` | False | 100 % |
| `3 | all designs | 2 balance | A` | True | 100 % |
| `3 | all designs | 2 balance | A·W·T` | False | 100 % |
| `3 | all designs | 2 balance | A·U` | False | 100 % |
| `4 | all designs | 2 balance | F` | True | 100 % |
| `3 | all designs | 3 disparity | A` | False | 100 % |
| `3 | all designs | 3 disparity | A·W·T` | False | 100 % |
| `3 | all designs | 3 disparity | A·U` | False | 100 % |
| `4 | all designs | 3 disparity | F` | False | 100 % |
| `3 | all designs | all three | A` | False | 100 % |
| `3 | all designs | all three | A·W·T` | False | 100 % |
| `3 | all designs | all three | A·U` | False | 100 % |
| `4 | all designs | all three | F` | False | 100 % |
| `3 | actively protected | 1 share | A` | False | 100 % |
| `3 | actively protected | 1 share | A·W·T` | False | 100 % |
| `3 | actively protected | 1 share | A·U` | False | 100 % |
| `4 | actively protected | 1 share | F` | False | 100 % |
| `3 | actively protected | 2 balance | A` | True | 100 % |
| `3 | actively protected | 2 balance | A·W·T` | False | 100 % |
| `3 | actively protected | 2 balance | A·U` | False | 100 % |
| `4 | actively protected | 2 balance | F` | True | 100 % |
| `3 | actively protected | 3 disparity | A` | False | 100 % |
| `3 | actively protected | 3 disparity | A·W·T` | False | 100 % |
| `3 | actively protected | 3 disparity | A·U` | False | 100 % |
| `4 | actively protected | 3 disparity | F` | False | 100 % |
| `3 | actively protected | all three | A` | False | 100 % |
| `3 | actively protected | all three | A·W·T` | False | 100 % |
| `3 | actively protected | all three | A·U` | False | 100 % |
| `4 | actively protected | all three | F` | False | 100 % |
| `3 | all designs | largest share | A` | 0.304 | 100 % |
| `3 | all designs | 2D 2020-23 | A` | 6.07 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A` | 6.19 | 100 % |
| `3 | all designs | dQ 2020-23 | A` | 0.0034 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A` | -0.0134 | 100 % |
| `3 | all designs | largest share | A·W·T` | 0.235 | 100 % |
| `3 | all designs | 2D 2020-23 | A·W·T` | 13.96 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·W·T` | 13.04 | 100 % |
| `3 | all designs | dQ 2020-23 | A·W·T` | 0.0059 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·W·T` | -0.014 | 100 % |
| `3 | all designs | largest share | A·U` | 0.17600000000000002 | 100 % |
| `3 | all designs | 2D 2020-23 | A·U` | 15.66 | 100 % |
| `3 | all designs | 2D band low 2020-23 | A·U` | 13.87 | 100 % |
| `3 | all designs | dQ 2020-23 | A·U` | 0.0059 | 100 % |
| `3 | all designs | dQ band low 2020-23 | A·U` | -0.0135 | 100 % |
| `4 | all designs | F share 2020` | 0.377 | 100 % |
| `4 | all designs | F above 50 % in 2020` | False | 100 % |
| `4 | all designs | F share 2021` | 0.444 | 100 % |
| `4 | all designs | F above 50 % in 2021` | False | 100 % |
| `4 | all designs | largest share | F` | 0.444 | 100 % |
| `4 | all designs | 2D 2020-23 | F` | 4.99 | 100 % |
| `4 | all designs | 2D band low 2020-23 | F` | 5.21 | 100 % |
| `4 | all designs | dQ 2020-23 | F` | 0.0034 | 100 % |
| `4 | all designs | dQ band low 2020-23 | F` | -0.0134 | 100 % |
| `3 | actively protected | largest share | A` | 0.322 | 100 % |
| `3 | actively protected | 2D 2020-23 | A` | 6.04 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A` | 6.12 | 100 % |
| `3 | actively protected | dQ 2020-23 | A` | 0.0035 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A` | -0.0153 | 100 % |
| `3 | actively protected | largest share | A·W·T` | 0.172 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·W·T` | 14.39 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·W·T` | 13.21 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·W·T` | 0.0056 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·W·T` | -0.0168 | 100 % |
| `3 | actively protected | largest share | A·U` | 0.188 | 100 % |
| `3 | actively protected | 2D 2020-23 | A·U` | 15.05 | 100 % |
| `3 | actively protected | 2D band low 2020-23 | A·U` | 13.55 | 100 % |
| `3 | actively protected | dQ 2020-23 | A·U` | 0.0056 | 100 % |
| `3 | actively protected | dQ band low 2020-23 | A·U` | -0.0152 | 100 % |
| `4 | actively protected | F share 2020` | 0.389 | 100 % |
| `4 | actively protected | F above 50 % in 2020` | False | 100 % |
| `4 | actively protected | F share 2021` | 0.45799999999999996 | 100 % |
| `4 | actively protected | F above 50 % in 2021` | False | 100 % |
| `4 | actively protected | largest share | F` | 0.45799999999999996 | 100 % |
| `4 | actively protected | 2D 2020-23 | F` | 4.95 | 100 % |
| `4 | actively protected | 2D band low 2020-23 | F` | 5.08 | 100 % |
| `4 | actively protected | dQ 2020-23 | F` | 0.0035 | 100 % |
| `4 | actively protected | dQ band low 2020-23 | F` | -0.0153 | 100 % |
| `8 | F share 2020-23 | North America` | 0.3506 | 100 % |
| `8 | F share 2020-23 | Europe` | 0.4286 | 100 % |
| `8 | F share 2020-23 | Asia-Pacific` | 0.3478 | 100 % |
| `8 | region x F 2020-23, p | all assignees` | 0.537 | 100 % |
| `8 | region x F 2020-23, p (Holm) | all assignees` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | all assignees` | False | 100 % |
| `8 | region x F 2020-23, p | without the largest assignee` | 0.5963 | 100 % |
| `8 | region x F 2020-23, p (Holm) | without the largest assignee` | 1.0 | 100 % |
| `8 | regions differ 2020-23 (p < 0.05) | without the largest assignee` | False | 100 % |
| `8 | largest assignee left out` | Bell / Textron | 100 % |
| `5 | rho | SLC` | 0.529 | 100 % |
| `5 | p (Holm) | SLC` | 0.2463631340431074 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SLC` | False | 100 % |
| `5 | rho 2016-23 | SLC` | 0.407 | 100 % |
| `5 | p 2016-23 (Holm) | SLC` | 1.0 | 100 % |
| `5 | rho | TP` | -0.802 | 100 % |
| `5 | p (Holm) | TP` | 0.0015002544794075307 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TP` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TP` | True | 100 % |
| `5 | rho 2016-23 | TP` | -0.252 | 100 % |
| `5 | p 2016-23 (Holm) | TP` | 1.0 | 100 % |
| `5 | rho | CVT` | 0.516 | 100 % |
| `5 | p (Holm) | CVT` | 0.2463631340431074 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | CVT` | False | 100 % |
| `5 | rho 2016-23 | CVT` | 0.357 | 100 % |
| `5 | p 2016-23 (Holm) | CVT` | 1.0 | 100 % |
| `5 | rho | TW` | -0.15 | 100 % |
| `5 | p (Holm) | TW` | 1.0 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TW` | False | 100 % |
| `5 | rho 2016-23 | TW` | -0.214 | 100 % |
| `5 | p 2016-23 (Holm) | TW` | 1.0 | 100 % |
| `5 | rho | MR` | 0.418 | 100 % |
| `5 | p (Holm) | MR` | 0.5345340197429737 | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | MR` | False | 100 % |
| `5 | rho 2016-23 | MR` | -0.476 | 100 % |
| `5 | p 2016-23 (Holm) | MR` | 1.0 | 100 % |
| `5 | rho | TF` | -0.007 | 37 % |
| `5 | p (Holm) | TF` | 1.0 | 37 % |
| `5 | rises (rho > 0, Holm p < 0.05) | TF` | False | 37 % |
| `5 | falls (rho < 0, Holm p < 0.05) | TF` | False | 37 % |
| `5 | rho 2016-23 | TF` | -0.31 | 37 % |
| `5 | p 2016-23 (Holm) | TF` | 1.0 | 37 % |
| `5 | rho | PTC` | 0.472 | 40 % |
| `5 | p (Holm) | PTC` | 0.5209168881038945 | 40 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PTC` | False | 40 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PTC` | False | 40 % |
| `5 | rho 2016-23 | PTC` | 0.19 | 40 % |
| `5 | p 2016-23 (Holm) | PTC` | 1.0 | 40 % |
| `5 | architectures tested` | SLC,TP,CVT,HB,PFV,TW,MR,DS | 100 % |
| `6 | rho | propulsors on booms in CVT` | 0.14 | 100 % |
| `6 | p (Holm) | propulsors on booms in CVT` | 0.530831361164269 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors on booms in CVT` | False | 100 % |
| `6 | sign | propulsors on booms in CVT` | 1 | 100 % |
| `6 | rho | ducted in CVT` | -0.19 | 100 % |
| `6 | p (Holm) | ducted in CVT` | 0.20448487752621866 | 100 % |
| `6 | significant (Holm p < 0.05) | ducted in CVT` | False | 100 % |
| `6 | sign | ducted in CVT` | -1 | 100 % |
| `6 | rho | propulsors in TP` | 0.2 | 100 % |
| `6 | p (Holm) | propulsors in TP` | 0.09343587474150736 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in TP` | False | 100 % |
| `6 | sign | propulsors in TP` | 1 | 100 % |
| `6 | rho | propulsors in CVT` | 0.12 | 100 % |
| `6 | p (Holm) | propulsors in CVT` | 0.556836596240778 | 100 % |
| `6 | significant (Holm p < 0.05) | propulsors in CVT` | False | 100 % |
| `6 | sign | propulsors in CVT` | 1 | 100 % |
| `7 | p | 2016-19` | 0.12886472610955615 | 100 % |
| `7 | p without the largest assignee | 2016-19` | 0.9200260230282765 | 100 % |
| `7 | differ (p < 0.05) | 2016-19` | False | 100 % |
| `7 | differ without the largest (p < 0.05) | 2016-19` | False | 100 % |
| `7 | largest returning assignee | 2016-19` | Bell / Textron | 100 % |
| `7 | p | 2020-23` | 0.03573855179053557 | 100 % |
| `7 | p without the largest assignee | 2020-23` | 0.25692062977107893 | 100 % |
| `7 | differ (p < 0.05) | 2020-23` | True | 100 % |
| `7 | differ without the largest (p < 0.05) | 2020-23` | False | 100 % |
| `7 | largest returning assignee | 2020-23` | Bell / Textron | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | DS` | False | 61 % |
| `5 | falls (rho < 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | PFV` | False | 100 % |
| `5 | falls (rho < 0, Holm p < 0.05) | SRW` | False | 3 % |
| `5 | p (Holm) | DS` | 1.0 | 61 % |
| `5 | p (Holm) | HB` | 1.0 | 100 % |
| `5 | p (Holm) | PFV` | 1.0 | 100 % |
| `5 | p (Holm) | SRW` | 1.0 | 3 % |
| `5 | p 2016-23 (Holm) | DS` | 1.0 | 61 % |
| `5 | p 2016-23 (Holm) | HB` | 1.0 | 100 % |
| `5 | p 2016-23 (Holm) | PFV` | 1.0 | 100 % |
| `5 | p 2016-23 (Holm) | SRW` | 1.0 | 3 % |
| `5 | rho 2016-23 | DS` | 0.548 | 61 % |
| `5 | rho 2016-23 | HB` | -0.071 | 100 % |
| `5 | rho 2016-23 | PFV` | -0.347 | 100 % |
| `5 | rho 2016-23 | SRW` | -0.084 | 3 % |
| `5 | rho | DS` | 0.227 | 61 % |
| `5 | rho | HB` | 0.013 | 100 % |
| `5 | rho | PFV` | -0.173 | 100 % |
| `5 | rho | SRW` | 0.163 | 3 % |
| `5 | rises (rho > 0, Holm p < 0.05) | DS` | False | 61 % |
| `5 | rises (rho > 0, Holm p < 0.05) | HB` | False | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | PFV` | False | 100 % |
| `5 | rises (rho > 0, Holm p < 0.05) | SRW` | False | 3 % |

##### `reliability_summary.csv` (23.5 KB)

For each result of the analysis: its original value and how it behaves when 15 % of the coded values are replaced by random errors (1 000 replicas, 1 000 permutations per band). Each replaced value is drawn at random from the values that break no coding lock given the other codes of the same aircraft; when no such value exists the original stays. Median, 5th and 95th percentile, share of replicas where it changes or holds, with Wilson 95 % intervals.

**One row per:** result of the analysis

**Depends on:** files 42 (perturbed), 41, 31 and 44 (kept as they are)

200 rows · 17 columns

| column | example | filled |
|---|---|---|
| `result` | 0 | 100 % |
| `key` | designs analysed | 100 % |
| `original value` | 619 | 100 % |
| `replicas` | 1000 | 100 % |
| `replicas where it is computed` | 1000 | 100 % |
| `kind` | number | 100 % |
| `median` | 619.0 | 62 % |
| `5th percentile` | 619.0 | 62 % |
| `95th percentile` | 619.0 | 62 % |
| `share of replicas where it changes` | 0.0 | 38 % |
| `share of replicas where it holds` | 1.0 | 36 % |
| `holds, Wilson 95 % low` | 0.9961732414543059 | 36 % |
| `holds, Wilson 95 % high` | 1.0 | 36 % |
| `share of replicas with the original verdict` | 1.0 | 36 % |
| `original verdict, Wilson 95 % low` | 0.9961732414543059 | 36 % |
| `original verdict, Wilson 95 % high` | 1.0 | 36 % |
| `share of replicas with the original value` | 1.0 | 2 % |

##### `reliability_summary_05pc_10000perms.csv` (23.6 KB)



200 rows · 17 columns

| column | example | filled |
|---|---|---|
| `result` | 0 | 100 % |
| `key` | designs analysed | 100 % |
| `original value` | 619 | 100 % |
| `replicas` | 120 | 100 % |
| `replicas where it is computed` | 120 | 100 % |
| `kind` | number | 100 % |
| `median` | 619.0 | 62 % |
| `5th percentile` | 619.0 | 62 % |
| `95th percentile` | 619.0 | 62 % |
| `share of replicas where it changes` | 0.0 | 38 % |
| `share of replicas where it holds` | 1.0 | 36 % |
| `holds, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `holds, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original verdict` | 1.0 | 36 % |
| `original verdict, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `original verdict, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original value` | 1.0 | 2 % |

##### `reliability_summary_10pc_10000perms.csv` (23.5 KB)



200 rows · 17 columns

| column | example | filled |
|---|---|---|
| `result` | 0 | 100 % |
| `key` | designs analysed | 100 % |
| `original value` | 619 | 100 % |
| `replicas` | 120 | 100 % |
| `replicas where it is computed` | 120 | 100 % |
| `kind` | number | 100 % |
| `median` | 619.0 | 62 % |
| `5th percentile` | 619.0 | 62 % |
| `95th percentile` | 619.0 | 62 % |
| `share of replicas where it changes` | 0.0 | 38 % |
| `share of replicas where it holds` | 1.0 | 36 % |
| `holds, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `holds, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original verdict` | 1.0 | 36 % |
| `original verdict, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `original verdict, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original value` | 1.0 | 2 % |

##### `reliability_summary_10pc_1000perms.csv` (23.5 KB)



200 rows · 17 columns

| column | example | filled |
|---|---|---|
| `result` | 0 | 100 % |
| `key` | designs analysed | 100 % |
| `original value` | 619 | 100 % |
| `replicas` | 120 | 100 % |
| `replicas where it is computed` | 120 | 100 % |
| `kind` | number | 100 % |
| `median` | 619.0 | 62 % |
| `5th percentile` | 619.0 | 62 % |
| `95th percentile` | 619.0 | 62 % |
| `share of replicas where it changes` | 0.0 | 38 % |
| `share of replicas where it holds` | 1.0 | 36 % |
| `holds, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `holds, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original verdict` | 1.0 | 36 % |
| `original verdict, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `original verdict, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original value` | 1.0 | 2 % |

##### `reliability_summary_15pc_10000perms.csv` (24.2 KB)



200 rows · 17 columns

| column | example | filled |
|---|---|---|
| `result` | 0 | 100 % |
| `key` | designs analysed | 100 % |
| `original value` | 619 | 100 % |
| `replicas` | 120 | 100 % |
| `replicas where it is computed` | 120 | 100 % |
| `kind` | number | 100 % |
| `median` | 619.0 | 62 % |
| `5th percentile` | 619.0 | 62 % |
| `95th percentile` | 619.0 | 62 % |
| `share of replicas where it changes` | 0.0 | 38 % |
| `share of replicas where it holds` | 1.0 | 36 % |
| `holds, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `holds, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original verdict` | 1.0 | 36 % |
| `original verdict, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `original verdict, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original value` | 1.0 | 2 % |

##### `reliability_summary_20pc_10000perms.csv` (23.5 KB)



200 rows · 17 columns

| column | example | filled |
|---|---|---|
| `result` | 0 | 100 % |
| `key` | designs analysed | 100 % |
| `original value` | 619 | 100 % |
| `replicas` | 120 | 100 % |
| `replicas where it is computed` | 120 | 100 % |
| `kind` | number | 100 % |
| `median` | 619.0 | 62 % |
| `5th percentile` | 619.0 | 62 % |
| `95th percentile` | 619.0 | 62 % |
| `share of replicas where it changes` | 0.0 | 38 % |
| `share of replicas where it holds` | 1.0 | 36 % |
| `holds, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `holds, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original verdict` | 1.0 | 36 % |
| `original verdict, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `original verdict, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original value` | 1.0 | 2 % |

##### `reliability_summary_20pc_1000perms.csv` (23.5 KB)



200 rows · 17 columns

| column | example | filled |
|---|---|---|
| `result` | 0 | 100 % |
| `key` | designs analysed | 100 % |
| `original value` | 619 | 100 % |
| `replicas` | 120 | 100 % |
| `replicas where it is computed` | 120 | 100 % |
| `kind` | number | 100 % |
| `median` | 619.0 | 62 % |
| `5th percentile` | 619.0 | 62 % |
| `95th percentile` | 619.0 | 62 % |
| `share of replicas where it changes` | 0.0 | 38 % |
| `share of replicas where it holds` | 1.0 | 36 % |
| `holds, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `holds, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original verdict` | 1.0 | 36 % |
| `original verdict, Wilson 95 % low` | 0.9689808331071251 | 36 % |
| `original verdict, Wilson 95 % high` | 0.9999999999999999 | 36 % |
| `share of replicas with the original value` | 1.0 | 2 % |

#### `07_results/72_weight_sensitivity/`

Sensitivity of the dominant-design test to the weights of its third condition: the 1 000 weight draws (`weight_draws_1000.csv`), test 1 (`test1_*`, with its figure) and test 2 (`test2_*`). `test2_architecture_kept.csv` gives the fixed-wing family with distributed propulsors (every Separate Lift + Cruise design, and the Combined Vectored Thrust designs with a tilting propulsor and no tilting wing; written F in the result files) against its two earliest cohorts with the architecture weight kept and with it set to 0 (the setting of test 2). Each summary table states the number of designs used. The analyses use the 619 designs of file 45.

##### `test1_draws.csv` (1.7 MB)



6 000 rows · 22 columns

| column | example | filled |
|---|---|---|
| `level` | L1 | 100 % |
| `draw` | 0 | 100 % |
| `base` | actively protected | 100 % |
| `dQ` | -0.023155373166834 | 100 % |
| `band edge` | -0.022323030525447 | 100 % |
| `margin` | 0.0008323426413869 | 100 % |
| `holds` | True | 100 % |
| `w: Architecture` | 1.1125458836 | 100 % |
| `w: Fuselage Shape` | 0.34744753015 | 100 % |
| `w: Boom count` | 0.39011454189 | 100 % |
| `w: Fuselage Kinematics` | 0.27797050676 | 100 % |
| `w: Wing count` | 0.15155069034 | 100 % |
| `w: Wing Architecture` | 0.19018925346 | 100 % |
| `w: Vertical Position` | 0.023239116858 | 100 % |
| `w: Longitudinal Position` | 0.019893795156 | 100 % |
| `w: Planform` | 0.022091930013 | 100 % |
| `w: Empennage Type` | 0.247293926667 | 100 % |
| `w: Propulsor band` | 0.476145007625 | 100 % |
| `w: Tilt share` | 0.39386556759 | 100 % |
| `w: Propulsor Enclosure` | 0.15350697999 | 100 % |
| `w: Tractor/Pusher Arrangement` | 0.14836932558 | 100 % |
| `w: Mount locations` | 0.11777764186 | 100 % |

##### `test1_figure.pdf` (16.0 KB)



##### `test1_figure.png` (73.9 KB)



##### `test1_summary.csv` (2.0 KB)



6 rows · 19 columns

| column | example | filled |
|---|---|---|
| `level` | L1 | 100 % |
| `level in words` | L1, A: architecture | 100 % |
| `base` | all designs | 100 % |
| `designs in 2020-23` | 237 | 100 % |
| `draws` | 1000 | 100 % |
| `share that holds` | 0.693 | 100 % |
| `Wilson 95 % low` | 0.6637186224119481 | 100 % |
| `Wilson 95 % high` | 0.7208042487894138 | 100 % |
| `median margin` | 0.0035097990667852996 | 100 % |
| `margin 5th percentile` | -0.008578921455376629 | 100 % |
| `margin 95th percentile` | 0.015471933780283454 | 100 % |
| `equal weights: dQ` | -0.011447168674113 | 100 % |
| `equal weights: band edge` | -0.019581787222101 | 100 % |
| `equal weights: margin` | -0.0081346185479879 | 100 % |
| `equal weights: holds` | False | 100 % |
| `baseline: dQ` | -0.0256892841213431 | 100 % |
| `baseline: band edge` | -0.0217901491462183 | 100 % |
| `baseline: margin` | 0.0038991349751248 | 100 % |
| `baseline: holds` | True | 100 % |

##### `test2_architecture_kept.csv` (497 B)



4 rows · 6 columns

| column | example | filled |
|---|---|---|
| `cohort` | 2016-19 | 100 % |
| `weights` | Table A.11, architecture 0 (test 2) | 100 % |
| `dQ` | 0.045262041418524024 | 100 % |
| `band edge` | -0.03450136202025374 | 100 % |
| `margin` | -0.07976340343877776 | 100 % |
| `dQ below band` | False | 100 % |

##### `test2_draws.csv` (545.3 KB)



2 000 rows · 21 columns

| column | example | filled |
|---|---|---|
| `cohort` | 2016-19 | 100 % |
| `draw` | 0 | 100 % |
| `dQ` | 0.039835808151809 | 100 % |
| `band edge` | -0.0237915737429669 | 100 % |
| `margin` | -0.063627381894776 | 100 % |
| `holds` | False | 100 % |
| `w: Architecture` | 0.0 | 100 % |
| `w: Fuselage Shape` | 0.34744753015 | 100 % |
| `w: Boom count` | 0.39011454189 | 100 % |
| `w: Fuselage Kinematics` | 0.27797050676 | 100 % |
| `w: Wing count` | 0.15155069034 | 100 % |
| `w: Wing Architecture` | 0.19018925346 | 100 % |
| `w: Vertical Position` | 0.023239116858 | 100 % |
| `w: Longitudinal Position` | 0.019893795156 | 100 % |
| `w: Planform` | 0.022091930013 | 100 % |
| `w: Empennage Type` | 0.247293926667 | 100 % |
| `w: Propulsor band` | 0.476145007625 | 100 % |
| `w: Tilt share` | 0.39386556759 | 100 % |
| `w: Propulsor Enclosure` | 0.15350697999 | 100 % |
| `w: Tractor/Pusher Arrangement` | 0.14836932558 | 100 % |
| `w: Mount locations` | 0.11777764186 | 100 % |

##### `test2_explore_per_dimension.csv` (2.4 KB)



15 rows · 9 columns

| column | example | filled |
|---|---|---|
| `dimension` | Architecture | 100 % |
| `2016-19: dQ` | 0.017385372733358107 | 100 % |
| `2016-19: band edge` | -0.0922998951936681 | 100 % |
| `2016-19: margin` | -0.10968526792702621 | 100 % |
| `2016-19: dQ below band` | False | 100 % |
| `2020-23: dQ` | 0.046588501716706865 | 100 % |
| `2020-23: band edge` | -0.07860325809043756 | 100 % |
| `2020-23: margin` | -0.12519175980714442 | 100 % |
| `2020-23: dQ below band` | False | 100 % |

##### `test2_explore_since_peak.csv` (2.2 KB)



16 rows · 9 columns

| column | example | filled |
|---|---|---|
| `weights` | Table A.11, architecture 0 | 100 % |
| `F designs 2016-19` | 70 | 100 % |
| `F designs 2020-23` | 117 | 100 % |
| `Q 2016-19` | 0.3976034472364722 | 100 % |
| `Q 2020-23` | 0.36216689676070957 | 100 % |
| `dQ` | -0.03543655047576261 | 100 % |
| `band edge` | -0.039157744164645424 | 100 % |
| `margin` | -0.0037211936888828165 | 100 % |
| `holds` | False | 100 % |

##### `test2_explore_since_peak_draws.csv` (110.2 KB)



1 000 rows · 7 columns

| column | example | filled |
|---|---|---|
| `draw` | 0 | 100 % |
| `Q 2016-19` | 0.3768555013026108 | 100 % |
| `Q 2020-23` | 0.34450153826587293 | 100 % |
| `dQ` | -0.032353963036737876 | 100 % |
| `band edge` | -0.03018773119978356 | 100 % |
| `margin` | 0.002166231836954316 | 100 % |
| `holds` | True | 100 % |

##### `test2_explore_slc_cvt.csv` (676 B)



5 rows · 8 columns

| column | example | filled |
|---|---|---|
| `cohort` | <= 2011 | 100 % |
| `Lift + Cruise designs` | 13 | 100 % |
| `CVT* designs` | 5 | 100 % |
| `CVT* share` | 0.2777777777777778 | 100 % |
| `Q Lift + Cruise` | 0.35939539912901186 | 100 % |
| `Q CVT*` | 0.32600162544990124 | 100 % |
| `mean distance Lift + Cruise to CVT*` | 0.42555520978169575 | 100 % |
| `Q of F` | 0.3833643221008363 | 100 % |

##### `test2_summary.csv` (767 B)



2 rows · 15 columns

| column | example | filled |
|---|---|---|
| `cohort` | 2016-19 | 100 % |
| `F designs in the cohort` | 70 | 100 % |
| `F designs in the two earliest cohorts` | 31 | 100 % |
| `baseline (architecture 0): dQ` | 0.045262041418524 | 100 % |
| `baseline: band edge` | -0.0345013620202537 | 100 % |
| `baseline: margin` | -0.0797634034387777 | 100 % |
| `baseline: dQ below band` | False | 100 % |
| `baseline: band edge with 1000 shuffles` | -0.035761002970236766 | 100 % |
| `draws` | 1000 | 100 % |
| `share of draws with dQ below band` | 0.0 | 100 % |
| `Wilson 95 % low` | 2.168404344971009e-19 | 100 % |
| `Wilson 95 % high` | 0.0038267585456940676 | 100 % |
| `median margin` | -0.07995329788269076 | 100 % |
| `margin 5th percentile` | -0.10467892722101446 | 100 % |
| `margin 95th percentile` | -0.06410664870620685 | 100 % |

##### `weight_draws_1000.csv` (194.5 KB)



1 000 rows · 16 columns

| column | example | filled |
|---|---|---|
| `draw` | 0 | 100 % |
| `Architecture` | 1.1125458836 | 100 % |
| `Fuselage Shape` | 0.6948950603 | 100 % |
| `Boom count` | 1.3003818063 | 100 % |
| `Fuselage Kinematics` | 1.3898525338 | 100 % |
| `Wing count` | 0.5051689678 | 100 % |
| `Wing Architecture` | 0.6339641782 | 100 % |
| `Vertical Position` | 1.0457602586 | 100 % |
| `Longitudinal Position` | 0.8952207820 | 100 % |
| `Planform` | 0.9941368506 | 100 % |
| `Empennage Type` | 0.7418817800 | 100 % |
| `Propulsor band` | 1.3604143075 | 100 % |
| `Tilt share` | 1.3128852253 | 100 % |
| `Propulsor Enclosure` | 1.0233798666 | 100 % |
| `Tractor/Pusher Arrangement` | 1.4836932558 | 100 % |
| `Mount locations` | 1.1777764186 | 100 % |

#### `07_results/73_coding_agreement/`



##### `coding_agreement.csv` (514 B)

How far the architecture of the 97 designs that carry a public aircraft name agrees when read three ways: the author's drawing label, the architecture the patent text states (file 43) and the architecture of the public aircraft (file 44, columns `arch_match` and `public_arch`). Share, Wilson 95 % interval, Cohen's kappa and the reason of the disagreements.

**One row per:** pair of readings

**Depends on:** files 42, 43, 44

3 rows · 7 columns

| column | example | filled |
|---|---|---|
| `comparison` | drawing label against the public aircraft | 100 % |
| `agree` | 87 | 100 % |
| `of` | 97 | 100 % |
| `share` | 0.9 | 100 % |
| `95 % interval` | 0.83–0.94 | 100 % |
| `Cohen's kappa` | 0.87 | 100 % |
| `the disagreements` | the patent describes another architecture than the one the firm built… | 100 % |

#### `07_results/74_parameter_sweep/`



##### `balance_by_rarefaction_size.csv` (7.1 KB)

Effective number of configurations and the lower edge of its permutation band (10 000 permutations) when each period is rarefied to 30, 40 or 50 designs, for every level, base and period.

**One row per:** level, base, period and size

**Depends on:** files 42, 41 and 31

120 rows · 7 columns

| column | example | filled |
|---|---|---|
| `level` | A | 100 % |
| `base` | all designs | 100 % |
| `period` | 2012-15 | 100 % |
| `rarefied to designs` | 30 | 100 % |
| `effective number of configurations (2D)` | 4.82 | 100 % |
| `lower edge of the 95 % permutation band` | 4.02 | 100 % |
| `below the band` | False | 100 % |

##### `levels_of_description_compared.csv` (661 B)

The nine levels of description compared: configurations, configurations with one design, effective number, largest share and the number of the four screens passed. Initials: A architecture, W number of wings, T whether any propulsor tilts, U propulsor number interval, B presence of booms, Bn number of booms, E tail type.

**One row per:** level

**Depends on:** files 42, 41 and 31

9 rows · 9 columns

| column | example | filled |
|---|---|---|
| `level` | A | 100 % |
| `kept` | True | 100 % |
| `designs` | 619 | 100 % |
| `configurations` | 12 | 100 % |
| `configurations with one design` | 0 | 100 % |
| `effective number of configurations (2D, not rarefied)` | 5.7 | 100 % |
| `share of the largest configuration` | 0.258 | 100 % |
| `share of designs in configurations of five or more` | 0.994 | 100 % |
| `screens passed` | 3 of 4 | 100 % |

##### `share_by_window_length.csv` (1.2 KB)

The share condition when it asks for two, three or four consecutive years above 50 %, per level and base.

**One row per:** level, base and window length

**Depends on:** files 42, 41 and 31

24 rows · 7 columns

| column | example | filled |
|---|---|---|
| `level` | A | 100 % |
| `base` | all designs | 100 % |
| `consecutive years required` | 2 | 100 % |
| `years read` | 9 | 100 % |
| `years above 50 %` | 2021 | 25 % |
| `years in which condition 1 is met` | 2020, 2021 | 4 % |
| `condition 1 met` | False | 100 % |

##### `variety_by_threshold.csv` (609 B)

The ten dimensions answered for at least 500 designs, with the share of their most common option and whether each varies at a variety threshold of 70, 80 or 90 %; and the number of winged architectures with 20 or more designs in which the wing configuration is fixed at each threshold.

**One row per:** dimension; threshold

**Depends on:** files 42, 41 and 31

10 rows · 6 columns

| column | example | filled |
|---|---|---|
| `dimension` | number of wings (winged designs) | 100 % |
| `designs answering` | 540 | 100 % |
| `share of the most common option` | 0.65 | 100 % |
| `varies at 70 %` | True | 100 % |
| `varies at 80 %` | True | 100 % |
| `varies at 90 %` | True | 100 % |

##### `wing_configuration_fixed_by_threshold.csv` (123 B)

The ten dimensions answered for at least 500 designs, with the share of their most common option and whether each varies at a variety threshold of 70, 80 or 90 %; and the number of winged architectures with 20 or more designs in which the wing configuration is fixed at each threshold.

**One row per:** dimension; threshold

**Depends on:** files 42, 41 and 31

3 rows · 3 columns

| column | example | filled |
|---|---|---|
| `variety threshold` | 0.7 | 100 % |
| `winged architectures read` | 6 | 100 % |
| `winged architectures with the wing configuration fixed` | 6 | 100 % |

### `data_dictionary.csv` (91.7 KB)

Every column of the main tables (files 02, 03, 04 and `index.csv`): the file it belongs to, the wizard section, the type, the values found (for categories), and how many rows are filled.

**One row per:** column of a file

**Depends on:** files 21, 25, 27, 29, 31, 33, 41, 42, 43, 44, 45, `directory_aircraft.csv`, `directory_patent_links.csv` and `index.csv`

784 rows · 6 columns

| column | example | filled |
|---|---|---|
| `file` | 02_gold_standard/21_census_candidates.csv | 100 % |
| `column` | list | 100 % |
| `section` | derived | 57 % |
| `kind` | category | 100 % |
| `options` | aam_index / aam_index_left_out / aam_index_map / census / eligible / … | 44 % |
| `non_empty` | 419 | 100 % |

### `index.csv` (5.0 MB)

Links only: patent, aircraft, figure and the image files (raw page, crop, approved image), plus the filter steps that led to each crop. The figure labels are in `04_aircraft/41_figures.csv`.

**One row per:** cropped figure (or page, when there was no crop)

**Depends on:** `05_images`, file 41, the PatSeer export of `01_query` (PDF links of the raw pages)

16 816 rows · 20 columns

| column | example | filled |
|---|---|---|
| **derived** | | |
| `patent_id` | AT503689A1 | 100 % |
| `aircraft_id` | AT503689A1_ad1 | 35 % |
| `fig_key` | 2 | 34 % |
| `source` | epo_ops_download | 100 % |
| `record_dir` | AT503689A1_38777771 | 99 % |
| `raw_file` | AT503689A1_fig_01.png | 99 % |
| `raw_path` | 05_images/raw_pages/AT503689A1_38777771/AT503689A1_fig_01.png | 99 % |
| `fig_number` | 2 | 52 % |
| `siglip_pred` | drawing | 99 % |
| `siglip_score_drawing` | 0.5229 | 99 % |
| `siglip_score_table` | 0.4771 | 99 % |
| `keep_siglip` | True | 99 % |
| `crop_file` | AT503689A1_fig_01_crop_0_F2.png | 73 % |
| `crop_path` | 05_images/crops/Batch_02/AT503689A1_38777771/AT503689A1_fig_01_crop_0… | 73 % |
| `crop_label` | 2 | 56 % |
| `crop_method` | doclayout_easyocr | 73 % |
| `crop_match_status` | unmatched | 73 % |
| `crop_quality` | merged | 26 % |
| `duplicate_group` | 3 | 0 % |
| `approved_path` | 05_images/approved/AT503689A1_ad1/AT503689A1_fig_01_crop_0_F2.png | 11 % |
