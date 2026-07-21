import pygame
import sys
import threading
import os
from settings import *
from gesture_control import start_gesture_thread
from stickman import Stickman
from obstacles import (
    init_obstacles, spawn_obstacle, update_obstacles, draw_obstacles, obstacles
)
from menu import Menu

def resource_path(relative_path):
    """获取打包后资源的绝对路径"""
    if getattr(sys, 'frozen', False):
        # 运行时，PyInstaller 会把资源解压到临时文件夹，路径存在 sys._MEIPASS 里
        base_path = sys._MEIPASS
    else:
        # 开发时，直接使用当前文件的目录
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

def writable_path(relative_path):
    """获取 exe 所在目录的可写文件路径（用于保存分数）"""
    if getattr(sys, 'frozen', False):
        base_path = os.path.dirname(sys.executable)  # exe 所在的文件夹
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

# ---------- 加分动画 ----------
class PopupText:
    def __init__(self, x, y, text="+1"):
        self.x = x
        self.y = y
        self.text = text
        self.alpha = 255
        self.vy = -2
        self.font = pygame.font.Font(None, 28)

    def update(self):
        self.y += self.vy
        self.alpha -= 5
        return self.alpha > 0

    def draw(self, surf):
        text_surf = self.font.render(self.text, True, WHITE)
        text_surf.set_alpha(self.alpha)
        rect = text_surf.get_rect(center=(self.x, self.y))
        surf.blit(text_surf, rect)

# ---------- 排行榜存储 ----------
SCORES_FILE = writable_path("highscores.txt")
MAX_SCORES = 10

def load_scores():
    """加载分数列表，返回从高到低排序的列表"""
    if os.path.exists(SCORES_FILE):
        try:
            with open(SCORES_FILE, "r") as f:
                scores = []
                for line in f:
                    line = line.strip()
                    if line and line.isdigit():
                        scores.append(int(line))
                scores.sort(reverse=True)
                return scores[:MAX_SCORES]
        except:
            return []
    return []

def save_scores(scores):
    """保存分数列表（每行一个）"""
    try:
        with open(SCORES_FILE, "w") as f:
            for s in scores[:MAX_SCORES]:
                f.write(f"{s}\n")
    except:
        print("无法保存排行榜")

def add_score(new_score, current_scores):
    """将新分数插入并保持前 MAX_SCORES 名，返回新列表"""
    current_scores.append(new_score)
    current_scores.sort(reverse=True)
    return current_scores[:MAX_SCORES]

def reset_game(player, popups_list, score):
    player.x = 200.0
    player.y = float(GROUND)
    player.vx = 0.0
    player.vy = 0.0
    player.on_ground = True
    init_obstacles()
    popups_list.clear()
    return 0

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("火柴人 · 手势控制")
    clock = pygame.time.Clock()

    # 加载历史排行榜
    scores = load_scores()

    # 手势识别线程
    command_dict, lock = start_gesture_thread()

    player = Stickman()
    popups = []
    score = 0
    init_obstacles()

    small_font = pygame.font.Font(None, 18)
    score_font = pygame.font.Font(None, SCORE_FONT_SIZE)

    menu = Menu()
    state = "MENU"
    last_spawn_time = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if state == "MENU":
                action = menu.handle_event(event)
                if action == "start":
                    state = "PLAYING"
                    last_spawn_time = pygame.time.get_ticks()
                elif action == "leaderboard":
                    state = "LEADERBOARD"
                    menu.switch_to("leaderboard")

            elif state == "LEADERBOARD":
                action = menu.handle_event(event)
                if action == "back":
                    state = "MENU"
                    menu.switch_to("menu")

            elif state == "PLAYING":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    # 保存本次分数到排行榜
                    scores = add_score(score, scores)
                    save_scores(scores)
                    score = reset_game(player, popups, score)
                    state = "MENU"

        if state == "MENU":
            menu.draw_menu(screen)
            pygame.display.flip()
            clock.tick(FPS)
            continue

        if state == "LEADERBOARD":
            menu.draw_leaderboard(screen, scores)
            pygame.display.flip()
            clock.tick(FPS)
            continue

        # ---- 游戏状态 ----
        current_interval = max(MIN_SPAWN_INTERVAL,
                               INITIAL_SPAWN_INTERVAL - score * SPAWN_ACCELERATION)
        now = pygame.time.get_ticks()
        if now - last_spawn_time >= current_interval:
            spawn_obstacle()
            last_spawn_time = now

        with lock:
            cmd = command_dict["cmd"]

        player.update(cmd)
        update_obstacles()

        player_rect = pygame.Rect(player.x - 10, player.y - 50, 20, 50)
        collided = any(player_rect.colliderect(obs.rect) for obs in obstacles)
        if collided:
            # 保存分数到排行榜
            scores = add_score(score, scores)
            save_scores(scores)
            score = reset_game(player, popups, score)
            state = "MENU"
            continue

        for obs in obstacles:
            if not obs.scored and obs.rect.right < player.x - 10:
                obs.scored = True
                score += 1
                popups.append(PopupText(player.x, player.y - 75))

        popups = [p for p in popups if p.update()]

        # 绘制
        screen.fill(BLACK)
        for x in range(0, WIDTH, 40):
            pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT), 1)
        for y in range(0, HEIGHT, 40):
            pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y), 1)
        pygame.draw.line(screen, WHITE, (0, GROUND), (WIDTH, GROUND), 2)
        draw_obstacles(screen)
        player.draw(screen)
        for p in popups:
            p.draw(screen)
        cmd_text = small_font.render(f"Gesture: {cmd}", True, WHITE)
        screen.blit(cmd_text, (10, 10))
        score_text = score_font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (WIDTH - 250, 10))

        pygame.display.flip()
        clock.tick(FPS)

    # 退出前保存当前分数（如果比排行榜中某些分高）
    if score > 0:
        scores = add_score(score, scores)
        save_scores(scores)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()