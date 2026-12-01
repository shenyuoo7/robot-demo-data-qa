import tempfile
import unittest
from pathlib import Path

from episode_qa import audit_rows, audit_parquet


class EpisodeQATest(unittest.TestCase):
    def test_good_and_bad_episode_are_reported_separately(self):
        data = [
            {"episode_index": 2, "frame_index": 0, "timestamp": 0.0},
            {"episode_index": 2, "frame_index": 1, "timestamp": .1},
            {"episode_index": 3, "frame_index": 0, "timestamp": 0.0},
            {"episode_index": 3, "frame_index": 2, "timestamp": .3},
        ]
        report = audit_rows(data, 10, .01)
        self.assertEqual(report[0]["issues"], [])
        self.assertEqual({issue["code"] for issue in report[1]["issues"]}, {"frame_gap", "clock_offset"})

    def test_native_parquet_reader_and_identifier(self):
        import pyarrow as pa
        import pyarrow.parquet as pq

        with tempfile.TemporaryDirectory() as temp:
            file = Path(temp) / "sample.parquet"
            pq.write_table(pa.table({
                "episode_index": [5, 5], "frame_index": [0, 1], "timestamp": [0.0, .05],
            }), file, row_group_size=1)
            result = audit_parquet(file, 20, .001)
            self.assertEqual(result["episodes"][0]["episode_index"], 5)
            self.assertEqual(result["episodes"][0]["issues"], [])
            self.assertEqual(len(result["sha256"]), 64)
