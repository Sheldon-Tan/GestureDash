import pygame
import os
import sys
from settings import WIDTH, HEIGHT, GROUND, GRAVITY, SPEED, JUMP_VEL, WHITE

# ---------- 资源路径函数（兼容 PyInstaller 打包） ----------
def resource_path(relative_path):
    """获取资源绝对路径，兼容开发与打包后的路径"""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

# ---------- 加载并缓存头部图片 ----------
head_img = None

def load_head_image():
    global head_img
    if head_img is None:
        try:
            img_path = resource_path("head.png")
            head_img = pygame.image.load(img_path).convert_alpha()
        except:
            print("未找到 head.png，将使用默认圆圈")
    return head_img

def draw_stickman(surf, x, y, facing_right=True):
    # 头（优先用图片，否则画圆圈）
    head_image = load_head_image()
    if head_image:
        # 缩放图片到合适大小（例如24x24像素）
        head_size = 50
        scaled_head = pygame.transform.smoothscale(head_image, (head_size, head_size))
        # 水平翻转：根据朝向
        if not facing_right:
            scaled_head = pygame.transform.flip(scaled_head, True, False)
        # 头部中心位置（原圆圈圆心 y-75）
        head_rect = scaled_head.get_rect(center=(int(x)+16, int(y - 75)))
        surf.blit(scaled_head, head_rect)
    else:
        # 默认画圆圈
        pygame.draw.circle(surf, WHITE, (int(x), int(y - 75)), 12, 1)

    # 身体
    pygame.draw.line(surf, WHITE, (int(x), int(y - 63)), (int(x), int(y - 25)), 2)
    # 腿
    pygame.draw.line(surf, WHITE, (int(x), int(y - 25)), (int(x) - 10, int(y)), 2)
    pygame.draw.line(surf, WHITE, (int(x), int(y - 25)), (int(x) + 10, int(y)), 2)
    # 手臂
    arm_dir = 1 if facing_right else -1
    # pygame.draw.line(surf, WHITE, (int(x), int(y - 50)), (int(x) + arm_dir * 15, int(y - 40)), 2)
    pygame.draw.line(surf, WHITE, (int(x), int(y - 50)), (int(x) + arm_dir * 40, int(y - 60)), 2)
    pygame.draw.line(surf, WHITE, (int(x), int(y - 50)), (int(x) - arm_dir * 15, int(y - 40)), 2)

# ---------- Stickman 类保持不变 ----------
class Stickman:
    def __init__(self):
        self.x = 200.0
        self.y = float(GROUND)
        self.vx = 0.0
        self.vy = 0.0
        self.facing_right = True
        self.on_ground = True

    def update(self, cmd):
        if cmd == "forward":
            self.vx = SPEED
            self.facing_right = True
        elif cmd == "backward":
            self.vx = -SPEED
            self.facing_right = False
        else:
            self.vx = 0
        if cmd == "jump" and self.on_ground:
            self.vy = JUMP_VEL
            self.on_ground = False
        self.vy += GRAVITY
        self.x += self.vx
        self.y += self.vy
        if self.y >= GROUND:
            self.y = float(GROUND)
            self.vy = 0.0
            self.on_ground = True
        if self.x < 20:
            self.x = 20.0
        if self.x > WIDTH - 20:
            self.x = float(WIDTH - 20)

    def draw(self, surf):
        draw_stickman(surf, self.x, self.y, self.facing_right)