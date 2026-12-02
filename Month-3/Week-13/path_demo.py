from pathlib import Path

folder = Path(r"Month-3\Month_3_starter_data\data\raw\lga_facilities")
print("Folder exists", folder.exists())

for path in sorted(folder.glob("*.csv")):
    print(path.name, "| stem", path.stem, "| suffix", path.suffix)

output = Path(r"Month-3\Month_3_starter_data\data\processed") / "lga_points"
output.mkdir(parents=True, exist_ok=True)
print("output folder ready:", output)
