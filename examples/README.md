# 三个可交互的 WebGL 范例

> **提示词转载说明**　三份 Three.js 场景提示词转载整理自 B 站 UP 主 **Claude大小姐的日记本** 在《为什么同一个 AI，别人做的 3D 像电影……》（标题节选）下的置顶评论。仓库中的 HTML 是根据这些提示词制作的独立实现。 [查看全部视频与项目出处](../codex-frontend-design/references/sources.md)

每个 ZIP 解压后都有一份能独立运行的 HTML。你可以先用浏览器看画面，再把这份 HTML 和下方的改写要求一起交给 Codex。另存新版本，便于同一视角比较。

## 暮色樱花五重塔

![近景垂樱、朱桥与暖窗五重塔](sakura.jpg)

[下载 sakura.zip](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/examples/sakura.zip) · [完整场景配方](../codex-frontend-design/references/sakura.md)

按 `R` 回到起幅。沿左侧枝干看向桥面，再沿桥的弧线看塔。近枝移动得快，远山几乎不动，能用来判断镜头推进时的空间层次。

**改写练习**

> $codex-frontend-design 基于 sakura.html 另做雨后清晨。保留五重塔、桥洞与水面倒影的位置关系，改用雾蓝天光和湿润的石阶。让第一束光照到塔檐，关掉萤火虫。分别给我横屏和窄窗起幅，检查塔刹与前景枝条是否相撞。

## 极夜峡湾与北极光探险船

![北极光下的探索船和浮冰](fjord.jpg)

[下载 fjord.zip](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/examples/fjord.zip) · [完整场景配方](../codex-frontend-design/references/fjord.md)

看船头提灯下方那条断续的暖色倒影。转动视角，观察极光亮核与冰壁雪面有没有混成一片。冷色区域越大，越需要小面积的暖光让人找回船的位置。

**改写练习**

> $codex-frontend-design 基于 fjord.html 做一版薄雾逐渐散开的峡湾。保持双桅船的尺度和航线，先让提灯可辨，再让冰崖显形。限制极光的亮部面积，检查近处浮冰是否遮住船头。保留暂停与自由观察。

## 黄金时刻怒海三桅古帆船

![落日、帆影与逆光浪峰](clipper.jpg)

[下载 clipper.zip](https://github.com/hanhanhu847-star/codex-frontend-design/raw/refs/heads/main/examples/clipper.zip) · [完整场景配方](../codex-frontend-design/references/clipper.md)

从起幅开始，观察近浪掠过船壳、桅杆随船横摇时，日盘与帆缘的间距怎样变化。再看镜头拉升后，高光能否沿水路接到远处的太阳。

**改写练习**

> $codex-frontend-design 基于 clipper.html 做一版风暴将至的远航。压暗高空云层，保留地平线的一线暖光。先对照最剧烈横摇时的桅顶，再调整相机距离。船体和海面继续使用同一套波形参数，给出两个相同时间点的改前改后画面。

## 查看和修改源码

用文本编辑器打开解压后的 HTML，搜索 `function place(` 找镜头，搜索 `function drift(` 找动态更新。海上两例可搜索 `function waterAt(` 查看船体采样，搜索 `const waves=` 查看波形参数。修改前复制文件，保留内嵌模块和 Three.js 的许可声明。

如果画面停在载入提示，先确认已经解压并在浏览器中打开 HTML，再检查 WebGL 2 与硬件加速。启用系统减少动态效果时，使用 `C` 可主动开启自动运镜。

[返回技能主页](../README.md) · [技术美术与镜头](../codex-frontend-design/references/webgl.md)
