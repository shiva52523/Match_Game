# # import pygame
# # import random

# # # Initialize Pygame
# # pygame.init()

# # # Game Constants
# # WIDTH, HEIGHT = 600, 600
# # ROWS, COLS = 8, 8
# # TILE_SIZE = WIDTH // COLS

# # # Colors
# # CANDY_COLORS = [
# #     (255, 0, 0),     # Red
# #     (0, 255, 0),     # Green
# #     (0, 0, 255),     # Blue
# #     (255, 255, 0),   # Yellow
# #     (255, 165, 0),   # Orange
# #     (128, 0, 128),   # Purple
# # ]

# # WHITE = (255, 255, 255)
# # BLACK = (0, 0, 0)
# # HIGHLIGHT = (255, 255, 255)

# # # Set up display
# # screen = pygame.display.set_mode((WIDTH, HEIGHT))
# # pygame.display.set_caption("Candy Crush Match-3")

# # font = pygame.font.SysFont(None, 36)

# # # Generate random grid
# # def generate_grid():
# #     grid = []
# #     for row in range(ROWS):
# #         grid_row = []
# #         for col in range(COLS):
# #             color = random.choice(CANDY_COLORS)
# #             grid_row.append(color)
# #         grid.append(grid_row)
# #     return grid

# # # Draw grid and score
# # def draw_grid(grid, selected=None, score=0):
# #     screen.fill(WHITE)
# #     for row in range(ROWS):
# #         for col in range(COLS):
# #             color = grid[row][col]
# #             rect = pygame.Rect(col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE)
# #             if color:
# #                 pygame.draw.rect(screen, color, rect)
# #             pygame.draw.rect(screen, BLACK, rect, 2)
# #             if selected == (row, col):
# #                 pygame.draw.rect(screen, HIGHLIGHT, rect, 4)
# #     score_text = font.render(f"Score: {score}", True, BLACK)
# #     screen.blit(score_text, (10, 10))

# # # Convert mouse position to grid coordinates
# # def get_grid_pos(pos):
# #     x, y = pos
# #     row = y // TILE_SIZE
# #     col = x // TILE_SIZE
# #     return (row, col)

# # # Swap two tiles
# # def swap(grid, pos1, pos2):
# #     r1, c1 = pos1
# #     r2, c2 = pos2
# #     if 0 <= r1 < ROWS and 0 <= c1 < COLS and 0 <= r2 < ROWS and 0 <= c2 < COLS:
# #         grid[r1][c1], grid[r2][c2] = grid[r2][c2], grid[r1][c1]

# # # Match-3 detection
# # def find_matches(grid):
# #     matched = [[False] * COLS for _ in range(ROWS)]

# #     # Horizontal check
# #     for row in range(ROWS):
# #         for col in range(COLS - 2):
# #             if grid[row][col] and grid[row][col] == grid[row][col + 1] == grid[row][col + 2]:
# #                 matched[row][col] = matched[row][col + 1] = matched[row][col + 2] = True

# #     # Vertical check
# #     for col in range(COLS):
# #         for row in range(ROWS - 2):
# #             if grid[row][col] and grid[row][col] == grid[row + 1][col] == grid[row + 2][col]:
# #                 matched[row][col] = matched[row + 1][col] = matched[row + 2][col] = True

# #     return matched

# # # Remove matched tiles and return score
# # def remove_matches(grid, matched):
# #     score = 0
# #     for row in range(ROWS):
# #         for col in range(COLS):
# #             if matched[row][col]:
# #                 grid[row][col] = None
# #                 score += 10
# #     return score

# # # Apply gravity
# # def apply_gravity(grid):
# #     for col in range(COLS):
# #         stack = []
# #         for row in range(ROWS - 1, -1, -1):
# #             if grid[row][col]:
# #                 stack.append(grid[row][col])
# #         for row in range(ROWS - 1, -1, -1):
# #             if stack:
# #                 grid[row][col] = stack.pop(0)
# #             else:
# #                 grid[row][col] = None

