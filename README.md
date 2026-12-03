# codex前端设计

一套面向 Codex 的中文前端设计技能。它根据当前任务，从 13 份专题中选择相关做法，帮助你设计页面、修正交互跳变、拆解参考片，或制作 Three.js 场景。

**作者** [hanhanhu847-star](https://github.com/hanhanhu847-star) · [下载技能 ZIP](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/downloads/codex-frontend-design.zip) · [浏览技能入口](codex-frontend-design/SKILL.md)

## 安装

把下面这句话发给 Codex 即可请求安装。

> 请使用 $skill-installer 从 https://github.com/hanhanhu847-star/codex-frontend-design/tree/main/codex-frontend-design 安装 codex-frontend-design。

也可以直接下载上方的技能 ZIP，解压后将 `codex-frontend-design` 文件夹放到个人技能目录。已有同名技能时先备份自己的改动。

| 系统 | 安装完成后的入口 |
| --- | --- |
| Windows | `%USERPROFILE%\.codex\skills\codex-frontend-design\SKILL.md` |
| macOS / Linux | `~/.codex/skills/codex-frontend-design/SKILL.md` |

自定义了 `CODEX_HOME` 时，用该目录下的 `skills`。重启 Codex，在新对话里输入 `$codex-frontend-design`。也可以直接描述需求，由 Codex 根据任务匹配。

## 试一试

**改进日常界面**

> $codex-frontend-design 从书架打开详情，滚到底再返回。找出为什么我会跟丢原来的书，保留搜索、排序、滚动和键盘焦点。用同一本书做改前改后对照。

**诊断动效**

> $codex-frontend-design 照片墙转向时上下漂。保留照片相对位置和遮挡，先量照片群中心的屏幕误差，再修镜头。检查原速播放时的长帧。

**创作 WebGL 场景**

> $codex-frontend-design 做一个可离线打开的极夜峡湾单文件 HTML。镜头从碎冰间掠过，船灯和极光分别控制辉光。检查竖屏构图、船体起伏和手动接管镜头。

## 专题索引

| 任务 | 按需阅读 |
| --- | --- |
| 静态视觉 | [中文排版与构图](codex-frontend-design/references/layout.md) · [16 种风格和材质](codex-frontend-design/references/styles.md) |
| 操作反馈 | [界面连续性](codex-frontend-design/references/ui.md) · [空间相册](codex-frontend-design/references/gallery.md) |
| 学习与复刻 | [作品迁移](codex-frontend-design/references/study.md) · [动态编排](codex-frontend-design/references/motion.md) · [逐帧与性能](codex-frontend-design/references/compare.md) |
| 创意开发 | [交互特效与流体](codex-frontend-design/references/effects.md) · [素材库与科学配图](codex-frontend-design/references/library.md) |
| 三维摄影 | [WebGL 管线与镜头](codex-frontend-design/references/webgl.md) · [暮色樱花五重塔](codex-frontend-design/references/sakura.md) · [极夜峡湾](codex-frontend-design/references/fjord.md) · [怒海三桅船](codex-frontend-design/references/clipper.md) |

三个三维专题提供制作提示词、参数和验收办法，可用来生成自己的场景。参考片、私人照片和完整场景成片由使用者按需另备。

## 可选的逐帧工具

常规设计任务直接读取 Markdown 即可。比较两段已对齐的视频时，需要本机可运行 Python 3、FFmpeg 和 ffprobe。在包含 `SKILL.md` 的目录下执行，输出目录请使用新名称。

```sh
python scripts/compare_frames.py reference.mp4 candidate.mp4 --frames 0,11,23 --out-dir check-01
```

每张图从左到右显示参考、候选和放大六倍的像素差。先对齐同一个动作的起点，再依据位置、速度和停顿判断差异。详见[对照说明](codex-frontend-design/references/compare.md)。
