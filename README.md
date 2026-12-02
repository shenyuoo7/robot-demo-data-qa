# LeRobot 机械臂示教数据帧序与时钟质检系统

面向训练前的数据筛查，从示教分片中按回合检查缺帧、重号、时间倒退和采样偏差。结果保留文件标识、回合号及问题帧，数据人员可据此回查具体一次采集。

## 系统源码

系统采用 [lerobot-dataset-visualizer](https://github.com/huggingface/lerobot-dataset-visualizer/tree/b9b92eebae6171088f719fab0d97becfcbb40bee) 的源码快照，点击下列目录或文件即可查看实现。

- [数据服务](backend)
- [回合与帧浏览界面](src)
- [容器构建](Dockerfile)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `episode_qa.py`](project-extensions/robot-demo-data-qa/episode_qa.py)**

[扩展说明、输入样例及运行步骤](project-extensions/robot-demo-data-qa/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/robot-demo-data-qa`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

