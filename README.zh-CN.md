# GestureDash · 手势控制火柴人

<p align="center">
  <a href="https://github.com/Sheldon-Tan/GestureDash/blob/main/main.py"><img alt="Python · 3.11 - 3.12" src="https://img.shields.io/badge/Python-3.11%20--%203.12-3776AB"></a>
  <a href="https://github.com/Sheldon-Tan/GestureDash/blob/main/stickman.py"><img alt="Pygame · 2.6.1" src="https://img.shields.io/badge/Pygame-2.6.1-258047"></a>
  <a href="https://github.com/Sheldon-Tan/GestureDash/blob/main/gesture_control.py"><img alt="MediaPipe · 0.10.21" src="https://img.shields.io/badge/MediaPipe-0.10.21-007E89"></a>
  <a href="https://github.com/Sheldon-Tan/GestureDash/blob/main/gesture_control.py"><img alt="input · webcam" src="https://img.shields.io/badge/input-webcam-8656BE"></a>
  <a href="https://github.com/Sheldon-Tan/GestureDash"><img alt="Repository size" src="https://img.shields.io/github/repo-size/Sheldon-Tan/GestureDash"></a>
  <a href="https://github.com/Sheldon-Tan/GestureDash/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/github/license/Sheldon-Tan/GestureDash"></a>
</p>

[English](README.md) · **简体中文**

**指尖朝上就跳，握拳就停。** 试试只靠一只手，连续跳过 10 个障碍。摄像头通过 OpenCV 和 MediaPipe 识别手势，Pygame 负责画面和计分。

