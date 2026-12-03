# LeRobot 机械臂示教数据帧序与时钟质检系统

训练前回看机械臂示教时，视频停顿既可能来自拍摄内容，也可能是采集表缺了一帧。LeRobot Dataset Visualizer 从数据集元数据和回合分片加载视频与遥测曲线，让采集人员沿同一时间轴检查画面和动作。工具 `episode_qa.py` 先对本地 Parquet 分片做离线筛查，给数据人员一份带文件名、内容 SHA-256、回合号与问题帧的报告，便于回到对应回合检查。

## 从一段缺帧记录定位问题

样例按每秒 10 帧采集，容许时间偏差为 0.01 秒。第 2 回合包含帧 0、1，对应 0.0、0.1 秒，问题列表为空。第 3 回合只包含帧 0、2，对应 0.0、0.3 秒。后一条记录同时触发两项诊断。

| 诊断 | 第 3 回合的报告 |
| --- | --- |
| `frame_gap` | 在帧 2 处报告缺失区间 `[1, 1]`，定位该补查哪一帧。 |
| `clock_offset` | 帧 2 的预期时间是 2 ÷ 10 = 0.2 秒，与记录的 0.3 秒相差 0.1 秒。 |

读取器只取 `episode_index`、`frame_index` 和 `timestamp` 三列，按回合归集后依帧号核对重号、间断和时间倒退。一个分片可能从回合中段开始，因此只报告分片内相邻帧之间的缺口。时间偏差则始终按帧号除以帧率计算，帧率可由 `--fps` 传入或从 `--info` 指定的 LeRobot 元数据读取。

## 验证记录和 Parquet 读取器

从仓库根目录用 Python 3.11 或以上版本运行。示例把上面的四条记录写入临时 Parquet，再打印逐回合报告。可直接核对第 3 回合的缺帧范围、实际时间和预期时间。

```sh
cd project-extensions/robot-demo-data-qa
python -m pip install pyarrow
python -B - <<'PY'
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import pyarrow as pa
import pyarrow.parquet as pq
from episode_qa import audit_parquet

table = pa.table({"episode_index": [2, 2, 3, 3], "frame_index": [0, 1, 0, 2],
                  "timestamp": [0.0, 0.1, 0.0, 0.3]})
with TemporaryDirectory() as tmp:
    shard = Path(tmp) / "demo.parquet"
    pq.write_table(table, shard, row_group_size=2)
    report = audit_parquet(shard, fps=10, tolerance=0.01)
    print(json.dumps(report["episodes"], indent=2))
PY
python -B -m unittest discover -s . -v
```

第一个用例验证上面的两个回合。另一个用例在临时目录写入含两个行组的 Parquet 文件，再按每秒 20 帧读回第 5 回合的两条记录，结果无异常，并附 64 位十六进制文件摘要。
