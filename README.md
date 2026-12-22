<a href="https://harshrastogi.au/"><picture><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/harshrastogii/harshrastogii/main/assets/territory-narrow.svg"><img width="100%" src="./assets/territory.svg" alt="Satellite image of the Northern Territory, from the coast to the desert, with every mapped fire since 2000 burning across it month by month. Harsh Rastogi, environmental data scientist, Darwin."></picture></a>

That's the Northern Territory from Landsat, and every fire mapped there since 2000, one month at a time. It's the record behind [PYRANTIS](https://harshrastogi.au/projects/pyrantis), which forecasts where the Territory will burn next.

I'm an environmental data scientist in Darwin. I work with satellite imagery, spatial models and field monitoring, and I turn the results into things land managers and councils can use. At the moment I'm a consultant to Landcare NT, mapping the land that 32 volunteer groups look after and building the app for a multi-year vegetation survey.

I came here from finance. At WNS I reconciled up to a million payment transactions a day in SQL, and I still check my own numbers that way. I've finished the coursework for a Master of Data Science at Charles Darwin University, I lead GovHack in the NT, and I'm open to data science roles and project work.

[Portfolio](https://harshrastogi.au/) &nbsp;&nbsp; [Writing](https://harshrastogi.au/articles) &nbsp;&nbsp; [LinkedIn](https://www.linkedin.com/in/harshrastogii/) &nbsp;&nbsp; [contact@harshrastogi.au](mailto:contact@harshrastogi.au)

## Projects

Each picture below is drawn from the project's own data.

### Who protects the Territory

<a href="https://harshrastogi.au/projects/bushmetrics"><picture><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/harshrastogii/harshrastogii/main/assets/bushmetrics-narrow.svg"><img width="100%" src="./assets/bushmetrics.svg" alt="Four maps of the Northern Territory showing satellite imagery only where land is protected. Indigenous Protected Areas 78.7%, parks run with Traditional Owners 13.9%, government alone 5.0%, private land 2.4%."></picture></a>

**BushMetrics.** Traditional Owners manage or co-manage 92.6% of the Territory's protected land. In all, 24.6% of the NT is protected, and 8 of its 25 bioregions meet the 30% target. My first version missed Indigenous Protected Areas, so I withdrew its figures and rebuilt it. [Live site](https://bushmetrics.vercel.app/), [code](https://github.com/harshrastogii/bushmetrics), [write-up](https://harshrastogi.au/projects/bushmetrics)

### How long a repair waits

<a href="https://harshrastogi.au/projects/reachnt"><picture><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/harshrastogii/harshrastogii/main/assets/reachnt-narrow.svg"><img width="100%" src="./assets/reachnt.svg" alt="Threads hanging from two lines, one thread per urgent remote repair, each as long as the wait. Cheapest jobs first: 9 in 10 fixed within 62 days. ReachNT: 9 in 10 fixed within 3 days."></picture></a>

**ReachNT.** Every thread is one urgent repair in a remote community, as long as the household waited. Fix the cheapest jobs first and some wait for months. ReachNT ranks by need and lets neighbouring communities share a trip. The year is simulated: the slanted edge is where it ends with repairs still open. [Live site](https://reachnt.vercel.app/), [code](https://github.com/harshrastogii/reachnt), [write-up](https://harshrastogi.au/projects/reachnt)

### What a phone signal hangs on

<a href="https://harshrastogi.au/projects/underlink"><picture><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/harshrastogii/harshrastogii/main/assets/underlink-narrow.svg"><img width="100%" src="./assets/underlink.svg" alt="A relief model of the West MacDonnell Ranges with a chain of radio towers from fibre to a community. When one relay fails the signal goes round; when another fails there is no way round."></picture></a>

**Underlink.** A coverage map shows a signal, not what it depends on. Of the 23 larger remote places that reach fibre by radio relay, 18 rely on at least one relay with no other licensed path. The ranges here are real; the towers are illustrative. [Live site](https://underlink-nt.vercel.app/), [code](https://github.com/harshrastogii/underlink-nt), [write-up](https://harshrastogi.au/projects/underlink)

### When the wet cuts the roads

<a href="https://harshrastogi.au/projects/roadstate"><picture><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/harshrastogii/harshrastogii/main/assets/roadstate-narrow.svg"><img width="100%" src="./assets/roadstate.svg" alt="Nine bands, one for each July to June year, as wide as the number of roads closed that month. Every band swells between November and April. The widest is January 2017, with 154 closures."></picture></a>

**RoadState.** The Territory's road problem is seasonal access, not congestion. Each band is one year, as wide as the number of closures on the government register that month. [Live site](https://roadstate.harshrastogii.com), [code](https://github.com/harshrastogii/RoadState), [write-up](https://harshrastogi.au/projects/roadstate)

### And these

- **[PYRANTIS](https://pyrantis.harshlabs.workers.dev/)** classifies every 5 km of the Territory as unburnt, early or late fire. For 2026 it expected 51% to burn, most of it after July. [Code](https://github.com/harshrastogii/PYRANTIS), [talk](https://youtu.be/c_0yCsdZX2U)
- **[Avian Observatory](https://avianobservatory.vercel.app/)** names the right bird 80.6% of the time on 537 new recordings, against 65.7% for BirdNET. It covers 449 Territory species and grew out of my master's thesis.
- **[GambaWatch NT](https://harshrastogi.au/projects/gambawatch)** maps likely gamba grass at 20 m. Tested on 27,469 places the weed wasn't found, it turned out to map gamba country rather than the grass, and I rewrote its claims to say so.
- **[TerraIQ](https://terraiq-nt.vercel.app/)** keeps the readings from 44 weather stations that the public feed drops after 72 hours.
- **[Conflux](https://harshrastogi.au/projects/conflux)** checks weather and sea sensors every three hours with five detectors, and reports when they disagree. The dashboard stays private until the paper is out.
- **[NT Crime Intelligence](https://harshrastogii-nt-crime-dashboard.hf.space/)** shows how per-person rates reorder which communities are most affected. It comes with a clean public dataset. [Code](https://github.com/harshrastogii/nt-crime-dashboard)
- **[Gradaroo](https://gradaroo.com.au)** helps Australian students find graduate jobs, with live listings, resume tools and a voice assistant.
- **[Biodiversity Surrogate Validation](https://github.com/harshrastogii/biodiversity-surrogate-validation)** tests whether open data can stand in for expert assessment. Only modestly.
- **[ArmaWatch](https://armawatch.vercel.app/)** rebuilds Wage Peace's map of 127 weapons-industry sites. [Code](https://github.com/harshrastogii/ArmaWatch)
- **[KeyNest](https://harshrastogi.au/projects/keynest)** is a client site for a UAE property adviser, with 1,733 Dubai projects kept current by a weekly agent.
- **[Australian Charities Analytics](https://github.com/harshrastogii/PRT564-Group2-CharityAnalysis)** studies the national charity register, for a CDU unit.

## Work

- **Environmental Data Consultant**, Landcare NT, since October 2026
- **Data and Operations Analyst**, Charles Darwin University, 2026 placement
- **Data Analytics Instructor**, CDU IT Student Association, 2025
- **Customer Service Coordinator and Residential Advisor**, UniLodge, 2025 to 2026
- **Financial Data Analyst**, WNS Global Services, 2022 to 2024, promoted to Senior Associate

<details>
<summary>Experience in full, education, community roles and tools</summary>
<br>

### Experience

**Environmental Data Consultant (contract)**, Landcare NT, Darwin. Oct 2026 to present

- Built one data structure for the boundaries of all 32 Landcare groups: a GDA2020 GeoPackage master and a reproducible Python and GeoPandas pipeline that exports shapefiles, KMZ, GeoJSON for Firemapper and A3 maps. Delivering the six-group pilot, including Alice Springs Landcare and Friends of East Point.
- Building the KoboToolbox app for a multi-year vegetation survey of about 380 plots across four Darwin catchments, replacing paper datasheets, with every field mapped to the NT Government Vegetation Site Database.
- Set the standard configuration for 16 AudioMoth acoustic recorders and am writing the volunteer guide; presenting them at the Tools for Monitoring Wildlife Workshop in December 2026.

**Data and Operations Analyst (industry placement)**, Charles Darwin University, Faculty of Arts and Society. Jun to Jul 2026

- Built a travel and finance analytics platform: a one-click Python pipeline from the Snapforms API and travel-agency records into Parquet bronze, silver and gold layers, feeding a Power BI dashboard with budget-versus-actual views for every department.
- Designed an AI-assisted tool that turns plain-language requirements into Snapforms forms, backed by a PostgreSQL quality-assurance engine, and migrated workforce data across HR exports with an audit-ready matching report.

**Data Analytics Instructor (contract)**, CDU Information Technology Student Association. May to Jul 2025

- Designed and taught Data Bytes, a four-part workshop series in Excel, Power Query, Power Apps and Power BI on NT Government open data. Recognised by the Vice-Chancellor in all-staff communications.

**Financial Data Analyst**, WNS Global Services, Gurugram, India. Sep 2022 to Nov 2024

- Reconciled payment data in SQL for Payoneer's Global Payment Transfer process: 100,000 to over 1,000,000 transactions a day that automatic matching couldn't clear, matched across source systems, bank data and ledgers.
- Traced 100 to 200 unidentified suspense-account transactions a day through global bank portals, including Citibank branches in several countries, decoding inconsistent references so each item could be cleared.
- Built Power BI reports and dashboards for management, designed quality-control checks that reduced processing errors, and coordinated the daily workflow of a 15-person team. Promoted from Associate to Senior Associate, Operations, in April 2024.

**Customer Service Coordinator and Residential Advisor**, UniLodge, Darwin. Feb 2025 to May 2026

- First point of contact for a large student community, including after-hours emergencies. On the Spot Award for leadership during Severe Tropical Cyclone Fina.

### Education

**Master of Data Science**, Charles Darwin University. Coursework completed October 2026. My research thesis on acoustic classification of Territory birds became Avian Observatory.

**Bachelor of Commerce**, University of Delhi, 2019 to 2022. First Division.

### Leadership and community

- **Northern Territory Lead, GovHack** (Aug 2025 to present). I run GovHack in the Territory: partnerships, sponsorship, volunteers and connecting participants with public datasets. Delivered the largest NT Connections networking event nationally.
- **Council Member, Multicultural Youth Council of the NT** (Oct 2026 to present), representing multicultural, migrant and refugee young people across the Territory.
- **Invasive Species Surveillance Volunteer**, CDU Research Institute for the Environment and Livelihoods (Sep 2026 to present), on the Eurasian Tree Sparrow eradication program.
- **President, CDU Information Technology Student Association** (Jul 2025 to Jul 2026).
- Student representative on CDU's Learning and Teaching Committee, Your Voice Student Network, and the Indian Student Forum executive; Senior Buddy Mentor for new international students.

### Recognition

- **Vice-Chancellor recognition**, Charles Darwin University (Jul 2025), for the Data Bytes workshop series.
- **On the Spot Award**, UniLodge Australia (Nov 2025), for leadership during Severe Tropical Cyclone Fina.

### Tools

- **Remote sensing:** Google Earth Engine, Sentinel-1 radar, Sentinel-2 and MODIS time series, NAFI burnt-area and hotspot archives.
- **Machine learning:** gradient boosting, random forests, LSTMs, deep-learning audio classifiers, spatial and temporal cross-validation, calibration checks.
- **Spatial:** GeoPandas, GDAL, QGIS and PyQGIS, H3, GDA2020, with delivery as GeoPackage, shapefile, KMZ and GeoJSON.
- **Field monitoring:** AudioMoth acoustic recorders, KoboToolbox and XLSForm.
- **Data quality:** pre-registered analysis plans, provenance from every figure to its source, record matching and reconciliation at scale.
- **Engineering:** Python, SQL and PostgreSQL, FastAPI, Docker, GitHub Actions, React, MapLibre GL, Power BI and AWS.

</details>

## This year

<a href="https://github.com/harshrastogii"><picture><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/harshrastogii/harshrastogii/main/assets/pulse-narrow.svg"><img width="100%" src="./assets/pulse.svg" alt="My GitHub contributions over the last year, one blade for each day."></picture></a>

<sub>Redrawn every morning by [a scheduled workflow](./.github/workflows/field-signal.yml). Artwork built by [these scripts](./scripts). Satellite imagery: Digital Earth Australia, Geoscience Australia, CC BY 4.0. Fire: NAFI, Charles Darwin University. Protected areas: CAPAD 2024 and IBRA v7, DCCEEW, CC BY 4.0. Terrain: AWS Terrain Tiles (SRTM) and Sentinel-2 cloudless 2016 by EOX, contains modified Copernicus Sentinel data, CC BY 4.0. Road closures: NT Government, CC BY 4.0. Lettering: Overpass, SIL Open Font License.</sub>
