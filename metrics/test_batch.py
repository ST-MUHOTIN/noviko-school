import io
import json
import unittest
from batch import process


class BatchTests(unittest.TestCase):
    def test_valid_and_invalid_lines(self):
        record = {"platform": "tiktok", "source_id": "demo",
                  "observed_at": "2026-12-01T12:00:00Z", "metrics": {"likes": 0}}
        source = io.StringIO(json.dumps(record) + "\ninvalid\n" + json.dumps(record) + "\n")
        output, errors = io.StringIO(), io.StringIO()
        self.assertEqual(process(source, output, errors), 1)
        self.assertEqual(len(output.getvalue().splitlines()), 2)
        self.assertIn("line 2:", errors.getvalue())
        self.assertEqual(json.loads(output.getvalue().splitlines()[0])["metrics"]["likes"], 0)

    def test_blank_lines(self):
        self.assertEqual(process(io.StringIO("\n"), io.StringIO(), io.StringIO()), 0)


if __name__ == "__main__":
    unittest.main()
