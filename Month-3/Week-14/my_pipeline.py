
from my_ward_tools import (
    read,
    crs_and_validity,
    reach,
    check,
    make_map
)



def main():

    lga, facilities, admin_boundaries = read(
    r"Geo-Dev-Lab\week 3\Lagos_Health_and_LGA.gpkg",
    "lagos_lga",

    r"Geo-Dev-Lab\Week 4\Lagos_lga_and_health.gpkg",
    "health_facilities__health_facilities_lagos",

    r"Geo-Dev-Lab\Week 4\Lagos_lga_and_health.gpkg",
    "lagos_adm_boundaries"
)


    lga, facilities, admin_boundaries = crs_and_validity(
        lga,
        facilities,
        admin_boundaries
    )

    counts, lga_area, nearest = reach(
        lga,
        facilities,
        admin_boundaries
    )

    check(
        lga,
        facilities,
        counts,
        lga_area,
        nearest
    )

    make_map(
        lga,
        facilities
    )


if __name__ == "__main__":
    main()
