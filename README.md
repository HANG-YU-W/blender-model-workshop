# Blender 模型工坊

[上传要求](docs/UPLOAD.md) · [协作看板](https://github.com/users/HANG-YU-W/projects/1) · [认领任务](https://github.com/HANG-YU-W/blender-model-workshop/issues) · [分工与合并](CONTRIBUTING.md)

**11 份 Blender 工程，6 组作品。** 选一张预览查看作品说明，或从下面的目录直接打开工程。用 Blender 5.3.1 打开后，按 **F12** 渲染默认相机。

| [喷火 Mk IIa · P7350](models/aircraft/spitfire-iia/) | [Vampire FB.5 · A78-3](models/aircraft/vampire-fb5/) |
| :---: | :---: |
| [![喷火飞行构型](models/aircraft/spitfire-iia/spitfire-iia-p7350.png)](models/aircraft/spitfire-iia/) | [![Vampire 停机开盖](models/aircraft/vampire-fb5/vampire-fb5-a78-3.png)](models/aircraft/vampire-fb5/) |
| **[四号坦克 H 型 · 磨坊街口](models/vehicles/panzer-iv-h/)** | **[BT-42 · 雪地战场](models/vehicles/bt-42/)** |
| [![磨坊街口](models/vehicles/panzer-iv-h/iv-h-alley.png)](models/vehicles/panzer-iv-h/) | [![雪地战场](models/vehicles/bt-42/bt-42-snow.png)](models/vehicles/bt-42/) |

## 工程目录

| 类别 | 作品与操作说明 | 可编辑工程 | 下载提示 |
| --- | --- | --- | --- |
| [飞机](models/aircraft/) | [喷火 Mk IIa](models/aircraft/spitfire-iia/README.md) | [P7350](models/aircraft/spitfire-iia/spitfire-iia-p7350.blend) | **需连同 16 张外部贴图下载** |
| | [Vampire FB.5](models/aircraft/vampire-fb5/README.md) | [A78-3 座舱精修](models/aircraft/vampire-fb5/vampire-fb5-a78-3.blend) | 7 张蒙皮贴图已打包 |
| [车辆](models/vehicles/) | [四号坦克 H 型](models/vehicles/panzer-iv-h/README.md) | [626 号标准版](models/vehicles/panzer-iv-h/iv-h-626.blend) · [战损版](models/vehicles/panzer-iv-h/iv-h-field.blend) · [近景精修](models/vehicles/panzer-iv-h/iv-h-detail.blend) · [磨坊街口](models/vehicles/panzer-iv-h/iv-h-alley.blend) | 取完整裙板选标准版，拍街景选磨坊街口 |
| | [BT-42](models/vehicles/bt-42/README.md) | [冬季涂装](models/vehicles/bt-42/bt-42-talvi.blend) · [战地车体](models/vehicles/bt-42/bt-42-field.blend) · [雪地战场](models/vehicles/bt-42/bt-42-snow.blend) | [4 秒飘雪预览](models/vehicles/bt-42/bt-42-snow.mp4) |
| [角色](models/characters/) | [ASUKA 2.6](models/characters/asuka/README.md) | [樱粉发色](models/characters/asuka/asuka-sakura.blend) | [正面预览](models/characters/asuka/asuka-sakura.png) · 无需启动面板脚本即可查看 |
| [道具](models/props/) | [野战器材箱](models/props/field-case/README.md) | [器材箱与摄影棚](models/props/field-case/field-case.blend) | [预览](models/props/field-case/field-case.png) · 可单独追加道具 |

## 下载与打开

- **喷火 P7350**　从仓库首页选择 **Code → Download ZIP** 并解压。进入 [spitfire-iia](models/aircraft/spitfire-iia/) 目录，保留 `textures/` 与 `.blend` 的同级关系。单独下载工程会缺贴图。
- **其他工程**　点击上表中的工程名，再选 **Download raw file**。需要取出单个主体时，在目标工程选择 **文件 → 追加 → 对应 .blend → Collection**，集合名见各作品说明。
- **全部工程**　可下载 ZIP，或使用下方命令克隆。模型、贴图、预览和短片的校验值见 [SHA256SUMS.txt](SHA256SUMS.txt)。

```sh
git clone https://github.com/HANG-YU-W/blender-model-workshop.git
```

## 一起制作

新增作品放在 `models/<类别>/<作品名>/`。先看[网页上传步骤和 README 模板](docs/UPLOAD.md)，再到看板认领任务。同一工程由一人合装，避免同时覆盖二进制文件。

车辆按闭舱外观制作，飞机有飞行、停机闭盖和停机开盖三种静态构型。历史涂装、战损与场景包含艺术推演，具体依据及限制见各作品说明。使用前请核对各项素材的授权与署名要求，仓库未附统一开放许可。
