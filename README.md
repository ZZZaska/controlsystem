# 质量—弹簧—阻尼控制系统

本项目是一个用于控制系统教学与实验的质量—弹簧—阻尼系统
（Mass-Spring-Damper System）Python 仿真。代码源自
[BYU Controlbook 的 `_D_mass/python`](https://github.com/byu-controlbook/controlbook_public/tree/master/_D_mass/python)。

系统动力学方程为：

```text
m z̈ + b ż + k z = F
```

状态取为 `x = [z, ż]ᵀ`，因此：

```text
ż₁ = z₂
ż₂ = (F - b z₂ - k z₁) / m
```

## 文件功能

| 文件 | 功能 |
| --- | --- |
| `massParam.py` | 定义质量、弹簧刚度、阻尼、初始状态、仿真步长、动画尺寸和力限幅。 |
| `massDynamics.py` | 实现系统状态方程、输入限幅、输出方程和 RK4 数值积分。 |
| `hw03_massSim.py` | 开环主仿真脚本，连接信号发生器、动力学模型、动画和实时曲线。 |
| `testDynamics.py` | 使用 10 组状态和输入测试 `massDynamics.f(x, u)`。 |
| `signalGenerator.py` | 生成方波、锯齿波、阶跃、随机噪声和正弦信号。 |
| `massAnimation.py` | 实时显示质量块、弹簧、轨道和固定墙壁。 |
| `dataPlotter.py` | 绘制位置参考值、实际位置和控制力。 |
| `dataPlotterObserver.py` | 绘制实际状态、观测器估计状态及扰动估计。 |
| `loopshape_tools.py` | 提供频域性能指标绘制以及比例、积分、超前、滞后、低通和陷波环节。 |

## 已补全内容

原始目录是课程练习模板，存在以下不完整之处：

- `massParam.py` 中的关键参数为空，文件无法通过 Python 语法检查。
- `testDynamics.py` 依赖的 `massDynamics.py` 缺失。
- 缺少连接动力学、信号、动画和绘图模块的主仿真脚本。

本仓库现已：

- 将参数补全为 `m=5 kg`、`k=3 N/m`、`b=0.5 N·s/m`；
- 添加 `massDynamics.py`；
- 添加 `hw03_massSim.py`；
- 按当前 `dataPlotter.update(t, states, ctrl, reference)` 接口修正主脚本调用顺序。

`massDynamics.py` 和主仿真结构参考了公开的
[Controlbook 派生版本](https://github.com/cpaul-mech/controlbook_public/tree/546408b64a5130e039bf777408bc7906237de0f9/_D_mass/python)，
并按照本仓库当前接口做了兼容性整理。

## 环境依赖

基础动力学测试需要：

```bash
python3 -m pip install numpy
```

运行动画与绘图需要：

```bash
python3 -m pip install numpy matplotlib
```

使用 `loopshape_tools.py` 还需要：

```bash
python3 -m pip install scipy control
```

`massAnimation.py` 默认使用 Matplotlib 的 `TkAgg` 后端，因此系统还需要 Tk。

## 运行方法

先验证动力学方程：

```bash
python3 testDynamics.py
```

再运行开环仿真：

```bash
python3 hw03_massSim.py
```

仿真会显示系统动画和实时数据曲线。窗口中的 **Exit** 按钮或
`Ctrl+C` 可用于结束运行。

## 可继续扩展

当前项目已经具备开环仿真基础。后续可以增加：

- PID 控制器；
- 状态反馈与积分器；
- Luenberger 状态观测器；
- 扰动观测器；
- Loop Shaping 控制器；
- 自动化单元测试与无界面仿真模式。
