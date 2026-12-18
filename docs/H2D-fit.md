# H2D 与 PLA Basic 的装配间隙

**优先用现有面板试配。** 先把试件和正式件设成相同的打印方向、同一喷嘴和同一卷料。让试件完全冷却，清除接缝凸点与首层毛边，再选择能徒手装到底、锁紧后不摇的最紧一档。只要需要硬掰、钩根发白或螺纹卡死，就退一档。

## 能从公开资料判断什么

- [Tom's Hardware 的 H2D 评测](https://www.tomshardware.com/3d-printing/bambu-lab-h2d-review)与[设备说明](https://3dprintingcanada.com/products/bambu-lab-h2d)提到的 **50 μm** 指选配视觉编码板校准后的 XY 运动精度。成品尺寸还受线宽、材料冷却收缩、接缝、首层与打印方向影响。
- [TechRadar 的 H2D 实测](https://www.techradar.com/pro/bambu-lab-h2d-review)在 *Print quality* 一节给出两组 5–25 mm 圆柱的 XY 平均绝对尺寸误差，分别为 **0.113 mm 和 0.150 mm**。其中一个标称 25 mm 的圆柱实测 X 为 24.78 mm、Y 为 24.87 mm。同一尺寸在不同方向也有差别。该测试不能代表任一台 H2D 配 PLA Basic 的保证公差，也不能直接换算成长槽或螺纹所需的补偿量。
- V6.1 下钩净厚 12.78 mm，对应面板厚 12.40 mm，**总间隙 0.38 mm**。支腿上下净跨 78.52 mm，对应面板高 78.00 mm，**总间隙 0.52 mm**。若居中，上下各余 0.26 mm。收紧导向可减小摆动，承重方向还需由实体接触面限位。过分拧紧 PLA 螺纹容易滑牙，不能长期替代止挡。

## Bambu Studio 起始设置

以下设置供 H2D、0.4 mm 喷嘴、PLA Basic 的试配使用。已校准好的材料参数优先保留。3MF 仅含几何时需在切片器内选择机型、材料与工艺。

| 项目 | 官方预设或功能 | 本项目试配建议 |
| --- | --- | --- |
| 工艺 | [0.16 mm Balanced Quality][balanced] 外墙 60、内墙 150 mm/s。[Standard][standard] 分别为 200、300 mm/s | 从 Balanced Quality 起步。为延续原版试配条件，可用外墙 40、内墙 80、首层与小轮廓 25 mm/s |
| 层高和象脚 | [0.4 mm 喷嘴的 0.16 mm 工艺][layer] 将象脚补偿设为 0.15 mm | 普通层、首层均用 0.16 mm。象脚补偿从 0.15 mm 起，仅在贴床边缘有鼓包时单独复核 |
| 材料流量 | [PLA Basic 的 H2D 参数][pla] 流量比为 0.98 | 按实际材料和喷嘴校准，避免用全局流量解决局部松动 |
| 尺寸补偿 | [通用预设][common] 的 XY 孔洞与轮廓补偿均为 0。[功能说明][circle] 将自动圆形补偿限定在直径小于 50 mm 的圆孔与圆轮廓 | 100% 缩放，手动 XY 补偿从 0 起。自动圆形补偿在整批试件和正式件中保持同一状态，初次试配建议关闭。长槽、开口卡钩需单独试装 |

## 无需卡尺的检查顺序

1. **先看能否插入。** 支腿按原设计方向侧放打印，检查实际面板两侧。只在开头卡住，先看毛刺或象脚。全程发涩，再换宽松档。翻面打印会改变误差方向。
2. **再看哪个位置松。** 用手捏住面板和支腿接触面，轻推脚尖。若摆动消失，检查螺帽是否已压紧背面、有无提前顶底。若仍能扭动，优先确认上下挡边是否贴合。滑托锁紧后仍下移时，检查两侧止挡是否处在同一位置。
3. **一次只改一处。** 选用相邻试件档位优先于全局缩放。若确需切片微调，按对象单独处理并复打试件。[XY 孔洞补偿][xy] 取正会扩大闭孔，取负会缩小闭孔。对规则竖直圆孔，径向偏移 0.02 mm 的直径变化约为 0.04 mm。开口槽、侧印孔和螺纹不能直接照搬此换算。
4. **再查使用后的松动。** 断电、扶住设备并在软垫上试装。先空载，再逐渐加载，记录托架位置。经过数次取放、一天及两天后复查滑移与回松。出现白化、裂纹、持续滑落、明显发热或变形时停用。数字装配不能验证实物摩擦、疲劳和热变形。

以上预设链接固定到 Bambu Studio 源码版本 `e80c5de`。不同软件版本或自定义预设可能不同，打印前核对本机实际选项。推荐值是试配起点，尚未在具体机器上测量确认。

[balanced]: https://github.com/bambulab/BambuStudio/blob/e80c5de18619d4a242c687fe2684c53fe4501ed9/resources/profiles/BBL/process/0.16mm%20Balanced%20Quality%20%40BBL%20H2D.json
[standard]: https://github.com/bambulab/BambuStudio/blob/e80c5de18619d4a242c687fe2684c53fe4501ed9/resources/profiles/BBL/process/0.16mm%20Standard%20%40BBL%20H2D.json
[layer]: https://github.com/bambulab/BambuStudio/blob/e80c5de18619d4a242c687fe2684c53fe4501ed9/resources/profiles/BBL/process/fdm_process_dual_0.16_nozzle_0.4.json
[pla]: https://github.com/bambulab/BambuStudio/blob/e80c5de18619d4a242c687fe2684c53fe4501ed9/resources/profiles/BBL/filament/Bambu%20PLA%20Basic%20%40BBL%20H2D.json
[common]: https://github.com/bambulab/BambuStudio/blob/e80c5de18619d4a242c687fe2684c53fe4501ed9/resources/profiles/BBL/process/fdm_process_common.json#L226-L227
[circle]: https://github.com/bambulab/BambuStudio/blob/e80c5de18619d4a242c687fe2684c53fe4501ed9/src/libslic3r/PrintConfig.cpp#L7225-L7231
[xy]: https://github.com/bambulab/BambuStudio/blob/e80c5de18619d4a242c687fe2684c53fe4501ed9/src/libslic3r/PrintConfig.cpp#L7673-L7691
