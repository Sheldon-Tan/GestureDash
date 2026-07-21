import pygame
from settings import *

class Menu:
    def __init__(self):
        self.title_font = pygame.font.Font(None, 72)
        self.hint_font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.mode = "menu"

        # 按钮矩形
        self.start_btn = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 80, 200, 50)
        self.leaderboard_btn = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 150, 200, 50)
        self.back_btn = pygame.Rect(WIDTH//2 - 100, HEIGHT - 100, 200, 50)

    def handle_event(self, event):
        if self.mode == "menu":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.start_btn.collidepoint(event.pos):
                    return "start"
                if self.leaderboard_btn.collidepoint(event.pos):
                    return "leaderboard"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    return "start"
                if event.key == pygame.K_l:
                    return "leaderboard"
        elif self.mode == "leaderboard":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.back_btn.collidepoint(event.pos):
                    return "back"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_b:
                    return "back"
        return None

    def draw_menu(self, screen):
        screen.fill(BLACK)
        for x in range(0, WIDTH, 40):
            pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT), 1)
        for y in range(0, HEIGHT, 40):
            pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y), 1)

        title_text = self.title_font.render("STICKMAN GAME", True, WHITE)
        title_rect = title_text.get_rect(center=(WIDTH//2, HEIGHT//2 - 120))
        screen.blit(title_text, title_rect)

        controls = [
            "FIST = STOP    Palm RIGHT = FORWARD",
            "Palm LEFT = BACKWARD    Palm UP = JUMP"
        ]
        y_offset = HEIGHT//2 - 40
        for line in controls:
            ctrl_text = self.small_font.render(line, True, WHITE)
            ctrl_rect = ctrl_text.get_rect(center=(WIDTH//2, y_offset))
            screen.blit(ctrl_text, ctrl_rect)
            y_offset += 25

        def draw_button(rect, text):
            pygame.draw.rect(screen, WHITE, rect, 2)
            txt = self.small_font.render(text, True, WHITE)
            txt_rect = txt.get_rect(center=rect.center)
            screen.blit(txt, txt_rect)

        draw_button(self.start_btn, "START GAME")
        draw_button(self.leaderboard_btn, "LEADERBOARD")

        hint = self.small_font.render("or press SPACE / L", True, WHITE)
        hint_rect = hint.get_rect(center=(WIDTH//2, HEIGHT//2 + 220))
        screen.blit(hint, hint_rect)

    def draw_leaderboard(self, screen, scores):
        screen.fill(BLACK)
        # 网格背景
        for x in range(0, WIDTH, 40):
            pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT), 1)
        for y in range(0, HEIGHT, 40):
            pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y), 1)

        title_text = self.title_font.render("LEADERBOARD", True, WHITE)
        title_rect = title_text.get_rect(center=(WIDTH//2, 60))
        screen.blit(title_text, title_rect)

        # 表格区域设置
        table_left = WIDTH//2 - 200
        table_top = 120
        row_height = 36
        col_widths = [80, 240, 80]  # 名次 | 空白 | 分数 列宽
        divider_x = table_left + col_widths[0]      # 竖线位置（名次之后）
        score_col_x = table_left + col_widths[0] + col_widths[1]  # 分数列起点

        # 如果没有分数，居中提示
        if not scores:
            empty_text = self.hint_font.render("No scores yet", True, WHITE)
            empty_rect = empty_text.get_rect(center=(WIDTH//2, HEIGHT//2))
            screen.blit(empty_text, empty_rect)
        else:
            # 表头
            header_y = table_top
            rank_header = self.small_font.render("RANK", True, WHITE)
            score_header = self.small_font.render("SCORE", True, WHITE)
            screen.blit(rank_header, (table_left + 10, header_y + 5))
            screen.blit(score_header, (score_col_x + 10, header_y + 5))
            # 表头下横线
            pygame.draw.line(screen, WHITE, (table_left, header_y + row_height - 5),
                             (table_left + sum(col_widths), header_y + row_height - 5), 2)

            # 绘制各行
            for i, sc in enumerate(scores[:10]):
                y = table_top + (i + 1) * row_height
                rank = i + 1
                color = WHITE if rank > 1 else (255, 215, 0)  # 第一名金色

                # 名次
                rank_str = f"#{rank}"
                rank_txt = self.small_font.render(rank_str, True, color)
                screen.blit(rank_txt, (table_left + 10, y + 5))

                # 分数
                score_str = str(sc)
                score_txt = self.small_font.render(score_str, True, color)
                screen.blit(score_txt, (score_col_x + 10, y + 5))

                # 行间隔线（最后一行不画）
                if i < min(len(scores), 10) - 1:
                    line_y = y + row_height
                    pygame.draw.line(screen, GRAY, (table_left, line_y),
                                     (table_left + sum(col_widths), line_y), 1)

        # 竖线（分隔名次和分数）
        pygame.draw.line(screen, WHITE, (divider_x, table_top), (divider_x, table_top + (min(len(scores), 10)+1)*row_height), 2)

        # 返回按钮
        pygame.draw.rect(screen, WHITE, self.back_btn, 2)
        back_txt = self.small_font.render("BACK", True, WHITE)
        back_rect = back_txt.get_rect(center=self.back_btn.center)
        screen.blit(back_txt, back_rect)

        hint = self.small_font.render("or press ESC / B", True, WHITE)
        hint_rect = hint.get_rect(center=(WIDTH//2, HEIGHT - 60))
        screen.blit(hint, hint_rect)

    def switch_to(self, mode):
        self.mode = mode