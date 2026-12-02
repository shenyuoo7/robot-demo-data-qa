# LeRobot 机械臂示教数据帧序与时钟质检系统

面向训练前的数据筛查，从示教分片中按回合检查缺帧、重号、时间倒退和采样偏差。结果保留文件标识、回合号及问题帧，数据人员可据此回查具体一次采集。

## 检查示教回合的帧序与采样时间

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/robot-demo-data-qa
python -m pip install pyarrow
python -B -m unittest discover -s . -v
```

以每秒 10 帧检查合成记录，第 3 回合缺少帧号 1，帧号 2 的记录时间为 0.3 秒，比预期晚 0.1 秒。另读回含两个行组的合成 Parquet 分片。

输入文件用法见下方的格式说明。示例测试会生成所需数据。

## 实现与文档

- [查看核心源码 · episode_qa.py](project-extensions/robot-demo-data-qa/episode_qa.py)
- [数据服务](backend) · [回合与帧浏览界面](src) · [容器构建](Dockerfile)
- [接口、输入格式与示例](project-extensions/robot-demo-data-qa/IMPLEMENTATION.md)

## 开源组件与许可

LeRobot Dataset Visualizer 提供示教数据读取与帧浏览。 [LeRobot Dataset Visualizer 固定版本](https://github.com/huggingface/lerobot-dataset-visualizer/tree/b9b92eebae6171088f719fab0d97becfcbb40bee) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
