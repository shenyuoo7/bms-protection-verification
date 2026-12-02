# Libre Solar 电池管理板单体欠压保护回放系统

以电池组单节电压、保护标志和放电开关观测值重建欠压过程，检查正常、触发、回差保持和恢复四个阶段。逐点列出预期与实测状态，供定位提前恢复等保护异常。

## 系统源码

系统采用 [bms-c1](https://github.com/LibreSolar/bms-c1/tree/7c2dcc1c4f266ce2a977c386ddaa4319f1ed1095) 的源码快照，点击下列目录或文件即可查看实现。

- [电池管理板电路](kicad)
- [硬件手册](manual)
- [测试资料](testing)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `c1_uv_replay.py`](project-extensions/bms-protection-verification/c1_uv_replay.py)**

[扩展说明、输入样例及运行步骤](project-extensions/bms-protection-verification/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/bms-protection-verification`。

板级库或第三方依赖按原工程的 `.gitmodules` 固定版本，按构建说明初始化相应子模块。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

