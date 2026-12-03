# codex前端设计

[![暮色樱花五重塔。粉樱从左侧探入，朱桥横跨锦鲤池，塔窗与新月映在水中。](examples/sakura.jpg)](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/examples/sakura.zip)

**暮色樱花五重塔**　[下载交互范例 ZIP](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/examples/sakura.zip) · [查看设计提示词](codex-frontend-design/references/sakura.md)

> **提示词转载说明**　三份 Three.js 场景提示词转载整理自 B 站 UP 主 **Claude大小姐的日记本** 在《为什么同一个 AI，别人做的 3D 像电影……》（标题节选）下的置顶评论。仓库中的 HTML 是根据这些提示词制作的独立实现。 [查看全部视频与项目出处](codex-frontend-design/references/sources.md)

打开庭院，先看朱桥下的倒影。拖动视角绕过垂樱，再按 `C` 交还镜头。留意塔窗的暖光怎样穿过枝叶，浅粉色花瓣仍能看清纹理。

**codex前端设计** 是一套中文 Codex 技能。它从 13 份专题中按需选择方法，帮助你整理页面层次、修正交互跳变、逐帧分析动效，或制作可离线运行的三维场景。

**技能整理与维护** [hanhanhu847-star](https://github.com/hanhanhu847-star) · [下载技能 ZIP](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/downloads/codex-frontend-design.zip) · [浏览技能入口](codex-frontend-design/SKILL.md) · [范例与改写练习](examples/README.md)

## 再看两个场景

| 极夜峡湾与北极光探险船 | 黄金时刻怒海三桅古帆船 |
| :--- | :--- |
| [![极光下穿过蓝色冰崖的双桅船](examples/fjord.jpg)](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/examples/fjord.zip) | [![橙金色落日下越过青绿浪峰的三桅船](examples/clipper.jpg)](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/examples/clipper.zip) |
| 跟随船头提灯，观察冰壁、极光和水中碎光的亮度差。 | 镜头从浪峰升起，观察船身横摇时桅顶的留白和帆间的日光。 |
| [下载峡湾 ZIP](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/examples/fjord.zip) · [设计提示词](codex-frontend-design/references/fjord.md) | [下载怒海 ZIP](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/examples/clipper.zip) · [设计提示词](codex-frontend-design/references/clipper.md) |

三个范例各自包含一份完整 HTML，已内嵌 Three.js r186 和场景代码。**解压后双击 HTML**，使用支持 WebGL 2 的浏览器即可离线观赏，无需先安装技能。点击上方图片也可下载对应范例。

如果单独下载较慢，可[一次下载整个仓库](https://codeload.github.com/hanhanhu847-star/codex-frontend-design/zip/refs/heads/main)。解压后在 `examples/` 中选取场景 ZIP，技能安装包在 `downloads/` 中。

鼠标拖动旋转，滚轮缩放。按空格暂停或继续，`C` 切换自动运镜和自由观察，`R` 回到起幅，`F` 切换全屏。

## 安装技能

把下面这句话发给 Codex 即可请求安装。

> 请使用 $skill-installer 从 https://github.com/hanhanhu847-star/codex-frontend-design/tree/main/codex-frontend-design 安装 codex-frontend-design。

也可以直接下载上方的技能 ZIP，解压后将 `codex-frontend-design` 文件夹放到个人技能目录。已有同名技能时先备份自己的改动。

| 系统 | 安装完成后的入口 |
| --- | --- |
| Windows | `%USERPROFILE%\.codex\skills\codex-frontend-design\SKILL.md` |
| macOS / Linux | `~/.codex/skills/codex-frontend-design/SKILL.md` |

自定义了 `CODEX_HOME` 时，用该目录下的 `skills`。重启 Codex，在新对话里输入 `$codex-frontend-design`。也可以直接描述需求，由 Codex 根据任务匹配。

## 在自己的项目里试一试

**改进日常界面**

> $codex-frontend-design 从书架打开详情，滚到底再返回。找出为什么我会跟丢原来的书，保留搜索、排序、滚动和键盘焦点。用同一本书做改前改后对照。

**诊断动效**

> $codex-frontend-design 照片墙转向时上下漂。保留照片相对位置和遮挡，先量照片群中心的屏幕误差，再修镜头。检查原速播放时的长帧。

**创作 WebGL 场景**

> $codex-frontend-design 做一个可离线打开的极夜峡湾单文件 HTML。镜头从碎冰间掠过，船灯和极光分别控制辉光。检查竖屏构图、船体起伏和手动接管镜头。

## 专题索引

[转载与致谢](codex-frontend-design/references/sources.md) 收录三份场景提示词的来源、18 条 B 站视频与相关项目链接。

| 任务 | 按需阅读 |
| --- | --- |
| 静态视觉 | [中文排版与构图](codex-frontend-design/references/layout.md) · [16 种风格和材质](codex-frontend-design/references/styles.md) |
| 操作反馈 | [界面连续性](codex-frontend-design/references/ui.md) · [空间相册](codex-frontend-design/references/gallery.md) |
| 学习与复刻 | [作品迁移](codex-frontend-design/references/study.md) · [动态编排](codex-frontend-design/references/motion.md) · [逐帧与性能](codex-frontend-design/references/compare.md) |
| 创意开发 | [交互特效与流体](codex-frontend-design/references/effects.md) · [素材库与科学配图](codex-frontend-design/references/library.md) |
| 三维摄影 | [WebGL 管线与镜头](codex-frontend-design/references/webgl.md) · [暮色樱花五重塔](codex-frontend-design/references/sakura.md) · [极夜峡湾](codex-frontend-design/references/fjord.md) · [怒海三桅船](codex-frontend-design/references/clipper.md) |

技能安装包只包含设计指南、配置和逐帧工具。上方三个场景可分别下载；分析自己的参考片时，请另行提供有权使用的素材。

## 可选的逐帧工具

常规设计任务直接读取 Markdown 即可。比较两段已对齐的视频时，需要本机可运行 Python 3、FFmpeg 和 ffprobe。在包含 `SKILL.md` 的目录下执行，输出目录请使用新名称。

```sh
python scripts/compare_frames.py reference.mp4 candidate.mp4 --frames 0,11,23 --out-dir check-01
```

每张图从左到右显示参考、候选和放大六倍的像素差。先对齐同一个动作的起点，再依据位置、速度和停顿判断差异。详见[对照说明](codex-frontend-design/references/compare.md)。
