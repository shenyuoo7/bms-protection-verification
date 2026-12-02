# Libre Solar 电池管理板单体欠压保护回放系统

以电池组单节电压、保护标志和放电开关观测值重建欠压过程，检查正常、触发、回差保持和恢复四个阶段。逐点列出预期与实测状态，供定位提前恢复等保护异常。

## 回放单体欠压到恢复的过程

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/bms-protection-verification
python c1_uv_replay.py demo.json
python -B -m unittest discover -s . -v
```

四串合成回放中，最低单节电压降至 2.4 V 后禁止放电，回升到 2.9 V 仍保持关断，至 3.2 V 才恢复。回差区内提前清除保护的样例被检出。

## 实现与文档

- [查看核心源码 · c1_uv_replay.py](project-extensions/bms-protection-verification/c1_uv_replay.py)
- [电池管理板电路](kicad) · [硬件手册](manual) · [测试资料](testing)
- [接口、输入格式与示例](project-extensions/bms-protection-verification/IMPLEMENTATION.md)

## 开源组件与许可

Libre Solar BMS C1 提供电池管理板原理图与测试资料。 [Libre Solar BMS C1 固定版本](https://github.com/LibreSolar/bms-c1/tree/7c2dcc1c4f266ce2a977c386ddaa4319f1ed1095) · [构建文档](README.upstream.md) · [许可说明](LICENCE)
