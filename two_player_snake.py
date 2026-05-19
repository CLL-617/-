"""
双人对战贪吃蛇游戏
安装依赖：pip install pygame
运行方式：python two_player_snake.py
"""

import os
import random
import sys
from pathlib import Path

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

try:
    import pygame
except ModuleNotFoundError:
    print("未安装 pygame，请先在终端运行：pip install pygame")
    raise SystemExit(1)


CELL_SIZE = 20
GRID_WIDTH = 40
GRID_HEIGHT = 30
TOP_BAR_HEIGHT = 50
SCREEN_WIDTH = CELL_SIZE * GRID_WIDTH
SCREEN_HEIGHT = CELL_SIZE * GRID_HEIGHT + TOP_BAR_HEIGHT
FPS = 10
INITIAL_LENGTH = 3

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (30, 144, 255)
PINK = (255, 105, 180)
RED = (255, 0, 0)
GRAY = (45, 45, 45)
FONT_FILES = [
    "msyh.ttc",
    "simhei.ttf",
    "simsun.ttc",
    "arial.ttf",
]

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class Snake:
    def __init__(self, body, direction, color):
        self.body = body[:]
        self.direction = direction
        self.next_direction = direction
        self.color = color
        self.score = 0
        self.alive = True

    @property
    def head(self):
        return self.body[0]

    def change_direction(self, new_direction):
        if (new_direction[0] + self.direction[0], new_direction[1] + self.direction[1]) != (0, 0):
            self.next_direction = new_direction

    def move(self):
        self.direction = self.next_direction
        head_x, head_y = self.head
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)
        self.body.insert(0, new_head)
        self.body.pop()

    def grow(self):
        self.body.append(self.body[-1])
        self.score += 10


class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("双人对战贪吃蛇")
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = self.load_font(26)
        self.big_font = self.load_font(44)
        self.reset_game()

    def load_font(self, size):
        font_dir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
        for font_file in FONT_FILES:
            font_path = font_dir / font_file
            if font_path.exists():
                return pygame.font.Font(str(font_path), size)
        return pygame.font.Font(None, size)

    def reset_game(self):
        player1_body = [(8, 15), (7, 15), (6, 15)]
        player2_body = [(31, 15), (32, 15), (33, 15)]
        self.player1 = Snake(player1_body, RIGHT, BLUE)
        self.player2 = Snake(player2_body, LEFT, PINK)
        self.game_over = False
        self.result_text = ""
        self.food = self.spawn_food()

    def spawn_food(self):
        occupied = set(self.player1.body + self.player2.body)
        free_cells = [
            (x, y)
            for x in range(GRID_WIDTH)
            for y in range(GRID_HEIGHT)
            if (x, y) not in occupied
        ]
        return random.choice(free_cells) if free_cells else None

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if self.game_over and event.key == pygame.K_SPACE:
                    self.reset_game()
                    continue
                if self.game_over:
                    continue
                if event.key == pygame.K_w:
                    self.player1.change_direction(UP)
                elif event.key == pygame.K_s:
                    self.player1.change_direction(DOWN)
                elif event.key == pygame.K_a:
                    self.player1.change_direction(LEFT)
                elif event.key == pygame.K_d:
                    self.player1.change_direction(RIGHT)
                elif event.key == pygame.K_UP:
                    self.player2.change_direction(UP)
                elif event.key == pygame.K_DOWN:
                    self.player2.change_direction(DOWN)
                elif event.key == pygame.K_LEFT:
                    self.player2.change_direction(LEFT)
                elif event.key == pygame.K_RIGHT:
                    self.player2.change_direction(RIGHT)

    def update(self):
        if self.game_over:
            return

        self.player1.move()
        self.player2.move()

        if self.food and self.player1.head == self.food:
            self.player1.grow()
            self.food = self.spawn_food()
        if self.food and self.player2.head == self.food:
            self.player2.grow()
            self.food = self.spawn_food()

        self.check_collisions()

    def check_collisions(self):
        p1_dead = self.is_dead(self.player1, self.player2)
        p2_dead = self.is_dead(self.player2, self.player1)

        if self.player1.head == self.player2.head:
            p1_dead = True
            p2_dead = True

        if not p1_dead and not p2_dead:
            return

        self.player1.alive = not p1_dead
        self.player2.alive = not p2_dead
        self.game_over = True

        if p1_dead and p2_dead:
            self.result_text = "平局！按空格重新开始"
        elif p1_dead:
            self.result_text = "玩家2胜利！按空格重新开始"
        else:
            self.result_text = "玩家1胜利！按空格重新开始"

    def is_dead(self, snake, other_snake):
        head_x, head_y = snake.head
        if head_x < 0 or head_x >= GRID_WIDTH or head_y < 0 or head_y >= GRID_HEIGHT:
            return True
        if snake.head in snake.body[1:]:
            return True
        if snake.head in other_snake.body:
            return True
        return False

    def draw_grid(self):
        for x in range(0, SCREEN_WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, GRAY, (x, TOP_BAR_HEIGHT), (x, SCREEN_HEIGHT))
        for y in range(TOP_BAR_HEIGHT, SCREEN_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, GRAY, (0, y), (SCREEN_WIDTH, y))

    def draw_cell(self, position, color):
        x, y = position
        rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE + TOP_BAR_HEIGHT, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, color, rect.inflate(-2, -2))

    def draw_text_center(self, text, font, color, y):
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=(SCREEN_WIDTH // 2, y))
        self.screen.blit(surface, rect)

    def draw_game(self):
        self.screen.fill(BLACK)
        self.draw_grid()

        score_text = f"玩家1: {self.player1.score}    玩家2: {self.player2.score}"
        score_surface = self.font.render(score_text, True, WHITE)
        self.screen.blit(score_surface, (20, 12))

        if self.food:
            self.draw_cell(self.food, RED)

        for cell in self.player1.body:
            self.draw_cell(cell, self.player1.color)
        for cell in self.player2.body:
            self.draw_cell(cell, self.player2.color)

        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 170))
            self.screen.blit(overlay, (0, 0))
            self.draw_text_center(self.result_text, self.big_font, WHITE, SCREEN_HEIGHT // 2)

        pygame.display.flip()

    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw_game()
            self.clock.tick(FPS)


if __name__ == "__main__":
    Game().run()
