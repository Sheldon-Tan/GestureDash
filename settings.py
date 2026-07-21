# ---------- 屏幕 ----------
WIDTH = 1600
HEIGHT = 500
FPS = 60

# ---------- 颜色（黑白像素风格） ----------
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY  = (128, 128, 128)

# ---------- 物理 ----------
GRAVITY = 0.8
SPEED = 4
JUMP_VEL = -16
GROUND = 300          # 地面 y 坐标（火柴人脚底位置）

# ---------- 手势识别阈值 ----------
PALM_THRESHOLD = 0.6   # 法向量分量超过此值视为有效手势（备用）

# ---------- 障碍物 ----------
OBSTACLE_SPEED = 4
OBSTACLE_WIDTH = 20
OBSTACLE_HEIGHT = 30

# 障碍物生成时间动态变化
INITIAL_SPAWN_INTERVAL = 2000   # 初始生成间隔 (ms)
MIN_SPAWN_INTERVAL = 1000       # 最快生成间隔 (ms)
SPAWN_ACCELERATION = 20         # 每得 1 分间隔减少的毫秒数

# ---------- 分数显示 ----------
SCORE_FONT_SIZE = 36