# # # Refill empty tiles
# # def refill_grid(grid):
# #     for row in range(ROWS):
# #         for col in range(COLS):
# #             if grid[row][col] is None:
# #                 grid[row][col] = random.choice(CANDY_COLORS)

# # # Main game loop
# # def main():
# #     clock = pygame.time.Clock()
# #     grid = generate_grid()
# #     selected = None
# #     score = 0

# #     running = True
# #     while running:
# #         clock.tick(60)

# #         for event in pygame.event.get():
# #             if event.type == pygame.QUIT:
# #                 running = False

# #             elif event.type == pygame.MOUSEBUTTONDOWN:
# #                 pos = pygame.mouse.get_pos()
# #                 row, col = get_grid_pos(pos)

# #                 if selected:
# #                     if abs(selected[0] - row) + abs(selected[1] - col) == 1:
# #                         swap(grid, selected, (row, col))
# #                         matched = find_matches(grid)
# #                         if any(True in r for r in matched):
# #                             while True:
# #                                 matched = find_matches(grid)
# #                                 if not any(True in r for r in matched):
# #                                     break
# #                                 score += remove_matches(grid, matched)
# #                                 apply_gravity(grid)
# #                                 refill_grid(grid)
# #                         else:
# #                             swap(grid, selected, (row, col))  # No match, undo swap
# #                         selected = None
# #                     else:
# #                         selected = (row, col)
# #                 else:
# #                     selected = (row, col)

# #         draw_grid(grid, selected, score)
# #         pygame.display.flip()

# #     pygame.quit()

# # if __name__ == "__main__":
# #     main()




# # /////////////////////////////////////////////////////////////////////////


# import pygame
# import random

# # Initialize Pygame
# pygame.init()

# # Game Constants
# WIDTH, HEIGHT = 600, 600
# ROWS, COLS = 8, 8
# TILE_SIZE = WIDTH // COLS

# # Colors
# CANDY_COLORS = [
#     (255, 0, 0),     # Red
#     (0, 255, 0),     # Green
#     (0, 0, 255),     # Blue
#     (255, 255, 0),   # Yellow
#     (255, 165, 0),   # Orange
#     (128, 0, 128),   # Purple
# ]

# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)
# HIGHLIGHT = (255, 255, 255)

# # Setup
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Candy Crush Match-3")
# font = pygame.font.SysFont(None, 36)

# # Generate random grid
# def generate_grid():
#     return [[random.choice(CANDY_COLORS) for _ in range(COLS)] for _ in range(ROWS)]

# # Draw grid, score, moves
# def draw_grid(grid, selected=None, score=0, moves_left=0, game_over=False):
#     screen.fill(WHITE)
#     for row in range(ROWS):
#         for col in range(COLS):
#             color = grid[row][col]
#             rect = pygame.Rect(col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE)
#             if color:
#                 pygame.draw.rect(screen, color, rect)
#             pygame.draw.rect(screen, BLACK, rect, 2)
#             if selected == (row, col):
#                 pygame.draw.rect(screen, HIGHLIGHT, rect, 4)

#     score_text = font.render(f"Score: {score}", True, BLACK)
#     screen.blit(score_text, (10, 10))

#     moves_text = font.render(f"Moves Left: {moves_left}", True, BLACK)
#     screen.blit(moves_text, (400, 10))

#     if game_over:
#         over_text = font.render("Game Over! 🎮", True, (200, 0, 0))
#         screen.blit(over_text, (200, HEIGHT // 2 - 20))

# # Convert mouse pos to grid cell
# def get_grid_pos(pos):
#     x, y = pos
#     return y // TILE_SIZE, x // TILE_SIZE

