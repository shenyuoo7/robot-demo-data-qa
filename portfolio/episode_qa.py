"""Audit frame and timestamp alignment in a LeRobot Parquet shard."""
import argparse
from collections import defaultdict
import hashlib
import json
import math
from pathlib import Path


COLUMNS = ("episode_index", "frame_index", "timestamp")


def audit_rows(rows, fps, tolerance):
    if not math.isfinite(fps) or fps <= 0 or not math.isfinite(tolerance) or tolerance < 0:
        raise ValueError("fps must be positive and tolerance must be nonnegative")
    by_episode = defaultdict(list)
    for row in rows:
        episode, frame, stamp = (row[column] for column in COLUMNS)
        if type(episode) is not int or type(frame) is not int or min(episode, frame) < 0:
            raise ValueError("episode_index and frame_index must be nonnegative integers")
        if type(stamp) not in (int, float) or not math.isfinite(stamp):
            raise ValueError(f"invalid timestamp at episode {episode}, frame {frame}")
        by_episode[episode].append((frame, stamp))

    report = []
    for episode, frames in sorted(by_episode.items()):
        issues = []
        previous = None
        previous_stamp = None
        for frame, stamp in sorted(frames):
            if frame == previous:
                issues.append({"frame_index": frame, "code": "duplicate_frame"})
            elif previous is not None and frame > previous + 1:
                issues.append({"frame_index": frame, "code": "frame_gap",
                               "missing": [previous + 1, frame - 1]})
            if previous_stamp is not None and stamp < previous_stamp:
                issues.append({"frame_index": frame, "code": "clock_reversal"})
            if abs(stamp - frame / fps) > tolerance:
                issues.append({"frame_index": frame, "code": "clock_offset",
                               "timestamp": stamp, "expected": frame / fps})
            previous, previous_stamp = frame, stamp
        report.append({"episode_index": episode, "frames": len(frames), "issues": issues})
    return report


def audit_parquet(path, fps, tolerance):
    import pyarrow.parquet as parquet

    path = Path(path)
    with path.open("rb") as source:
        fingerprint = hashlib.file_digest(source, "sha256").hexdigest()
        source.seek(0)
        shard = parquet.ParquetFile(source)
        batches = shard.iter_batches(columns=COLUMNS)
        rows = (row for batch in batches for row in batch.to_pylist())
        episodes = audit_rows(rows, fps, tolerance)
    return {"source": path.name, "sha256": fingerprint, "episodes": episodes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parquet", type=Path)
    rate = parser.add_mutually_exclusive_group(required=True)
    rate.add_argument("--fps", type=float)
    rate.add_argument("--info", type=Path, help="LeRobot meta/info.json")
    parser.add_argument("--tolerance", type=float, default=0.001, help="seconds")
    args = parser.parse_args()
    fps = args.fps
    if args.info:
        fps = json.loads(args.info.read_text(encoding="utf-8"))["fps"]
    print(json.dumps(audit_parquet(args.parquet, fps, args.tolerance), indent=2))


if __name__ == "__main__":
    main()
