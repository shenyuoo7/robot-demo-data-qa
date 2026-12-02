# LeRobot 机械臂示教数据帧序与时钟质检系统

面向训练前的数据筛查，从示教分片中按回合检查缺帧、重号、时间倒退和采样偏差。结果保留文件标识、回合号及问题帧，数据人员可据此回查具体一次采集。

**[查看核心源码 · `episode_qa.py`](episode_qa.py)**

[test_portfolio.py](test_portfolio.py)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python -m pip install pyarrow
python -B -m unittest discover -s . -v
```

## 验证范围

以每秒 10 帧检查合成记录，第 3 回合缺少帧号 1，帧号 2 的记录时间为 0.3 秒，比预期晚 0.1 秒。另读回含两个行组的合成 Parquet 分片。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 lerobot-dataset-visualizer。[来源与对应版本](UPSTREAM.md)