# # Swap candies
# def swap(grid, pos1, pos2):
#     r1, c1 = pos1
#     r2, c2 = pos2
#     if 0 <= r1 < ROWS and 0 <= c1 < COLS and 0 <= r2 < ROWS and 0 <= c2 < COLS:
#         grid[r1][c1], grid[r2][c2] = grid[r2][c2], grid[r1][c1]

# # Detect matches
# def find_matches(grid):
#     matched = [[False] * COLS for _ in range(ROWS)]

#     # Horizontal
#     for row in range(ROWS):
#         for col in range(COLS - 2):
#             if grid[row][col] and grid[row][col] == grid[row][col+1] == grid[row][col+2]:
#                 matched[row][col] = matched[row][col+1] = matched[row][col+2] = True

#     # Vertical
#     for col in range(COLS):
#         for row in range(ROWS - 2):
#             if grid[row][col] and grid[row][col] == grid[row+1][col] == grid[row+2][col]:
#                 matched[row][col] = matched[row+1][col] = matched[row+2][col] = True

#     return matched

# # Remove matched tiles & return score
# def remove_matches(grid, matched):
#     score = 0
#     for row in range(ROWS):
#         for col in range(COLS):
#             if matched[row][col]:
#                 grid[row][col] = None
#                 score += 10
#     return score

# # Gravity (fall down)
# def apply_gravity(grid):
#     for col in range(COLS):
#         stack = [grid[row][col] for row in range(ROWS) if grid[row][col]]
#         for row in range(ROWS - 1, -1, -1):
#             if stack:
#                 grid[row][col] = stack.pop()
#             else:
#                 grid[row][col] = None

# # Refill grid with new candies
# def refill_grid(grid):
#     for row in range(ROWS):
#         for col in range(COLS):
#             if grid[row][col] is None:
#                 grid[row][col] = random.choice(CANDY_COLORS)

# # MAIN LOOP
# def main():
#     clock = pygame.time.Clock()
#     grid = generate_grid()
#     selected = None
#     score = 0
#     moves_left = 20
#     game_over = False

#     running = True
#     while running:
#         clock.tick(60)

#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 running = False

#             elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
#                 pos = pygame.mouse.get_pos()
#                 row, col = get_grid_pos(pos)

#                 if selected:
#                     if abs(selected[0] - row) + abs(selected[1] - col) == 1:
#                         swap(grid, selected, (row, col))
#                         matched = find_matches(grid)
#                         if any(True in r for r in matched):
#                             moves_left -= 1
#                             while True:
#                                 matched = find_matches(grid)
#                                 if not any(True in r for r in matched):
#                                     break
#                                 score += remove_matches(grid, matched)
#                                 apply_gravity(grid)
#                                 refill_grid(grid)
#                         else:
#                             swap(grid, selected, (row, col))  # Undo if no match
#                         selected = None
#                     else:
#                         selected = (row, col)
#                 else:
#                     selected = (row, col)

#         if moves_left == 0 and not game_over:
#             game_over = True

#         draw_grid(grid, selected, score, moves_left, game_over)
#         pygame.display.flip()

#     pygame.quit()

# if __name__ == "__main__":
#     main()






# //////////////////////////////////////////////////////////////////////////



import pygame
import random
import os

pygame.init()

# Constants
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 8, 8
TILE_SIZE = WIDTH // COLS
CANDY_TYPES = 5
MOVES_ALLOWED = 20

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
HIGHLIGHT = (255, 0, 0)
COLORS = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 105, 180)]

# Screen & Fonts
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Candy Crush Clone")
font = pygame.font.SysFont(None, 36)

# Load Sounds
match_sound = pygame.mixer.Sound("match.wav")

# High Score
def load_high_score():
    if os.path.exists("highscore.txt"):
        with open("highscore.txt", "r") as f:
            return int(f.read())
    return 0

def save_high_score(score):
    with open("highscore.txt", "w") as f:
        f.write(str(score))

# Grid Functions
def generate_grid():
    return [[random.randint(0, CANDY_TYPES - 1) for _ in range(COLS)] for _ in range(ROWS)]

