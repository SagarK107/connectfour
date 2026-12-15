import math

import pygame

from constants import *
from game import Game

pygame.init()

running = True
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

BOARD_X = SCREEN_WIDTH / 4
BOARD_Y = SCREEN_HEIGHT / 10
BOARD_WIDTH = SCREEN_WIDTH / 2
BOARD_HEIGHT = SCREEN_WIDTH / 2
BOARD_PADDING_X = BOARD_WIDTH * 0.15
BOARD_PADDING_Y = BOARD_HEIGHT / 10

CIRCLE_RADIUS = BOARD_WIDTH * 0.05
BETWEEN_CIRCLE_PADDING = BOARD_WIDTH * 0.02

LEFT_CLICK = 1


def column_conversion_logic(mouse_x: int, mouse_y: int) -> int:
    """
    Maps a coordinate to a column in connect 4

    Args:
        mouse_x (int): x coordinate
        mouse_y (int): y coordinate

    Returns:
        int: Column number from 0 to 6, or -1 if coordinate does not correspond to a column.

    """
    FIRST_COLUMN_BEGIN = BOARD_X + BOARD_PADDING_X - CIRCLE_RADIUS
    LAST_COLUMN_END = BOARD_X + BOARD_WIDTH - CIRCLE_RADIUS
    print(mouse_x, mouse_y, BOARD_X, BOARD_Y, FIRST_COLUMN_BEGIN)

    if mouse_y < BOARD_Y or mouse_y > BOARD_Y + BOARD_HEIGHT:
        print("y coordinate out of bounds")
        return -1

    if mouse_x < BOARD_X or mouse_x > LAST_COLUMN_END:
        print("x coordinate out of bounds")
        return -1

    if mouse_x > FIRST_COLUMN_BEGIN and mouse_x < LAST_COLUMN_END:
        column = (mouse_x - FIRST_COLUMN_BEGIN) / (CIRCLE_RADIUS * 2)
        print(column)
        if math.floor(column) >= 0 and math.floor(column) <= CONNECT_FOUR_COLS:
            return math.floor(column)

    return -1


font = pygame.font.Font(None, 35)

coin_colours = {0: "gray", 1: "red", 2: "yellow"}

game = Game()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == LEFT_CLICK:
            mouse_x, mouse_y = event.pos
            col = column_conversion_logic(mouse_x, mouse_y)
            print(f"Column {col}")
            if col != -1:
                game.play_coin(game.turn, col)

    screen.fill("white")
    pygame.draw.rect(screen, "blue", (BOARD_X, BOARD_Y, BOARD_WIDTH, BOARD_HEIGHT))

    surface = font.render(f"Turn of player {game.turn}", True, (0, 0, 0))
    rect = surface.get_rect(center=(100, 100))
    screen.blit(surface, (100, 100))

    circle_x = BOARD_X + BOARD_PADDING_X
    circle_y = BOARD_Y + BOARD_PADDING_Y
    for row in range(CONNECT_FOUR_ROWS):
        for col in range(CONNECT_FOUR_COLS):
            coin_colour = coin_colours[game.board[row][col]]
            pygame.draw.circle(screen, coin_colour, (circle_x, circle_y), CIRCLE_RADIUS)
            circle_x += CIRCLE_RADIUS * 2 + BETWEEN_CIRCLE_PADDING
        circle_y += CIRCLE_RADIUS + BOARD_PADDING_Y
        circle_x = BOARD_X + BOARD_PADDING_X

    # click detect

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
