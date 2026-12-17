# 重建模型

在本目录中使用 Python 3.12。先用虚拟环境安装 requirements.txt 中的依赖。只需要手表盖时运行以下命令。

```sh
python3 watch.py
```

生成的 parts/04_Watch.stl 已按打印方向贴床，assets/04_Watch.step 使用设计坐标，out/A25M8_V6.1_05_Watch.3mf 是补打盘。源码沿用建模阶段的分组名称，04_Watch 即套件的 05_Ring_Watch，04_USB 和 04_Phone 分别对应 06 和 07。全部名称与打印盘位置见 lay.py。

如需重建整套模型和验证配合，依次运行以下命令。

```sh
python3 src/components.py
python3 src/locks.py
python3 src/deck.py
python3 src/assembly.py
python3 src/verify_watch.py
python3 src/plates.py
python3 build.py
python3 plate.py
python3 separation.py
```

- src/core.py 定义尺寸、坐标系和放置方法。设计坐标 X 向右、Y 向面板上方、Z 向使用者，单位为毫米。装配时绕 X 轴转 64° 再平移到 (0, 75, 99)。
- src/locks.py 中 WATCH_FIT 依次控制卡脚径向增量、钩肩升高量和压边下降量。三个参数全为零可恢复 V6 标准手表盖。改尺寸后须同步调整验证脚本中的轴向边界。slot 函数定义原版面板卡槽。
- src/verify_watch.py 检查 V6.1 的几何配合。末尾 contact expected 是超出行程的预期挡止测试，出现 PASS 表示所有断言通过。此测试不计算摩擦力、打印变形或材料强度。
- 各零件 STEP 和 STL 输出到 assets、parts，分组盘输出到 builds，套件排盘及装配 STEP 输出到 out。不同版本的几何内核和网格划分可能生成不同的文件字节。

重绘配图为可选步骤。使用 Blender 4.3、Noto Sans CJK 和 pyftsubset，系统字体路径见 draw.py 与 src/layout.py。先完成以上重建步骤，再依次执行下列命令。

```sh
python3 draw.py
python3 src/scene.py
blender -b -t 2 -P src/show.py
python3 src/layout.py
```
