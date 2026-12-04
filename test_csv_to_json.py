import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from csv_to_json import convert_csv_to_json


class ConvertCsvToJsonTests(unittest.TestCase):
    def test_converts_csv_rows_and_preserves_utf8(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "input.csv"
            json_path = Path(temp_dir) / "output.json"
            csv_path.write_text(
                'name,age,note\nAda,36,"Mathematician, programmer"\nÉlodie,28,Développeuse\n',
                encoding="utf-8",
            )

            convert_csv_to_json(csv_path, json_path)

            self.assertEqual(
                json.loads(json_path.read_text(encoding="utf-8")),
                [
                    {
                        "name": "Ada",
                        "age": "36",
                        "note": "Mathematician, programmer",
                    },
                    {"name": "Élodie", "age": "28", "note": "Développeuse"},
                ],
            )

    def test_header_only_csv_produces_empty_array(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "input.csv"
            json_path = Path(temp_dir) / "output.json"
            csv_path.write_text("name,age\n", encoding="utf-8")

            convert_csv_to_json(csv_path, json_path)

            self.assertEqual(json.loads(json_path.read_text(encoding="utf-8")), [])

    def test_command_line_converts_file(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "input.csv"
            json_path = Path(temp_dir) / "output.json"
            csv_path.write_text("city,country\nLisbon,Portugal\n", encoding="utf-8")

            result = subprocess.run(
                [sys.executable, "csv_to_json.py", str(csv_path), str(json_path)],
                check=False,
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(
                json.loads(json_path.read_text(encoding="utf-8")),
                [{"city": "Lisbon", "country": "Portugal"}],
            )


if __name__ == "__main__":
    unittest.main()
