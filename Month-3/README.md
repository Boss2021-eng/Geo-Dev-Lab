# Month 3: Geospatial Python Automation
## The Question
Which health facilities in Lagos LGA are closest to the LGAS in Lagos LGAs.

## What the pipeline does
The pipeline consists of five stages:

(a) Load() – Reads wards, facilities, population data, DEMs, and NDVI.

(b) Prepare() – Projects the data into a consistent CRS and repairs invalid geometries.

(c) Analyse() – Calculates areas, facility counts, and distances of facilities from the LGA boundaries.

(d) Check() – Validates the results.

(e) Export() – Exports the results as a map.

## How to run it
1. Clone the repository and run `uv sync' to install the environment.
2. Put the input files in place (see data-notes.md for sources).
3. From the repository root: `uv run Month-3\Week-14\pipeline.py`

## Inputs

## Outputs

## Findings

## Limitations


## [[Week 10] (Project Link)](https://github.com/Boss2021-eng/Geo-Dev-Lab/tree/main/Month-3/Week-10)

- Loaded, inspected, joined and visualised the Month 3 starter datasets using GeoPandas.
- Developed and executed `my_explore.py` as part of the independent challenge, using my Month 1 Lagos administrative and health facility dataset ([Lagos_Health_and_LGA.gpkg](https://github.com/Boss2021-eng/Geo-Dev-Lab/blob/main/week%203/Lagos_Health_and_LGA.gpkg))
- Extracted and processed the health facility data from Month 1, successfully saving all 2,320 facilities in EPSG:4326 ([facilities_independent.gpkg](https://github.com/Boss2021-eng/Geo-Dev-Lab/blob/main/Month-3/Week-10/Independent_challenge/files/facilities_independent.gpkg)) using ([my_points.py](https://github.com/Boss2021-eng/Geo-Dev-Lab/blob/main/Month-3/Week-10/Independent_challenge/my_points.py))
- Enriched the Lagos LGA shapefile from Week 2 with estimated population data from the LGA population CSV. Successfully performed a left join, matching all 20 LGAs using  ([my_join.py](https://github.com/Boss2021-eng/Geo-Dev-Lab/blob/main/Month-3/Week-10/Independent_challenge/my_join.py))
- Created a map showing Lagos LGA boundaries and the first 20 healthcare facilities to avoid overcrowding ([lagos_facilities_map.png](https://github.com/Boss2021-eng/Geo-Dev-Lab/blob/main/Month-3/Week-10/Independent_challenge/files/lagos_facilities_map.png)) using ([my_make_map.py](https://github.com/Boss2021-eng/Geo-Dev-Lab/blob/main/Month-3/Week-10/Independent_challenge/my_make_map.py))

## [[Week 11] (Project Link)](https://github.com/Boss2021-eng/Geo-Dev-Lab/tree/main/Month-3/Week-11):
Through this week's exercises, I gained practical experience in:

- Reprojecting geographic datasets into an appropriate projected CRS for area and distance calculations.
- Using spatial joins to count features within administrative boundaries.
- Applying nearest spatial joins to identify the closest facilities and calculate distances.
- Working with buffer, overlay, clip and dissolve operations to manipulate spatial datasets.
- Validating polygon geometries before performing spatial analysis.
- Visualising spatial relationships between administrative boundaries and point datasets.

## [[Week 12] (Project Link)](https://github.com/Boss2021-eng/Geo-Dev-Lab/tree/main/Month-3/Week-12):
- Loaded and inspected Landsat 8 Collection 2 Level-2 (L2SP) imagery for Lagos using my_inspect.py. Worked with scene LC08_L2SP_191055_20261104_20261116_02_T1, acquired on 4 November 2026, covering WRS-2 Path 191 and Row 055.

- Examined Landsat scene metadata, including acquisition date, processing level, spatial resolution, spectral bands and surface reflectance properties using my_inspect.py.

- Generated a Normalized Difference Water Index (NDWI) map using Landsat 8 Bands 3 (Green) and 5 (Near Infrared), applying surface reflectance scaling factors and using my_index.py and myplot.py for index calculation and visualization.

- Loaded and inspected SRTM 1 Arc-Second Global Digital Elevation Model (DEM) data for Lagos to examine elevation characteristics.

- Performed zonal statistical analysis on the Lagos DEM to derive elevation statistics and calculate mean elevation values across health facility locations.



## [[Week 13] (Project Link)](https://github.com/Boss2021-eng/Geo-Dev-Lab/tree/main/Month-3/Week-13)

- Implemented batch processing to convert CSV files containing coordinate data into geospatial point layers and saved the outputs as GeoPackage files.
  
- Generated batch_summary.csv and batch_run.log to record the number of features converted and the processing status of each file.
  
- Batch-clipped all Nigerian administrative boundary Shapefiles to the Lagos study area boundary.
  
- Generated my_batch_summary.csv and my_batch_run.log to document the number of features clipped and the processing status of each Shapefile.
-  Performed zonal statistical analysis on the Lagos DEM to derive elevation statistics and calculate mean elevation across health facility locations.

  ## [[Week 14] (Project Link)](https://github.com/Boss2021-eng/Geo-Dev-Lab/tree/main/Month-3/Week-14)
  - Built a pipeline involving five stages for geospatial analysis
  


