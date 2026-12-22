# 喷火 Mk IIa · P7350

**请保留整个目录。** [主工程](spitfire-iia-p7350.blend) 通过相对路径读取 [textures](textures/) 下的 16 张 PNG。环境光已打包。下载仓库 ZIP 并解压后，用 Blender 5.3.1 打开工程，按 **F12** 查看 01 号机位。

[![P7350 飞行构型，01 号机位](spitfire-iia-p7350.png)](spitfire-iia-p7350.png)

## 选择构型

在右上角切换场景。只取飞机时，用 **文件 → 追加 → spitfire-iia-p7350.blend → Collection** 选择其中一个主体集合。摄影机、灯光与地面独立保留在原场景中。

| 场景 | 追加集合 | 推荐机位 |
| --- | --- | --- |
| 01 飞行，收轮闭盖 | `P7350 · 飞行` | 01 整机、13 翼根、14 紧固件、16–18 机鼻 |
| 02 停机，放轮闭盖 | `P7350 · 停机闭盖` | 02 整机、08 起落架 |
| 03 停机，放轮开盖 | `P7350 · 停机开盖` | 03 整机、09 舱盖、10 座椅、11 仪表板 |

飞行状态用 `P7350 | Flight control` 移动整机，停机状态用 `P7350 | Ground control`。保留控制物体的原始缩放。翼展约 11.23 m，水平机长约 9.15 m。在完整工程里调节飞行控制物体的 `Sheet tension`，可以同步改变三种构型的蒙皮起伏，默认值为 1。

移动工程时带上 `textures/`。向其他工程追加后，若要单独移交新工程，可在 Blender 的 **文件 → 外部数据 → 打包资源** 后另存。

## 外观依据

按 1940 年 10 月第 603 中队时期制作。参考 [P7350 履历](https://allspitfirepilots.org/aircraft/P7350) 和 [Mk II 飞行员手册](https://stephentaylorhistorian.com/wp-content/uploads/2020/04/spitiiaii-and-iib.pdf)。单机字母 W、左右舷排布、磨耗和铆钉位置包含推断。详细取舍见工程内文本「P7350 | 说明与史料」。环境图为 Greg Zaal 的 [Spruit Sunrise](https://polyhaven.com/a/spruit_sunrise)（Poly Haven，CC0）。