def get_grid_pos(pos):
    x, y = pos
    return y // TILE_SIZE, x // TILE_SIZE

def draw_grid(grid, selected=None, score=0, moves_left=0, game_over=False, high_score=0):
    screen.fill(WHITE)
    for row in range(ROWS):
        for col in range(COLS):
            color = COLORS[grid[row][col]]
            rect = pygame.Rect(col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, BLACK, rect, 2)
            if selected == (row, col):
                pygame.draw.rect(screen, HIGHLIGHT, rect, 4)

    screen.blit(font.render(f"Score: {score}", True, BLACK), (10, 10))
    screen.blit(font.render(f"Moves Left: {moves_left}", True, BLACK), (400, 10))
    screen.blit(font.render(f"High Score: {high_score}", True, BLACK), (200, 10))

    if game_over:
        screen.blit(font.render("GAME OVER!", True, (200, 0, 0)), (220, HEIGHT // 2 - 20))

def swap(grid, pos1, pos2):
    (r1, c1), (r2, c2) = pos1, pos2
    grid[r1][c1], grid[r2][c2] = grid[r2][c2], grid[r1][c1]

def find_matches(grid):
    matched = [[False] * COLS for _ in range(ROWS)]

    # Horizontal
    for r in range(ROWS):
        for c in range(COLS - 2):
            if grid[r][c] == grid[r][c+1] == grid[r][c+2]:
                matched[r][c] = matched[r][c+1] = matched[r][c+2] = True

    # Vertical
    for c in range(COLS):
        for r in range(ROWS - 2):
            if grid[r][c] == grid[r+1][c] == grid[r+2][c]:
                matched[r][c] = matched[r+1][c] = matched[r+2][c] = True

    return matched

def remove_matches(grid, matched):
    points = 0
    for r in range(ROWS):
        for c in range(COLS):
            if matched[r][c]:
                grid[r][c] = None
                points += 10
    if points > 0:
        match_sound.play()
    return points

def apply_gravity(grid):
    for c in range(COLS):
        empty = [r for r in range(ROWS-1, -1, -1) if grid[r][c] is None]
        for r in empty:
            for move_r in range(r, 0, -1):
                grid[move_r][c] = grid[move_r-1][c]
            grid[0][c] = random.randint(0, CANDY_TYPES - 1)

def refill_grid(grid):
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] is None:
                grid[r][c] = random.randint(0, CANDY_TYPES - 1)

def get_hint(grid):
    # Return a possible match (brute force)
    for r in range(ROWS):
        for c in range(COLS - 1):
            swap(grid, (r, c), (r, c+1))
            if any(True in row for row in find_matches(grid)):
                swap(grid, (r, c), (r, c+1))
                return (r, c), (r, c+1)
            swap(grid, (r, c), (r, c+1))
    return None

# Main Game
def main():
    clock = pygame.time.Clock()
    grid = generate_grid()
    selected = None
    score = 0
    moves_left = MOVES_ALLOWED
    game_over = False
    high_score = load_high_score()

    running = True
    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                pos = pygame.mouse.get_pos()
                row, col = get_grid_pos(pos)

                if selected:
                    if abs(selected[0] - row) + abs(selected[1] - col) == 1:
                        swap(grid, selected, (row, col))
                        matched = find_matches(grid)
                        if any(True in row for row in matched):
                            moves_left -= 1
                            while True:
                                matched = find_matches(grid)
                                if not any(True in row for row in matched):
                                    break
                                score += remove_matches(grid, matched)
                                apply_gravity(grid)
                                refill_grid(grid)
                        else:
                            swap(grid, selected, (row, col))
                        selected = None
                    else:
                        selected = (row, col)
                else:
                    selected = (row, col)

        if moves_left == 0 and not game_over:
            game_over = True
            if score > high_score:
                save_high_score(score)
                high_score = score

        draw_grid(grid, selected, score, moves_left, game_over, high_score)
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
