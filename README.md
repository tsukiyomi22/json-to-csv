# JSON to CSV Converter
========================

A Python CLI tool converting JSON files to CSV format.

### Features
------------

* Converts JSON files to CSV format
* Supports nested JSON objects and arrays
* Customizable field mappings
* Error handling for invalid input

### Installation
---------------

```bash
pip install -r requirements.txt
```

### Usage Examples
-----------------

To convert a JSON file:

```bash
python json_to_csv.py --input input.json --output output.csv
```

Convert all JSON files in the current directory to CSV:

```bash
find . -name "*.json" | xargs python json_to_csv.py --output -
```

### Requirements
---------------

* Python 3.8+
* `click` for CLI functionality
* `pandas` for data manipulation

### Note
-----

This project is still in development and may contain bugs or security vulnerabilities.