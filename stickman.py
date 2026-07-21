import pygame
from settings import WIDTH, HEIGHT, GROUND, GRAVITY, SPEED, JUMP_VEL, WHITE

def draw_stickman(surf, x, y, facing_right=True):
    # 头（原 y-40  →  y-75）
    pygame.draw.circle(surf, WHITE, (int(x), int(y - 75)), 12, 1)
    # 身体（原 y-28 ~ y+10  →  y-63 ~ y-25）
    pygame.draw.line(surf, WHITE, (int(x), int(y - 63)), (int(x), int(y - 25)), 2)
    # 腿（原 y+10 ~ y+35  →  y-25 ~ y）
    pygame.draw.line(surf, WHITE, (int(x), int(y - 25)), (int(x) - 10, int(y)), 2)
    pygame.draw.line(surf, WHITE, (int(x), int(y - 25)), (int(x) + 10, int(y)), 2)
    # 手臂（原 y-15 ~ y-5  →  y-50 ~ y-40）
    arm_dir = 1 if facing_right else -1
    pygame.draw.line(surf, WHITE, (int(x), int(y - 50)), (int(x) + arm_dir * 15, int(y - 40)), 2)
    pygame.draw.line(surf, WHITE, (int(x), int(y - 50)), (int(x) - arm_dir * 15, int(y - 40)), 2)

class Stickman:
    def __init__(self):
        self.x = 200.0
        self.y = float(GROUND)   # 脚底 y 坐标，站在地面线上
        self.vx = 0.0
        self.vy = 0.0
        self.facing_right = True
        self.on_ground = True

    def update(self, cmd):
        # 水平速度控制
        if cmd == "forward":
            self.vx = SPEED
            self.facing_right = True
        elif cmd == "backward":
            self.vx = -SPEED
            self.facing_right = False
        else:               # "stop", "jump" 或未知命令时停止水平移动
            self.vx = 0

        # 跳跃
        if cmd == "jump" and self.on_ground:
            self.vy = JUMP_VEL
            self.on_ground = False

        # 物理更新
        self.vy += GRAVITY
        self.x += self.vx
        self.y += self.vy

        # 地面碰撞（脚底 y 接触 GROUND）
        if self.y >= GROUND:
            self.y = float(GROUND)
            self.vy = 0.0
            self.on_ground = True

        # 屏幕边界
        if self.x < 20:
            self.x = 20.0
        if self.x > WIDTH - 20:
            self.x = float(WIDTH - 20)

    def draw(self, surf):
        draw_stickman(surf, self.x, self.y, self.facing_right)