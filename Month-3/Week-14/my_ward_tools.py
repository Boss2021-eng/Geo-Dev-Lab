
import geopandas as gpd
import matplotlib.pyplot as plt
from pathlib import Path


def read(lga_path, lga_layer,
         facilities_path, facilities_layer,
         admin_path, admin_layer):
    """Read the LGA, health facilities and administrative boundaries."""

    lga = gpd.read_file(
        lga_path,
        layer=lga_layer
    )

    facilities = gpd.read_file(
        facilities_path,
        layer=facilities_layer
    )

    admin_boundaries = gpd.read_file(
        admin_path,
        layer=admin_layer
    )
    return lga, facilities, admin_boundaries


def crs_and_validity(lga, facilities, admin_boundaries):
    """Check CRS, reproject layers and correct invalid geometries."""

    layers = {
        "LGA": lga,
        "Facilities": facilities,
        "Administrative boundaries": admin_boundaries
    }

    for name, layer in layers.items():

        if layer.crs is None:
            raise ValueError(f"{name} has no CRS defined.")

        print(f"{name} CRS:", layer.crs)

        invalid_count = (~layer.geometry.is_valid).sum()
        print(f"{name} invalid geometries:", invalid_count)

    # Reproject all layers to UTM Zone 31N
    lga_utm = lga.to_crs(epsg=32631)
    facilities_utm = facilities.to_crs(epsg=32631)
    admin_utm = admin_boundaries.to_crs(epsg=32631)

    # Repair invalid geometries
    lga_utm.geometry = lga_utm.geometry.make_valid()
    facilities_utm.geometry = facilities_utm.geometry.make_valid()
    admin_utm.geometry = admin_utm.geometry.make_valid()

    print("LGA valid:", lga_utm.geometry.is_valid.all())
    print("Facilities valid:", facilities_utm.geometry.is_valid.all())
    print("Administrative boundaries valid:",
          admin_utm.geometry.is_valid.all())

    return lga_utm, facilities_utm, admin_utm


def reach(lga, facilities, admin_boundaries):
    """Calculate facility counts, LGA areas and nearest facilities."""

    # Count health facilities within each LGA
    joined = gpd.sjoin(
        facilities,
        lga[["adm2_name", "geometry"]],
        how="left",
        predicate="within"
    )

    counts = (
        joined.groupby("adm2_name")
        .size()
        .rename("facility_count")
        .reset_index()
    )

    # Include LGAs with zero facilities
    counts = lga[["adm2_name"]].merge(
        counts,
        on="adm2_name",
        how="left"
    )

    counts["facility_count"] = (
        counts["facility_count"].fillna(0).astype(int)
    )

    print("\nFacility count per LGA:")
    print(counts)

    print(
        "Total facilities assigned:",
        counts["facility_count"].sum(),
        "of",
        len(facilities)
    )

    # Calculate LGA area in square kilometres
    lga_area = lga[["adm2_name", "geometry"]].copy()
    lga_area["area_km2"] = lga_area.geometry.area / 1_000_000

    print(
        "\nTotal Lagos LGA area:",
        round(lga_area["area_km2"].sum(), 2),
        "km²"
    )

    # Calculate LGA centroids
    centres = lga[["adm2_name", "geometry"]].copy()
    centres["geometry"] = centres.geometry.centroid

    # Find the nearest health facility to each LGA centroid
    nearest = gpd.sjoin_nearest(
        centres,
        facilities[["prmry_name", "geometry"]],
        how="left",
        distance_col="distance_m"
    )

    nearest["distance_km"] = (
        nearest["distance_m"] / 1000
    ).round(2)

    print("\nNearest health facility to each LGA centroid:")
    print(
        nearest[
            ["adm2_name", "prmry_name", "distance_km"]
        ]
    )

    return counts, lga_area, nearest


def check(lga, facilities, counts, lga_area, nearest):
    """Check the completeness and consistency of the results."""

    total_facilities = len(facilities)
    assigned_facilities = counts["facility_count"].sum()

    print("\n--- PIPELINE CHECKS ---")

    print("Total health facilities:", total_facilities)
    print("Facilities assigned to LGAs:", assigned_facilities)

    print(
        "Unassigned facilities:",
        total_facilities - assigned_facilities
    )

    print("Number of LGAs:", len(lga))
    print("Number of LGA count records:", len(counts))

    print(
        "Missing facility counts:",
        counts["facility_count"].isna().sum()
    )

    print(
        "Missing LGA areas:",
        lga_area["area_km2"].isna().sum()
    )

    print(
        "Missing nearest facility:",
        nearest["prmry_name"].isna().sum()
    )

    # Check for duplicate LGA records
    print(
        "Duplicate LGA names:",
        counts["adm2_name"].duplicated().sum()
    )

    if assigned_facilities == total_facilities:
        print("Check passed: all facilities were assigned.")
    else:
        print("Check warning: some facilities were not assigned.")



def make_map(lga, facilities):
    """Create and save a map of health facilities in Lagos State."""

    fig, ax = plt.subplots(figsize=(7, 8))

    lga.plot(
        ax=ax,
        color="#E6F2F3",
        edgecolor="#037E8E",
        linewidth=0.7
    )

    facilities.plot(
        ax=ax,
        color="#B71C17",
        markersize=1
    )

    ax.set_title("Health Facilities in Lagos State")
    ax.set_axis_off()

    output_path = Path(
        r"Geo-Dev-Lab\Month-3\Week-14\outputs\lagos_health_facilities.png"
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    fig.savefig(
        output_path,
        dpi=400,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("Map saved:", output_path)
