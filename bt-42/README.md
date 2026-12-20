# BT-42 · 芬兰冬季涂装

[![雪线，27 号机位](bt-42-snow.png)](bt-42-snow.blend)

| [Talvi 冬季涂装](bt-42-talvi.blend) | [战地车体](bt-42-field.blend) |
| --- | --- |
| ![Talvi](bt-42-talvi.png) | ![泥痕与战地车体](bt-42-field.png) |

- **[Talvi](bt-42-talvi.blend)**　01 号机位。材质组 `BT42 • TALVI` 中，Whitewash 控制覆漆。将 Wear 和 Dust 归零可查看干净白涂。
- **[战地车体](bt-42-field.blend)**　01 号整车，08、09 号看轮组。节点组 `FIELD | 战场痕迹` 控制泥、锈和流痕。40 号集合控制实体附泥。
- **[雪地战场](bt-42-snow.blend)**　27–30 号机位。54 号集合控制飘雪，55 号控制车顶积雪。单独转动炮塔或舱盖前先关闭 55 的视口和渲染开关。雪花在 1–97 帧运动，车辆静止。[4 秒短片](bt-42-snow.mp4) 取前 96 帧，24 帧/秒，预览材质与 F12 略有差异。

追加集合 **BT-42 | 1944** 可只取车。用 `Vehicle_ROOT` 移动整车，`Turret_Pivot` 绕 Z 轴转动。单位为米，车头朝 −Y，地面 Z=0。车体实测长约 5.63 m，宽约 2.23 m，高约 2.71 m。履带共享网格，单改一节前先使网格独立。

以 1943–44 年冬季为背景，参考[车辆资料](https://www.jaegerplatoon.net/ASSAULT_GUNS.htm#BT-42)、[帕罗拉馆藏图集](https://www.webmodelers.com/201810PhotoBT42.html)和[战时照片](https://commons.wikimedia.org/wiki/File:BT_42.jpg)。未指定车号或部队。覆漆范围、磨损、林地与降雪为场景设定。未制作舱内与行驶绑定。
