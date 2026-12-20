# Blender 模型工坊

[协作看板](https://github.com/users/HANG-YU-W/projects/1) · [认领任务](https://github.com/HANG-YU-W/blender-model-workshop/issues) · [提交指南](CONTRIBUTING.md)

这里收录 **11 份 Blender 工程**，包括装甲车辆、飞机、角色和道具。下方两张图可直接进入完整场景，单体模型见工程表。

| [磨坊街口 · 进入工程](panzer-iv-h/iv-h-alley.blend) | [雪地战场 · 进入工程](bt-42/bt-42-snow.blend) |
| :--- | :--- |
| [![四号坦克从半塌楼房旁探出](panzer-iv-h/iv-h-alley.png)](panzer-iv-h/iv-h-alley.png) | [![BT-42 驶过的雪泥车辙与林间飘雪](bt-42/bt-42-snow.png)](bt-42/bt-42-snow.png) |
| 32–36 号机位 · [场景说明](panzer-iv-h/README.md) | 27–30 号机位 · [4 秒飘雪预览](bt-42/bt-42-snow.mp4) |

## 选一份工程

| 系列 | 工程 | 适合做什么 | 预览 |
| --- | --- | --- | --- |
| 四号坦克 H 型 | [626 号标准版](panzer-iv-h/iv-h-626.blend) | 完整裙板、三色涂装、棚拍 | [左前](panzer-iv-h/iv-h-626.png) |
| | [战损版](panzer-iv-h/iv-h-field.blend) | 调整泥痕、缺板和乡间土路 | [车身](panzer-iv-h/iv-h-field.png) |
| | [近景精修](panzer-iv-h/iv-h-detail.blend) | 检查焊缝、铸件与裙板撕口 | [炮盾](panzer-iv-h/iv-h-detail.png) |
| | [磨坊街口](panzer-iv-h/iv-h-alley.blend) | 调整街景、体积烟尘和斜阳 | [街角](panzer-iv-h/iv-h-alley.png) |
| BT-42 | [Talvi 冬季涂装](bt-42/bt-42-talvi.blend) | 从灰白冬装开始改色 | [左前](bt-42/bt-42-talvi.png) |
| | [战地车体](bt-42/bt-42-field.blend) | 独立编辑履带、轮组和附泥 | [整车](bt-42/bt-42-field.png) |
| | [雪地战场](bt-42/bt-42-snow.blend) | 调整雪林、路面与飘雪动画 | [雪景](bt-42/bt-42-snow.png) |
| [喷火 Mk IIa](spitfire-iia/README.md) | [P7350 整个目录](spitfire-iia/) | 查看迷彩和机翼蒙皮，需保留 textures 文件夹 | [飞行](spitfire-iia/spitfire-iia-p7350.png) |
| [Vampire FB.5](vampire-fb5/README.md) | [A78-3 座舱精修](vampire-fb5/vampire-fb5-a78-3.blend) | 切换起落架和舱盖，查看仪表、座椅与肩带 | [停机开盖](vampire-fb5/vampire-fb5-a78-3.png) |
| [ASUKA](asuka/README.md) | [2.6 樱粉发色](asuka/asuka-sakura.blend) | 调整姿势、表情和长发，渲染透明背景全身像 | [正面](asuka/asuka-sakura.png) |
| 道具 | [野战器材箱](props/field-case.blend) | 向场景追加器材箱，或用自带摄影棚渲染 | [正面斜视](props/field-case.png) |

## 下载与打开

- **单份工程**　除喷火外，点表中工程名，再选 **Download raw file**。
- **喷火 P7350**　下载整个 [spitfire-iia](spitfire-iia/) 目录，确保 `textures/` 与 `.blend` 位于同一级。可用下方的 ZIP 或克隆方式获取。
- **全部工程**　用 **Code → Download ZIP**，解压后进入对应目录。参与编辑建议克隆仓库。

```sh
git clone https://github.com/HANG-YU-W/blender-model-workshop.git
```

用 **Blender 5.3.1** 打开，按 **F12** 渲染默认相机。只取主体时，在目标工程选择 **文件 → 追加 → 对应 .blend → Collection**，再按 [四号坦克](panzer-iv-h/README.md)、[BT-42](bt-42/README.md)、[喷火](spitfire-iia/README.md)、[Vampire](vampire-fb5/README.md)、[ASUKA](asuka/README.md) 或 [器材箱](props/README.md) 的说明选集合。

## 关于这批作品

装甲车辆为闭舱外观模型。飞机提供飞行、停机闭盖和停机开盖三种静态构型。涂装、战损、天气和街景包含艺术推演，具体依据见各目录说明。本批发布副本已用独立 Blender 进程重开，核对主体集合、相机和外部资源路径。[下载校验值](SHA256SUMS.txt) 覆盖工程、外部贴图、预览和短片。

协作前先在看板标明正在编辑的工程，避免多人改同一个二进制文件。仓库未附开放许可，向项目外分发前请先与维护者确认。
