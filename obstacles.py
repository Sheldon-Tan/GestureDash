import pygame
from settings import WIDTH, GROUND, OBSTACLE_WIDTH, OBSTACLE_HEIGHT, OBSTACLE_SPEED, WHITE

SPAWN_EVENT = pygame.USEREVENT + 1
obstacles = []

class Obstacle:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.scored = False   # 是否已计分

def init_obstacles():
    obstacles.clear()

def spawn_obstacle():
    obstacles.append(Obstacle(WIDTH, GROUND - OBSTACLE_HEIGHT, OBSTACLE_WIDTH, OBSTACLE_HEIGHT))

def update_obstacles():
    for obs in obstacles:
        obs.rect.x -= OBSTACLE_SPEED
    # 移除完全移出屏幕左侧的障碍物
    obstacles[:] = [obs for obs in obstacles if obs.rect.x > -OBSTACLE_WIDTH]

def draw_obstacles(surf):
    for obs in obstacles:
        pygame.draw.rect(surf, WHITE, obs.rect, 1)  # 空心矩形，像素风格