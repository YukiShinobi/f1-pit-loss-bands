import io
import unittest
from pathlib import Path

from pit_loss_bands import analyse, read_rows

SAMPLE = Path(__file__).with_name("example.csv").read_text(encoding="utf-8")
HEADER = SAMPLE.splitlines()[0] + "\n"


def run(data):
    return analyse(read_rows(io.StringIO(HEADER + data)))


class TestAnalysis(unittest.TestCase):
    def test_example(self):
        result = analyse(read_rows(io.StringIO(SAMPLE)))
        self.assertEqual((result["green"]["median_loss_s"], result["SC"]["median_loss_s"]), (22, 13.2))

    def test_boundary(self):
        self.assertEqual(run("a,SC,8,9")["SC"]["negative_losses"], 1)

    def test_invalid_scenario(self):
        with self.assertRaises(ValueError):
            run('a,SC,8,9\na,SC,8,9')

    def test_bad_input(self):
        for data in ("", HEADER, HEADER + HEADER, HEADER + SAMPLE.splitlines()[1] + ",extra"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                read_rows(io.StringIO(data))

    def test_missing_and_nonfinite_measurements(self):
        cells = SAMPLE.splitlines()[1].split(",")
        for value in ("", "NaN", "-inf", "inf"):
            cells[2] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                run(",".join(cells))


if __name__ == "__main__":
    unittest.main()
