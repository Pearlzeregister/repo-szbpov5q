"""File handling utilities."""

import csv
import json
import os


def read_text_file(filepath):
    """Read and return the contents of a text file."""
    with open(filepath, "r") as f:
        return f.read()


def write_text_file(filepath, content):
    """Write content to a text file."""
    with open(filepath, "w") as f:
        f.write(content)


def append_to_file(filepath, content):
    """Append content to a text file."""
    with open(filepath, "a") as f:
        f.write(content)


def read_json_file(filepath):
    """Read and parse a JSON file."""
    with open(filepath, "r") as f:
        return json.load(f)


def write_json_file(filepath, data, indent=2):
    """Write data to a JSON file."""
    with open(filepath, "w") as f:
        json.dump(data, f, indent=indent)


def read_csv_file(filepath):
    """Read a CSV file and return a list of dictionaries."""
    with open(filepath, "r", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv_file(filepath, data, fieldnames=None):
    """Write a list of dictionaries to a CSV file."""
    if not data:
        return
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def get_file_size(filepath):
    """Return the size of a file in bytes."""
    return os.path.getsize(filepath)


def file_exists(filepath):
    """Check if a file exists."""
    return os.path.isfile(filepath)


def list_files(directory, extension=None):
    """List files in a directory, optionally filtered by extension."""
    if not os.path.isdir(directory):
        raise FileNotFoundError(f"Directory not found: {directory}")
    files = os.listdir(directory)
    if extension:
        files = [f for f in files if f.endswith(extension)]
    return sorted(files)


def count_lines(filepath):
    """Count the number of lines in a text file."""
    with open(filepath, "r") as f:
        return sum(1 for _ in f)


def find_files(directory, pattern):
    """Recursively find files matching a pattern in a directory."""
    import fnmatch

    matches = []
    for root, _, filenames in os.walk(directory):
        for filename in filenames:
            if fnmatch.fnmatch(filename, pattern):
                matches.append(os.path.join(root, filename))
    return sorted(matches)