[安装与运行](#安装与运行) · [详细玩法](#详细玩法) · [操作速查](#操作速查) · [计分与排行榜](#计分与排行榜) · [常见问题](#常见问题)

![火柴人跳过障碍，左上角显示 jump 命令](docs/images/jump.png)

<details>
<summary>查看主菜单、游戏过程和本地排行榜</summary>

![主菜单与手势提示](docs/images/menu.png)
![障碍从右侧靠近](docs/images/gameplay.png)
![本地排行榜](docs/images/leaderboard.png)

</details>

<sub>截图由游戏本身离屏绘制，使用模拟手势命令，未采集玩家画面。</sub>

## 安装与运行

如果玩过旧版，拉取更新前请备份 `highscores.txt`，更新后把它放回 `main.py` 所在目录，即可保留排行榜。

准备 Windows 桌面环境、摄像头和 Python 3.12，在 PowerShell 中运行下面的命令。如果已经下载并解压了[源码包](https://github.com/Sheldon-Tan/GestureDash/archive/refs/heads/main.zip)，进入 `main.py` 所在目录，从第三行开始。

```powershell
git clone https://github.com/Sheldon-Tan/GestureDash.git
Set-Location GestureDash
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

使用 Python 3.11 时把 `py -3.12` 换成 `py -3.11`。代码依赖旧版 `mp.solutions.hands`，建议保留上述版本。`opencv-contrib-python` 已提供 `cv2`，同一环境只需这一种 OpenCV 发行包。

游戏窗口用来操作菜单，**Gesture Camera** 窗口用来观察识别结果。移动和跳跃必须使用摄像头。

## 详细玩法

### 1. 游戏目标

火柴人初始位于画面左侧地面上，白色空心矩形障碍物会从画面右端生成并持续向左移动。你需要调整角色位置、把握跳跃时机，让障碍物从身后通过，尽可能提高分数。

碰到障碍物就会结束本局，保存成绩并回到主菜单。没有生命值或受伤后的无敌时间，每一局都是一次新的挑战。

### 2. 开始第一局

1. 将一只手完整放入摄像头画面，保持环境明亮、手部轮廓清晰。
2. 先握拳，观察摄像头窗口是否显示 `stop`，熟悉识别反馈。
3. 点击游戏主窗口的 **START GAME**，或在该窗口按 **Space / Enter** 开始。
4. 等待右侧障碍物接近，再用向上的手势跳过它。
5. 成功通过障碍后，右上角分数增加，角色附近会短暂出现 `+1`。

菜单按键需要由**游戏窗口**接收。如果按键没有反应，先单击游戏窗口，再按对应按键。

### 3. 四种手势如何使用

识别主要依据**手指相对于手腕的方向**，而不是整只手放在画面的哪一边。把手平移到画面右侧，不一定等于“向右前进”。

摄像头画面经过水平镜像处理，操作时以 **Gesture Camera 窗口中的手势方向和 Command 提示**为准。

| 手势 | 命令 | 游戏内效果 | 操作建议 |
| --- | --- | --- | --- |
| 握拳 | `stop` | 停止水平移动 | 想稳定站位时使用，障碍物仍会继续移动 |
| 张开手掌，手指整体朝画面右侧 | `forward` | 向右移动，角色面向右侧 | 尽量让手指呈水平向右，避免同时明显朝上 |
| 张开手掌，手指整体朝画面左侧 | `backward` | 向左移动，角色面向左侧 | 可用于微调站位、拉开与障碍物的距离 |
| 张开手掌，手指整体朝上 | `jump` | 在地面上时起跳 | 向上姿势保持清楚，避免斜向造成方向不确定 |

还需要注意以下行为：

- **停止不等于暂停**：握拳只停止角色的水平运动，障碍物、重力和计时仍然继续。
- **跳跃有落地限制**：空中不能再次起跳，没有二段跳，切换为停止也不会让已经开始的跳跃立刻结束。
- **保持向上会连续起跳**：如果落地时命令仍为 `jump`，角色会再次跳跃。想只跳一次，可在起跳后握拳。
- **一次只识别一个命令**：保持 `jump` 时不会同时向左或向右移动，在空中切换为左右手势，则可以调整水平位置。
- **移开手会停止**：正常采集到画面但没有检测到手时，命令变为 `stop`。
- **模糊方向可能保留上一条命令**：检测到手但方向不足以明确判断时，会沿用之前的命令。需要可靠停止时，优先握拳并确认显示 `stop`。

### 4. 如何判断起跳时机

- 先站在相对固定的位置练习，让障碍物靠近，再起跳。
- 障碍物还很远时就跳，可能在它到达前已经落地，等到贴近身体才跳，则容易直接碰撞。
- 识别和摄像头采集存在延迟，建议比预期略早做出向上手势。
- 想向右靠近障碍物时，要预留更长反应距离：角色向右、障碍物向左，会更快相遇。
- 分数上升后，新障碍物出现更频繁，除了眼前这一块，还要留意后面的障碍物。

角色到达左右边界后会被限制在窗口范围内，不会走出画面。碰撞判定使用身体附近的矩形区域，而非逐像素检测头部和四肢，因此视觉上贴得很近时仍应预留余量。

### 5. 看懂游戏画面

| 位置或元素 | 含义 |
| --- | --- |
| 左上角 `Gesture: ...` | 游戏当前读取的手势命令 |
| 右上角 `Score: ...` | 本局累计分数 |
| 水平白线 | 地面位置 |
| 白色空心矩形 | 需要躲避的障碍物 |
| 角色附近的 `+1` | 成功通过障碍物后的得分提示 |
| 摄像头窗口 `Command: ...` | 识别线程当前输出的命令 |
| 摄像头窗口 `FIST (geometry)` | 当前检测到握拳 |
| 摄像头窗口 `No Hand` | 当前没有检测到手 |

### 6. 本局结束与再次挑战

- **碰撞结束**：成绩保存到本地，分数归零，障碍物清空，角色回到初始位置，随后返回主菜单。
- **主动结束**：游戏进行时按 **Esc**，同样结算本局并回到主菜单。Esc 不是暂停键，也不能恢复刚才那一局。
- **再次挑战**：回到主菜单后再次点击 **START GAME**，或按 **Space / Enter**。
- **退出程序**：关闭游戏主窗口。若退出时本局分数大于 0，程序会尝试将其加入排行榜。

## 操作速查

| 所在界面 | 操作 | 作用 |
| --- | --- | --- |
| 主菜单 | 点击 `START GAME` | 开始游戏 |
| 主菜单 | `Space` / `Enter` | 开始游戏 |
| 主菜单 | 点击 `LEADERBOARD` 或按 `L` | 查看排行榜 |
| 游戏进行中 | 四种摄像头手势 | 控制角色移动、停止、跳跃 |
| 游戏进行中 | `Esc` | 结算本局并返回主菜单 |
| 排行榜 | 点击 `BACK`，或按 `Esc` / `B` | 返回主菜单 |
| 摄像头窗口 | `Q` | 结束摄像头采集线程，不会自动退出游戏主窗口 |
| 游戏主窗口 | 点击窗口关闭按钮 | 退出程序 |

> 结束摄像头采集后，游戏可能保留最后的命令。要完整结束游戏，请关闭游戏主窗口，若误按 `Q` 后想继续使用手势，建议重新启动程序。

## 计分与排行榜

### 得分规则

- 每个障碍物只能计分一次。
- 障碍物完整通过角色身体判定区的左侧后，获得 **1 分**。
- 分数不按存活时间、移动距离或跳跃次数计算。
- 仅仅跳起来不会加分，需要等障碍物真正通过。

### 难度变化

当前版本通过缩短**障碍物生成间隔**增加难度，障碍物的水平速度保持不变：

```text
生成间隔 = max(1000, 2000 - 当前分数 × 20) 毫秒
```

| 当前分数 | 新障碍物生成间隔 |
| --- | --- |
| 0 | 2.0 秒 |
| 10 | 1.8 秒 |
| 25 | 1.5 秒 |
| 50 及以上 | 1.0 秒，达到当前下限 |

### 成绩保存

- 使用项目根目录下的 **`highscores.txt`**，每行保存一个整数分数。
- 碰撞、游戏中按 Esc，以及有分数时正常关闭主窗口，都会触发成绩保存。
- 成绩从高到低排序，保留前 **10** 条，相同分数可以出现多次。
- 第一名显示为金色。排行榜为本机记录，没有账号、玩家姓名或在线排名功能。
- 首次保存成绩时自动创建文件。个人成绩只留在本机，Git 会忽略它。

需要重置记录时，先退出游戏、备份 `highscores.txt`，再清空该文件即可。程序下次启动会读取清空后的记录。

## 手势识别原理

1. OpenCV 从默认摄像头采集画面，并将画面水平镜像后转换为 RGB。
2. MediaPipe Hands 检测一只手的 21 个关键点。
3. 程序优先使用关键点的凸包几何关系判断是否握拳，握拳时输出 `stop`。
4. 非握拳时，以手腕为参考，统计除手腕和拇指以外的关键点分别位于右侧、左侧和上方的比例。
5. 主方向比例需要大于 `0.7`，且比第二方向高出 `0.15` 以上，才输出对应方向命令。
6. 摄像头识别在后台线程中运行，通过带锁的共享命令字典将结果传给游戏主循环。

手势方向相近、手指遮挡或光线不足，都可能让命令判断不稳定。以摄像头窗口的命令文字校准自己的手势，通常比仅凭手的位置猜测更容易上手。

## 项目结构

```text
GestureDash/
├── main.py                               # 程序入口、状态切换、计分与成绩读写
├── gesture_control.py                    # 摄像头采集、手部关键点和手势识别
├── stickman.py                           # 角色运动、跳跃和绘制
├── obstacles.py                          # 障碍物生成、移动和绘制
├── menu.py                               # 主菜单和排行榜界面
├── settings.py                           # 窗口、物理、颜色和障碍物参数
├── head.png                              # 角色头部图片
├── requirements.txt                      # 安装游戏依赖
├── convert_head.py                       # 可选的头像转换工具
├── hand_landmark_tracking_cpu.binarypb    # 现有手部跟踪资源文件
├── main.spec                             # 现有 PyInstaller 打包配置
├── docs/
│   └── images/                           # README 配图
└── README.md
```

日常游玩运行根目录的 `main.py` 即可。`convert_head.py` 是独立的图片处理工具，不需要在启动游戏前运行，如果要使用它，需另行安装 Pillow，并准备脚本要求的输入图片。

## 自定义游戏

修改 `settings.py` 后重新启动游戏即可生效：

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `WIDTH` / `HEIGHT` | `1600` / `500` | 游戏窗口宽度和高度 |
| `FPS` | `60` | 目标帧率 |
| `GROUND` | `300` | 地面纵坐标 |
| `SPEED` | `4` | 角色水平移动速度，单位为像素/帧 |
| `GRAVITY` | `0.8` | 每帧增加的竖直速度 |
| `JUMP_VEL` | `-16` | 起跳竖直速度，负值表示向上 |
| `OBSTACLE_SPEED` | `4` | 障碍物向左移动速度，单位为像素/帧 |
| `OBSTACLE_WIDTH` / `OBSTACLE_HEIGHT` | `20` / `30` | 障碍物尺寸 |
| `INITIAL_SPAWN_INTERVAL` | `2000` | 初始障碍物生成间隔，单位毫秒 |
| `MIN_SPAWN_INTERVAL` | `1000` | 障碍物生成间隔下限，单位毫秒 |
| `SPAWN_ACCELERATION` | `20` | 每增加 1 分减少的生成间隔，单位毫秒 |

新手可以适当降低 `OBSTACLE_SPEED` 或增大生成间隔。运动逻辑按帧更新，修改 `FPS` 也会影响实际运动节奏，不只是画面流畅度。

手势方向阈值位于 `gesture_control.py` 的 `DIRECTION_RATIO_THRESHOLD` 和 `RATIO_MARGIN`，`settings.py` 中的 `PALM_THRESHOLD` 当前没有参与实际识别，修改它不会改变手势判断。

## 常见问题

### 摄像头打不开，或没有出现摄像头画面

- 检查设备是否连接，以及系统是否允许桌面应用访问摄像头。
- 关闭可能占用摄像头的视频会议、录屏或其他程序后重试。
- 多摄像头设备可以在 `gesture_control.py` 中将 `cv2.VideoCapture(0)` 的编号改为 `1` 等，再重新运行。
- 在终端检查是否出现摄像头打开失败或依赖相关错误。

### 手势识别不准，角色不动或方向不符合预期

- 保证整只手在画面内，避免遮挡手腕和指尖，保持适当距离与充足光线。
- 尽量只放入一只手，使用清晰的水平或竖直姿势。
- 看 `Gesture Camera` 中的 `Command`，确认实际识别到了什么。
- 需要停止时握拳，斜向手掌可能让程序沿用上一条命令。
- 当前版本需要摄像头，方向键无法代替手势。

### `module 'mediapipe' has no attribute 'solutions'`

当前代码依赖旧版 `mp.solutions.hands` 接口。请确认使用的是上文虚拟环境，并安装示例中的 `mediapipe==0.10.21`，避免直接升级到接口不兼容的版本。也要检查项目目录是否存在同名 `mediapipe.py` 文件干扰导入。

### 提示 `ModuleNotFoundError`

用运行游戏的同一个 Python 安装依赖。例如，本文使用 `.\.venv\Scripts\python.exe` 安装，也使用它运行 `main.py`，避免将库安装到另一个 Python 环境。

### 角色头部变成圆圈，或找不到 `head.png`

确认 `head.png` 位于项目根目录，并先进入该目录再启动。图片加载失败时，程序会回退为默认圆形头部。不要只把 `main.py` 单独复制出去运行。

### Esc 为什么不能暂停？

当前版本没有暂停状态。游戏中的 Esc 会结算并返回菜单，握拳停止角色时，障碍物也不会暂停。

### 排行榜后几行显示拥挤

当前默认窗口高度为 500 像素，排行榜的固定行距和返回按钮区域可能重叠，末行也靠近窗口底部。成绩仍按前 10 条保存，可通过调整窗口高度及 `menu.py` 布局改善展示。

### 为什么没有现成的安装包或一键打包命令？

仓库中包含 `main.spec`，但现有配置仅显式加入了一个跟踪资源文件，没有完整列出 `head.png` 和 MediaPipe 相关资源。发布可执行文件前需要补齐打包资源并实际测试，因此本文优先提供源码运行方法。

## 后续可扩展方向

以下是可以继续完善的方向，尚不属于当前已实现功能：

- 增加键盘备用操作与游戏暂停。
- 增加手势去抖、命令超时复位和识别状态提示。
- 改善排行榜布局，支持姓名和历史记录管理。
- 增加音效、更多障碍物和难度选择。
- 整理依赖文件、完善打包配置和发布流程。



[反馈手势识别问题](https://github.com/Sheldon-Tan/GestureDash/issues/new)时，请注明 Python 版本和摄像头窗口显示的命令，无需上传个人影像。

## 许可证

本项目的原创代码采用 [MIT 许可证](LICENSE)。MediaPipe、跟踪图文件 `hand_landmark_tracking_cpu.binarypb` 及其他第三方依赖保留原许可。头像和截图中的美术素材不在代码授权范围内。
