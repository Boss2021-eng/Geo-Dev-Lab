# Month 3: Creating A Geospatial Pipeline For Automation
## The Question
Which health facilities in Lagos LGA are closest to the LGAS in Lagos LGAs.

## What Does the Pipeline Do?

The pipeline processes geospatial data to assess the distribution of healthcare facilities across Local Government Areas (LGAs) in Lagos State. It calculates the area of each LGA, counts healthcare facilities within each LGA, identifies the selected healthcare facility and its distance from the LGA, and validates the results before exporting them for mapping.

## How to run it
1. Clone the repository and run `uv sync' to install the environment.
2. Put the input files in place (see data-notes.md for sources).
3. From the repository root: `uv run Month-3\Week-14\pipeline.py`

## What Are the Inputs?

The pipeline uses the following geospatial datasets:

- **Lagos LGA Boundaries:** Polygon data representing the Local Government Areas in Lagos State.
- **Lagos Administrative Boundaries:** Administrative boundary data used to define the study area.
- **Health Facility Data:** Point data representing healthcare facilities across Lagos State.

## What Are the Outputs?

The pipeline produces a tabular summary of healthcare facilities and their associated LGAs, including the calculated distance in kilometres (km).

| S/N | LGA              | Selected Health Facility              | Distance (km) |
| --: | ---------------- | ------------------------------------- | ------------: |
|   0 | Agege            | Mayfair Medical Center                |          0.27 |
|   1 | Ajeromi-Ifelodun | Cardoso Catholic Clinic               |          0.30 |
|   2 | Alimosho         | Ogbomoshotedo Community Health Centre |          0.12 |
|   3 | Amuwo-Odofin     | Female Prison Primary Health Center   |          1.70 |
|   4 | Apapa            | Sacred Heart Clinic                   |          0.30 |
|   5 | Badagry          | Sakdos Tradomedical                   |          0.16 |
|   6 | Epe              | Papa Primary Health Care Center       |          3.24 |
|   7 | Eti-Osa          | Baefem Specialist Hospital            |          0.77 |
|   8 | Ibeju-Lekki      | Ibeju Health Center                   |          2.92 |
|   9 | Ifako-Ijaiye     | Emerald Clinic                        |          0.35 |
|  10 | Ikeja            | Alban Specialist Hospital             |          0.17 |
|  11 | Ikorodu          | Elepe Primary Health Center           |          0.17 |
|  12 | Kosofe           | Leye Clinic                           |          0.58 |
|  13 | Lagos Island     | Massey Health Post                    |          0.08 |

The pipeline also produces a [map](https://github.com/Boss2021-eng/Geo-Dev-Lab/blob/main/Month-3/Week-14/outputs/lagos_health_facilities.png) showing the distribution of healthcare facilities across Lagos State.

## What Are the Key Findings?

- The analysis identifies a selected healthcare facility for each of the 14 LGAs included in the output.
- Lagos Island has the shortest reported distance at **0.08 km**, while Epe has the longest reported distance at **3.24 km**.
- The results demonstrate how geospatial analysis can be used to examine the spatial distribution of healthcare facilities across administrative areas .

## What Are the Limitations?

- The analysis covers only the LGAs included in the output and does not represent all 20 LGAs in Lagos State.
- The calculated distances depend on the distance measurement method and the coordinate reference system used.
- The nearest facility based on spatial distance may not be the most accessible facility due to road networks, traffic conditions, transportation costs, or physical barriers.
- The analysis does not account for healthcare facility capacity, service quality, staffing, or population demand.
- The selected facility and distance should be interpreted according to the pipeline's distance calculation method.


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


  


