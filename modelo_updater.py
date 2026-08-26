from pathlib import Path
import re

INPUT_FOLDER = Path("input")
OUTPUT_FOLDER = Path("output")

OUTPUT_FOLDER.mkdir(exist_ok=True)

pattern = re.compile(
    rb"0A(\d{4})3112(\d{4})02954"
)

for file in INPUT_FOLDER.glob("*.210"):

    with open(file, "rb") as f:
        data = f.read()

    match = pattern.search(data)

    if not match:
        print(f"No pattern found: {file.name}")
        continue

    year1 = int(match.group(1))
    year2 = int(match.group(2))

    if year1 != year2:
        print(f"Year mismatch: {file.name}")
        continue

    new_year = year1 + 1

    replacement = (
        f"0A{new_year}3112{new_year}02954"
        .encode("ascii")
    )

    new_data = (
        data[:match.start()]
        + replacement
        + data[match.end():]
    )

    new_filename = file.name.replace(
        str(year1),
        str(new_year),
        1
    )

    output_file = OUTPUT_FOLDER / new_filename

    with open(output_file, "wb") as f:
        f.write(new_data)

    print(
        f"{file.name}: "
        f"{year1} -> {new_year}"
    )
