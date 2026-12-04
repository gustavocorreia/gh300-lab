import argparse
import csv
import json
from pathlib import Path
from typing import Union


def convert_csv_to_json(csv_path: Union[str, Path], json_path: Union[str, Path]) -> None:
    with Path(csv_path).open("r", encoding="utf-8", newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))

    with Path(json_path).open("w", encoding="utf-8") as json_file:
        json.dump(rows, json_file, ensure_ascii=False, indent=2)
        json_file.write("\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert a CSV file to a JSON array.")
    parser.add_argument("csv_path", help="Path to the input CSV file")
    parser.add_argument("json_path", help="Path to the output JSON file")
    args = parser.parse_args()

    convert_csv_to_json(args.csv_path, args.json_path)


if __name__ == "__main__":
    main()
