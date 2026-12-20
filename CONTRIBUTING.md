# 怎样一起改模型

## 先确定谁在改哪一份

从[任务看板](https://github.com/users/HANG-YU-W/projects/1)选任务，或[新建事项](https://github.com/HANG-YU-W/blender-model-workshop/issues/new/choose)。写明工程相对路径、要改的集合、验收机位和负责人，开工后移到 **In Progress**。

同一份 `.blend` 同一时间由一人负责合装。若车体和炮塔分开制作，先约好轴心、比例、原点及交界面。每人从同一提交开始，把独立集合放入单独工程，交给合装者用 **追加 → Collection** 导入。

## 在分支中工作

```sh
git switch main
git pull --ff-only
git switch -c model/bt-42-weathering
```

以 BT-42 的战地车体为例，修改 `bt-42/bt-42-field.blend` 后更新同名预览，检查暂存清单，再提交。

```sh
git add bt-42/bt-42-field.blend bt-42/bt-42-field.png SHA256SUMS.txt
git diff --cached --stat
git commit -m "BT-42 调整轮圈泥层并更新预览"
git push -u origin HEAD
```

- **命名**　系列目录和文件用小写英文与连字符。保留稳定版文件名，明确不同用途的变体单独命名，用 Git 历史回退。
- **素材**　只提交允许协作使用的内容。新贴图打包进工程或使用相对路径。清理个人目录、渲染元数据、备份与缓存。
- **预览**　默认相机给一张全景。局部修改在 Pull Request 里再附同机位前后图，标明相机编号。
- **校验**　在仓库根目录运行 `python tools/check_assets.py --update` 更新清单，运行 `python tools/check_assets.py` 核对。只依赖 Python 3.9 及以上版本的标准库。
- **大文件**　当前工程直接保存在 Git。新增接近 100 MiB 的文件时，先和维护者约定存储方式。

## 合并前检查

1. 在独立目录重开，检查外部资源、默认相机和集合开关。
2. 追加主体到空白工程，复查父子关系、轴心、比例和重复材质。修改几何后检查接地、穿插和受影响的近景。
3. 在 Pull Request 中关联任务，写明哪些已复核、哪些仍待查。历史细节应区分照片证据与视觉推断。
4. 两个分支都改了同一工程时，先保留两份副本，再由合装者手动合并集合。合并后复测，确认无误再将任务移到 **Done**。
