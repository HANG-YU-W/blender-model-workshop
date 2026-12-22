# 模型上传要求

第一次上传时，先准备 **模型工程、同名预览、目录说明**。一个型号、一个角色或一款独立道具放在一个目录里，同一作品的不同版本放在一起。两个人可以各自在 GitHub 网页上提交，不需要同步彼此电脑里的工作文件夹。

## 1. 选对位置

统一放在 `models/<类别>/<作品名>/`。先找已有类别，车辆用 `vehicles`，独立道具用 `props`。飞机用 `aircraft`，角色用 `characters`。今后增加舰船可用 `ships`，独立环境可用 `environments`。以车辆为主角的完整场景仍跟车放在一起。

```text
models/
├── aircraft/
│   ├── vampire-fb5/
│   └── spitfire-iia/
│       ├── README.md
│       ├── spitfire-iia-p7350.blend
│       ├── spitfire-iia-p7350.png
│       └── textures/
├── characters/
│   └── asuka/
├── vehicles/
│   ├── panzer-iv-h/
│   └── bt-42/
│       ├── README.md
│       ├── bt-42-field.blend
│       ├── bt-42-field.png
│       ├── bt-42-snow.blend
│       ├── bt-42-snow.png
│       └── bt-42-snow.mp4
└── props/
    └── field-case/
        ├── README.md
        ├── field-case.blend
        └── field-case.png
```

上图只列部分文件。工程和主预览放在一起。分离交付的贴图放 `textures/`，链接资源放 `resources/`，额外机位和视频可放 `previews/`，其他格式导出放 `exports/`。只建实际用到的子目录。每份作品说明要让第一次下载的人知道需要拿哪些文件。

| 你要做什么 | 文件放在哪里 |
| --- | --- |
| 新增一种型号或道具 | 在对应类别下建作品目录，写一份 `README.md` |
| 同一型号增加涂装、战损或场景 | 放进现有作品目录，用简短后缀区分用途，在说明中增加一行 |
| 修正已有工程 | 保留原文件名，更新工程和对应预览。旧版可以从 Git 历史找回 |
| 同时修改同一工程的不同部件 | 先在看板商定各自负责的集合和合装人，分别交付集合，由一人合装 |

作品目录名和工程主名用小写英文字母、数字和连字符。说明文字可以写中文。用 `bt-42-snow.blend` 表达具体用途，避免 `最终版2.blend`、作者名目录或以日期堆叠副本。

例如新增喷火涂装，文件可用 `spitfire-iia-desert.blend` 与 `spitfire-iia-desert.png`，归入 `models/aircraft/spitfire-iia/`。不要覆盖 P7350 的贴图。若纹理同名，先在 Blender 中指向独立子目录，重开验证后再一并提交。

## 2. 整理交付文件

- **工程**　优先提供可编辑的 `.blend`。在 Blender 中使用「文件 → 外部数据 → 打包资源」。另存副本后，移到独立目录重开，检查丢失文件、材质和默认相机。
- **外部资源**　确实要单独交付的贴图、字体、链接库放在作品目录下，使用相对路径。连同目录一起上传，在说明中列出依赖。保留多文件格式的内部引用，改名后重新导入验证。
- **预览**　每份主要工程配同名 `.png` 或 `.jpg`，至少一张能看清整体的图。特写按 `-detail` 等用途命名。动画可附同名 `.mp4`，在说明中写明帧范围和帧率。
- **说明**　在作品目录的 `README.md` 写明推荐打开的文件、作者、软件版本、操作方式、依赖、来源与已知限制。表内使用相对链接。
- **公开范围**　只传允许公开分享的内容。提交前清除个人路径、预览元数据中的本机信息和账号凭据。排除 `.blend1`、自动备份、缓存、个人参考图、联动会话和整包压缩文件。

## 3. 在 GitHub 网页上传

