"""Tests for the file_utils module."""

import json
import os
import pytest
from src.file_utils import (
    read_text_file,
    write_text_file,
    append_to_file,
    read_json_file,
    write_json_file,
    read_csv_file,
    write_csv_file,
    get_file_size,
    file_exists,
    list_files,
    count_lines,
    find_files,
)


@pytest.fixture
def tmp_dir(tmp_path):
    return tmp_path


class TestTextFileOperations:
    def test_write_and_read(self, tmp_dir):
        path = str(tmp_dir / "test.txt")
        write_text_file(path, "hello world")
        assert read_text_file(path) == "hello world"

    def test_append(self, tmp_dir):
        path = str(tmp_dir / "append.txt")
        write_text_file(path, "line1\n")
        append_to_file(path, "line2\n")
        content = read_text_file(path)
        assert content == "line1\nline2\n"


class TestJsonFileOperations:
    def test_write_and_read(self, tmp_dir):
        path = str(tmp_dir / "data.json")
        data = {"name": "test", "values": [1, 2, 3]}
        write_json_file(path, data)
        result = read_json_file(path)
        assert result == data

    def test_write_with_indent(self, tmp_dir):
        path = str(tmp_dir / "indented.json")
        data = {"key": "value"}
        write_json_file(path, data, indent=4)
        content = read_text_file(path)
        assert "    " in content


class TestCsvFileOperations:
    def test_write_and_read(self, tmp_dir):
        path = str(tmp_dir / "data.csv")
        data = [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]
        write_csv_file(path, data)
        result = read_csv_file(path)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"
        assert result[1]["age"] == "25"

    def test_write_with_fieldnames(self, tmp_dir):
        path = str(tmp_dir / "ordered.csv")
        data = [{"b": "2", "a": "1"}]
        write_csv_file(path, data, fieldnames=["a", "b"])
        result = read_csv_file(path)
        assert result[0]["a"] == "1"

    def test_write_empty_data(self, tmp_dir):
        path = str(tmp_dir / "empty.csv")
        write_csv_file(path, [])
        assert not os.path.exists(path)


class TestFileInfo:
    def test_get_file_size(self, tmp_dir):
        path = str(tmp_dir / "sized.txt")
        write_text_file(path, "12345")
        assert get_file_size(path) == 5

    def test_file_exists(self, tmp_dir):
        path = str(tmp_dir / "exists.txt")
        assert file_exists(path) is False
        write_text_file(path, "content")
        assert file_exists(path) is True

    def test_count_lines(self, tmp_dir):
        path = str(tmp_dir / "lines.txt")
        write_text_file(path, "line1\nline2\nline3\n")
        assert count_lines(path) == 3


class TestDirectoryOperations:
    def test_list_files(self, tmp_dir):
        write_text_file(str(tmp_dir / "a.txt"), "a")
        write_text_file(str(tmp_dir / "b.py"), "b")
        write_text_file(str(tmp_dir / "c.txt"), "c")

        all_files = list_files(str(tmp_dir))
        assert "a.txt" in all_files
        assert "b.py" in all_files

        txt_files = list_files(str(tmp_dir), extension=".txt")
        assert "a.txt" in txt_files
        assert "c.txt" in txt_files
        assert "b.py" not in txt_files

    def test_list_files_nonexistent_dir(self):
        with pytest.raises(FileNotFoundError):
            list_files("/nonexistent/path")

    def test_find_files(self, tmp_dir):
        sub = tmp_dir / "subdir"
        sub.mkdir()
        write_text_file(str(tmp_dir / "root.py"), "x")
        write_text_file(str(sub / "nested.py"), "y")
        write_text_file(str(sub / "other.txt"), "z")

        results = find_files(str(tmp_dir), "*.py")
        assert len(results) == 2
        assert any("root.py" in r for r in results)
        assert any("nested.py" in r for r in results)
