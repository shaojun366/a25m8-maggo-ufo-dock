# 从源码重建 V6.2

在本目录中用 Python 3.12 和虚拟环境安装 `requirements.txt` 中的依赖。需要生成整套模型时按以下顺序执行。所有输入几何均由脚本生成，无需从另一版套件复制零件。

```sh
python3 -m pip install -r requirements.txt
python3 src/components.py
python3 src/locks.py
python3 src/deck.py
python3 src/assembly.py
python3 src/brace.py
python3 src/verify_fit.py
python3 src/verify_watch.py
python3 verify_mesh.py
python3 build.py
python3 extras.py
python3 plate.py
python3 separation.py
```

- `src/core.py` 定义装配坐标。X 向右、Y 向面板上方、Z 向使用者，单位毫米。转换到桌面坐标时绕 X 轴转 64°，再平移到 (0, 75, 99)。
- `src/components.py` 的 `fits` 元组依次为支腿下钩总间隙、上下总间隙。`deltas` 控制螺纹半径增量，原板设计半径余量为 0.26 mm。`positions` 为中盘中心到托面的各档距离。支腿宽度与横撑槽口、齿高与槽深需要配套调整。
- `src/locks.py` 的 `WATCH_FIT` 保留 V6.1 左侧手表旋盖，三个参数分别控制卡脚径向增量、钩肩升高量和压边下降量。仅补打这件可单独运行 `python3 watch.py`。
- `src/verify_fit.py` 检查支腿的抽样插入位置、锁紧后的限位、八档齿片、USB 插头参考体和两种装配。螺纹按螺旋相位与牙型采样，外侧用旋转包络检查。另用 `verify_mesh.py` 对照实际导出的螺杆和面板孔网格。`src/verify_watch.py` 中带有 contact expected 的相交表示超行程后挡肩接触。验证脚本按原版参数编写，改尺寸须核对对应断言。
- `src/brace.py` 生成横撑并验证穿入、落座和走线。横撑单独提供，未并入两种装配 STEP。它的 STEP 已在整机坐标，STL 已翻转平放。
- 设计坐标单件 STEP 在 `assets`，贴床 STL 在 `parts`，装配 STEP、3MF、01–15 号 STL 与整盘 STL 在 `out`。完整编号映射见 `lay.py` 的 `files` 和 `names`。例外是 16 号横撑，来自 `assets/12_Brace.step` 和 `parts/12_Brace.stl`。额外的 04R 试验环盖不用于正式排盘。
- `build.py` 和 `extras.py` 会回读 3MF 并核对网格、件数、方向和变换。`plate.py` 验证 STL 连通性与有向边。`separation.py` 检查 15 件整盘的平面间距。不同内核版本和网格划分可能生成不同字节。所有几何检查都无法替代实物试配。

## 重绘图文指南

生成以上文件后，在装有 Blender 4.3、Noto Sans CJK 和 pyftsubset 的系统执行下列命令。字体路径见 `draw.py` 与 `src/layout.py`。图像位于 `render`，带编号的整盘图在 `out`，中文 PDF 在本目录。

```sh
python3 draw.py
python3 src/scene.py
blender -b -t 2 -P src/show.py
blender -b -t 2 -P src/brace_view.py
python3 src/layout.py
```
