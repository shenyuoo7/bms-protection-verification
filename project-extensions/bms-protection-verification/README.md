# Libre Solar 电池管理板单体欠压保护回放系统

以电池组单节电压、保护标志和放电开关观测值重建欠压过程，检查正常、触发、回差保持和恢复四个阶段。逐点列出预期与实测状态，供定位提前恢复等保护异常。

**[查看核心源码 · `c1_uv_replay.py`](c1_uv_replay.py)**

[test_portfolio.py](test_portfolio.py) · [demo.json](demo.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python c1_uv_replay.py demo.json
python -B -m unittest discover -s . -v
```

## 验证范围

四串合成回放中，最低单节电压降至 2.4 V 后禁止放电，回升到 2.9 V 仍保持关断，至 3.2 V 才恢复。回差区内提前清除保护的样例被检出。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 bms-c1。[来源与对应版本](UPSTREAM.md)
