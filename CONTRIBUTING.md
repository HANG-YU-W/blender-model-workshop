# 一起制作模型

[上传要求与网页操作](docs/UPLOAD.md) · [任务看板](https://github.com/users/HANG-YU-W/projects/1) · [新建事项](https://github.com/HANG-YU-W/blender-model-workshop/issues/new/choose)

## 谁负责合装

认领任务时写明作品目录、起始版本、负责的集合和验收机位，开始后把卡片移到 **In Progress**。同一份 `.blend` 指定一人合装，避免二进制文件互相覆盖。

如果车体和炮塔由两人分别制作，先对好比例、朝向、轴心和交界面。两人从同一提交开始，在不同副本里编辑各自的集合。合装人使用 **文件 → 追加 → Collection** 合入分件，再复查材质、控制器和运动中心。

## 选择提交方式

- **网页上传**　按[上传要求](docs/UPLOAD.md)操作。可以直接从 GitHub 创建工作分支、上传资源并发起 Pull Request，无需在两台电脑之间同步工作目录。
- **本机 Git**　先确认工作区中没有待处理的修改。以下用 BT-42 战地车体举例，替换成你本次的分支和文件名。

```sh
git switch main
git pull --ff-only
git switch -c model/bt-42-weathering
```

编辑完成后，先更新预览与校验清单。仓库脚本依赖 Python 3.9 及以上版本的标准库。

```sh
python tools/check_assets.py --update
python tools/check_assets.py
git add models/vehicles/bt-42/bt-42-field.blend models/vehicles/bt-42/bt-42-field.png SHA256SUMS.txt
git diff --cached --stat
git commit -m "BT-42 调整轮圈泥层并更新预览"
git push -u origin HEAD
```

## 合并前复查

1. 先看 **Files changed**，核对工程、预览、必要资源、作品说明和校验清单。文件移动时同步更新首页及其他引用该路径的文档。
2. 从待合并分支下载一份独立副本。重开工程，检查外部资源、默认相机和集合开关。若改过几何，追加主体到空白工程，复核父子关系、轴心、接地以及受影响的穿插和近景。
3. 在 Pull Request 中关联任务，附同机位前后图，写明已验证和待查项。历史模型请区分照片证据、同系列推断与视觉估计。
4. 如果两人都修改了同一个工程，先分别保留副本，再由合装人手工合并集合。多人同时更新清单时，先合并文件再重新生成校验值。
5. 确认目标分支已有全部改动并能重开后，将任务移入 **Done**。
