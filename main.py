import json
import csv
import argparse
from typing import List, Optional

def convert_json_to_csv(json_file: str, csv_file: str) -> None:
    """
    Convert a JSON file to CSV format.

    Args:
        json_file (str): Path to the input JSON file.
        csv_file (str): Path to the output CSV file.

    Raises:
        FileNotFoundError: If either the JSON or CSV file does not exist.
        ValueError: If the JSON file is empty or malformed.
    """

    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: File '{json_file}' not found.")
        return
    except json.JSONDecodeError as e:
        print(f"Error: Failed to parse JSON in file '{json_file}'. {e}")
        return

    if not data:
        print("Error: Empty JSON file.")
        return

    # Extract header from the first item in the JSON array (assuming it's an array)
    try:
        headers = list(data[0].keys())
    except IndexError:
        raise ValueError("JSON file is empty or malformed.")

    with open(csv_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers)

        # Write header
        writer.writeheader()

        # Write data
        for item in data:
            writer.writerow(item)


def main() -> None:
    """
    Entry point for the CLI tool.
    """

    parser = argparse.ArgumentParser(description='JSON to CSV converter')
    parser.add_argument('-i', '--input_json', required=True, help='Path to input JSON file')
    parser.add_argument('-o', '--output_csv', required=True, help='Path to output CSV file')

    args = parser.parse_args()

    try:
        convert_json_to_csv(args.input_json, args.output_csv)
        print(f"JSON converted to CSV and saved to '{args.output_csv}'")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()