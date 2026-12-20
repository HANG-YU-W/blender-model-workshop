# 四号坦克 H 型 · 626 号

[![磨坊街口，32 号机位](iv-h-alley.png)](iv-h-alley.blend)

| [标准版](iv-h-626.blend) | [战损版](iv-h-field.blend) | [近景精修](iv-h-detail.blend) |
| --- | --- | --- |
| ![完整侧裙](iv-h-626.png) | ![乡间土路](iv-h-field.png) | ![炮盾近景](iv-h-detail.png) |

## 选择起点

- **[标准版](iv-h-626.blend)**　01 号左前。04 为车体裙板，03 为挂架，07 为塔裙和标识。进入 FIELD 节点组，将 Dust、Wear 和 Streaks 归零可去除尘污磨损。
- **[战损版](iv-h-field.blend)**　20 号整车，21、22 号看破口和缺板。`Front` 控制使用痕迹，10、11 集合控制附着细节。恢复完整裙板建议从标准版开始。
- **[近景精修](iv-h-detail.blend)**　20 号整车，24–31 号看焊道、炮盾和裙板。用 `Workshop` 控制铸皮、焊道氧化和泥色。编辑卡顿时可暂时隐藏 04、09、10。
- **[磨坊街口](iv-h-alley.blend)**　32 号默认街角，33 号广角，34 号路面，35 号炮塔，36 号俯视。RUE 管街景，LUMIÈRE 管照明，PRISE 管镜头。关闭 RUE 下 07 的渲染开关可以去掉烟尘。炮塔右转 45°，追加到其他场景会保留此姿态。

## 追加与复核

追加 **Pz_IV_H • 626** 集合可单独取车。单位为米，车首朝 −Y，向上 +Z。用 `Vehicle_ROOT` 移动整车，炮塔绕 `Turret_Pivot` 的 Z 轴转动。标准版炮口朝前时长约 7.03 m，带裙板宽约 3.33 m，含天线高约 3.61 m。战损外翻和转塔会改变外包尺寸。

左侧标记参考[战时照片](https://www.materielsterrestres39-45.fr/fr/images/charsaxe/charaxealemagneproto/pz4/pz4normandie/4.jpg)，街景参考[卡昂市街照片](https://commons.wikimedia.org/wiki/File:Caen_ruesaintpierre_1944.jpg)。右侧迷彩、缺板和泥痕属推演。磨坊街口为虚构构图，建筑背面和内侧仅满足现有镜头。车辆按闭舱静态外观制作，全角度转塔与行驶未验证。
