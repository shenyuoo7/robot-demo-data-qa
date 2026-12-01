# episode_qa

From the repo root, install PyArrow in your environment.

```bash
python -m pip install pyarrow
python -B -m unittest discover -s portfolio -v
python portfolio/episode_qa.py /path/to/local-dataset/data/chunk-000/file-000.parquet --info /path/to/local-dataset/meta/info.json
```

Uses LeRobot's `episode_index`, `frame_index` and `timestamp` columns. The report links findings to the source basename and content hash for review. Frame continuity is checked inside this shard and does not assume the shard starts at frame zero. Videos, camera headers and action values are outside this audit. The test creates and reads native Parquet without downloading a dataset.

Upstream contract reference: [LeRobot visualizer 的 data/chunk-*/file-*.parquet 及 LeRobot v3 数据列](https://github.com/huggingface/lerobot-dataset-visualizer/tree/b9b92eebae6171088f719fab0d97becfcbb40bee).