1. 先到[协作看板](https://github.com/users/HANG-YU-W/projects/1)查看有谁在改同一工程。用 [Issues](https://github.com/HANG-YU-W/blender-model-workshop/issues) 记录文件名、分工和验收视角。
2. 从最新 `main` 建工作分支。已有作品直接打开对应目录。新作品可在类别目录选择 **Add file → Create new file**，输入类似 `field-radio/README.md` 的路径，填好说明并提交到工作分支。
3. 进入作品目录，选择 **Add file → Upload files**。检查页面上方的路径和当前分支，再选择工程、预览和资源。网页上传时，手动排除 `.blend1` 和临时文件。上传前核对是否多套了一层文件夹。
4. 回到该分支，点进上传后的目录，确认 `textures/` 等子目录层级正确。新增作品时更新仓库首页对应类别的链接。写清提交内容，例如「BT-42 增加雪地版及飘雪预览」。通过 **Pull requests → New pull request** 提交到 `main`。
5. 在合并请求里标明测试结果和未测项。网页上传者可以请合装人更新校验清单。合并前核对清单，合并后从仓库重新下载，检查说明、预览和工程。

[网页上传](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)每次最多 **100 个文件**，单文件上限为 **25 MiB**。超过此大小时，可用 GitHub Desktop 或 Git 提交到同一分支。普通 Git 推送超过 50 MiB 会有提示，超过 100 MiB 会被拒绝。大于 100 MiB 的文件先与维护者商定 Git LFS 等方案，避免把工程切成多个压缩包。见 [GitHub 文件大小限制](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)。

**现成范例**　[喷火 Mk IIa](../models/aircraft/spitfire-iia/README.md) 演示如何说明独立贴图和多种构型。[ASUKA](../models/characters/asuka/README.md) 演示如何交代可选脚本、动作来源和使用限制。提交包含脚本的工程时，说明脚本用途和是否必须启用。

## 4. 复制这份作品说明

下面用示例作品演示格式。替换文件名和方括号中的提示，删除不适用项。

```md
# 野战电台

作者　[GitHub 用户名] · 软件　[软件和版本] · 单位　[比例或单位]

| 版本 | 工程 | 预览 | 用途 |
| --- | --- | --- | --- |
| 标准版 | [工程](field-radio.blend) | [全景](field-radio.png) | [推荐使用场景] |

- 打开方式　[默认机位、追加集合、动画帧范围或导入方法]
- 依赖　[已打包，或列出必需的目录与插件版本]
- 来源与授权　[原创部分、引用链接、第三方素材许可及署名要求]
- 验证与限制　[已检查哪些内容，哪些地方仍需复核]
```

## 5. 合装人与维护者

**只用 GitHub 网页时**，也可以直接维护[校验清单](../SHA256SUMS.txt)。在上传的文件夹中打开 PowerShell，下面的示例只读取要传的两份文件。按实际情况替换文件名和仓库路径，贴图、视频也要逐项加入。

```powershell
foreach ($name in 'field-radio.blend', 'field-radio.png') {
    $hash = (Get-FileHash -LiteralPath $name -Algorithm SHA256).Hash.ToLowerInvariant()
    "$hash  models/props/field-radio/$name"
}
```

在工作分支里编辑 `SHA256SUMS.txt`，把输出的行按路径顺序插入。校验值和路径中间有两个空格，路径用正斜杠。更新文件时替换原行，移动文件时只改路径，不要把同一路径写两次。

**已有完整工作副本时**，在仓库根目录执行下列命令，检查清单里没有无关文件，再提交更新后的 `SHA256SUMS.txt`。脚本会检查作品目录、工程名、同名预览和作品说明。

```sh
python tools/check_assets.py --update
python tools/check_assets.py
```

校验值只能验证文件字节与清单一致。模型在另一台电脑上能否正确显示，仍需以重开工程的结果为准。

## 6. 提交前自查

- [ ] 文件在正确的类别和作品目录，未带入个人工作区、历史备份或临时文件。
- [ ] 已在单独目录重开工程，检查材质、外部依赖和预览所用机位。
- [ ] 同名预览和说明可以从 GitHub 打开，新增作品已在首页登记。
- [ ] 已确认作者署名、素材来源和可公开范围。
- [ ] 已更新校验清单，或在合并请求里说明由谁补齐。
