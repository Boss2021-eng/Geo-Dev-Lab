
"""
Clip every Shapefile in an input folder to the study area boundary.

The study area is an LGA boundary Shapefile.
The input folder contains administrative boundary Shapefiles.

Run from the root of your repository:
    uv run "Month-3/Week-13/my_batch.py"
"""

# Imports
import logging
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd


# specifying the folders

# The week 13 base folder
BASE_FOLDER = Path("Month-3") / "Week-13"

# Folder containing the administrative boundary layers
INPUT_FOLDER = BASE_FOLDER / "nga_admin_boundaries"

# Shapefile containing the LGA study area
STUDY_AREA_FILE = BASE_FOLDER / "Lagos_Boundaries" / "Lagos_adm_boundaries.shp"

# Output folder for clipped layers
OUTPUT_FOLDER = BASE_FOLDER / "clipped_nga_admin_boundaries"

# Summary and log files
SUMMARY_FILE = BASE_FOLDER / "my_batch_summary.csv"
LOG_FILE = BASE_FOLDER / "my_batch_run.log"

# CRS used for clipping
WORKING_CRS = "EPSG:32631"

# Whether to overwrite existing output files
OVERWRITE = False


# logging the files

BASE_FOLDER.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logging.getLogger("pyogrio").setLevel(logging.WARNING)


# function to load the study area
def load_study_area(study_area_file):
    """
    Read the study area Shapefile and reproject it
    to the working CRS.
    """

    study_area = gpd.read_file(study_area_file)
    # if the file is empty
    if study_area.empty:
        raise ValueError("Study area Shapefile is empty")
    # if the study area has no defined Reference system
    if study_area.crs is None:
        raise ValueError(
            "Study area Shapefile has no defined CRS"
        )
    # convert to the specified reference system
    study_area = study_area.to_crs(WORKING_CRS)

    # Combine all study area polygons into one geometry
    study_area_geometry = study_area.geometry.union_all()

    return study_area_geometry


# To clip the study area 

def clip_to_study_area(file_path, study_area_geometry):
    """
    Clip an administrative boundary Shapefile
    to the study area polygon.
    """

    layer = gpd.read_file(file_path)

    if layer.empty:
        raise ValueError("Input Shapefile is empty")

    if layer.crs is None:
        raise ValueError(
            f"Input Shapefile has no defined CRS: {file_path.name}"
        )

    # Reproject input layer to the working CRS
    layer = layer.to_crs(WORKING_CRS)

    # Remove missing geometries
    layer = layer.loc[layer.geometry.notna()].copy()

    # Clip the layer to the study area
    clipped_layer = gpd.clip(
        layer,
        study_area_geometry
    )

    # Remove empty geometries
    clipped_layer = clipped_layer.loc[
        ~clipped_layer.geometry.is_empty
    ].copy()

    return clipped_layer


# process the shapefile and save result as geopackage

def process_one(file_path, study_area_geometry):
    """
    Clip one Shapefile and save the result as GeoPackage.
    """

    out_path = OUTPUT_FOLDER / f"{file_path.stem}.gpkg"

    if out_path.exists() and not OVERWRITE:
        logging.info(
            "Skipping %s, output already exists",
            file_path.name
        )

        return {
            "file": file_path.name,
            "status": "skipped",
            "features": None
        }

    clipped_layer = clip_to_study_area(
        file_path,
        study_area_geometry
    )

    if clipped_layer.empty:
        logging.warning(
            "No features intersect the study area: %s",
            file_path.name
        )

    # Write clipped layer to GeoPackage
    clipped_layer.to_file(
        out_path,
        layer=file_path.stem,
        driver="GPKG"
    )

    logging.info(
        "Clipped %s: %d features",
        file_path.name,
        len(clipped_layer)
    )

    return {
        "file": file_path.name,
        "status": "done",
        "features": len(clipped_layer)
    }

# main code

def main():
    start = time.perf_counter()

    results = []

    OUTPUT_FOLDER.mkdir(
        parents=True,
        exist_ok=True
    )

    # Load the study area once
    study_area_geometry = load_study_area(
        STUDY_AREA_FILE
    )

    # Find all Shapefiles in the input folder
    shapefiles = sorted(
        INPUT_FOLDER.glob("*.shp")
    )

    if not shapefiles:
        logging.warning(
            "No Shapefiles found in %s",
            INPUT_FOLDER
        )
        return

    logging.info(
        "Found %d Shapefiles",
        len(shapefiles)
    )

    for file_path in shapefiles:
        try:
            result = process_one(
                file_path,
                study_area_geometry
            )

            results.append(result)

        except Exception as error:
            logging.error(
                "Failed on %s: %s",
                file_path.name,
                error
            )

            results.append({
                "file": file_path.name,
                "status": "failed",
                "features": None
            })

    # Create summary CSV
    summary = pd.DataFrame(results)

    summary["features"] = summary["features"].astype(
        "Int64"
    )

    summary.to_csv(
        SUMMARY_FILE,
        index=False
    )

    elapsed = time.perf_counter() - start

    logging.info(
        "Finished %d files in %.1f seconds",
        len(results),
        elapsed
    )

    logging.info(
        "Clipped layers saved to: %s",
        OUTPUT_FOLDER
    )

    logging.info(
        "Summary saved to: %s",
        SUMMARY_FILE
    )




if __name__ == "__main__":
    main()
