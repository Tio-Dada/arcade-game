import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Arcade Snake")

# Clock to manage frame rate
clock = pygame.time.Clock()

# Game State
game_state = "MENU"  # States: "MENU", "PLAYING", "PAUSED", "CONTROLS", "GAME_OVER"

# Surface for transparent pause dark tint
overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

# Fonts
title_font = pygame.font.SysFont("arial", 48, bold=True)
font = pygame.font.SysFont("arial", 24)
btn_font = pygame.font.SysFont("arial", 22, bold=True)

# Colours
WHITE = (255, 255, 255)
SCORE_COLOUR = (0, 0, 0)
SNAKE_COLOUR = (30, 30, 225)
RED = (255, 0, 0)
green1 = (205, 220, 190)
green2 = (145, 170, 130)
BTN_BG = (50, 50, 60)
BTN_BORDER = (200, 200, 200)

# Pre-rendered Menu Text
title_surf = title_font.render("ARCADE SNAKE", True, WHITE)
title_rect = title_surf.get_rect(center=(WIDTH // 2, HEIGHT // 3))

# Pause Menu Buttons (centered horizontally)
resume_btn = pygame.Rect(WIDTH // 2 - 100, 200, 200, 50)
controls_btn = pygame.Rect(WIDTH // 2 - 100, 270, 200, 50)
menu_btn = pygame.Rect(WIDTH // 2 - 100, 340, 200, 50)

# Multi-line Controls Display
control_lines = [
    "CONTROLS",
    "",
    "WASD / Arrow Keys : Move Snake",
    "P : Pause / Resume Game",
    "F : Toggle Fullscreen",
    "ESC : End Current Game",
    "",
    "Press BACKSPACE to return to Menu",
    "Press ENTER to Start"
]

# Grid and Snake Settings
BLOCK_SIZE = 40
snake_head = pygame.Rect(0, 0, BLOCK_SIZE, BLOCK_SIZE)
x_change = 0
y_change = 0
snake_body = []
snake_length = 1

# Food Rectangle
food = pygame.Rect(
    random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE),
    random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE),
    BLOCK_SIZE,
    BLOCK_SIZE
)

def reset_game():
    """Helper function to reset all game variables to starting state"""
    global snake_head, snake_body, snake_length, x_change, y_change, food
    snake_head.topleft = (0, 0)
    snake_body = []
    snake_length = 1
    x_change = 0
    y_change = 0
    food.x = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
    food.y = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)


# ===================================================
# MAIN GAME LOOP
# ===================================================
running = True
while running:

    # -----------------------------------------------
    # PHASE 1: EVENT HANDLING (ALL Inputs Live Here)
    # -----------------------------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # --- KEYBOARD INPUTS ---
        if event.type == pygame.KEYDOWN:
            # Global Key shortcuts
            if event.key == pygame.K_f:
                pygame.display.toggle_fullscreen()

            # Menu State Keys
            if game_state == "MENU":
                if event.key == pygame.K_RETURN:
                    reset_game()
                    game_state = "PLAYING"
                elif event.key == pygame.K_c:
                    game_state = "CONTROLS"

            # Playing State Keys
            elif game_state == "PLAYING":
                if event.key == pygame.K_p:
                    game_state = "PAUSED"
                elif event.key in (pygame.K_LEFT, pygame.K_a) and x_change != BLOCK_SIZE:
                    x_change = -BLOCK_SIZE
                    y_change = 0
                elif event.key in (pygame.K_RIGHT, pygame.K_d) and x_change != -BLOCK_SIZE:
                    x_change = BLOCK_SIZE
                    y_change = 0
                elif event.key in (pygame.K_UP, pygame.K_w) and y_change != BLOCK_SIZE:
                    y_change = -BLOCK_SIZE
                    x_change = 0
                elif event.key in (pygame.K_DOWN, pygame.K_s) and y_change != -BLOCK_SIZE:
                    y_change = BLOCK_SIZE
                    x_change = 0
                elif event.key == pygame.K_ESCAPE:
                    game_state = "GAME_OVER"

            # Paused State Keys
            elif game_state == "PAUSED":
                if event.key == pygame.K_p:
                    game_state = "PLAYING"

            # Controls State Keys
            elif game_state == "CONTROLS":
                if event.key == pygame.K_BACKSPACE:
                    game_state = "MENU"
                elif event.key == pygame.K_RETURN:
                    reset_game()
                    game_state = "PLAYING"

            # Game Over State Keys
            elif game_state == "GAME_OVER":
                if event.key == pygame.K_RETURN:
                    reset_game()
                    game_state = "PLAYING"
                elif event.key == pygame.K_BACKSPACE:
                    game_state = "MENU"

        # --- MOUSE CLICKS (For Pause Menu Buttons) ---
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state == "PAUSED":
                if resume_btn.collidepoint(event.pos):
                    game_state = "PLAYING"
                elif controls_btn.collidepoint(event.pos):
                    game_state = "CONTROLS"
                elif menu_btn.collidepoint(event.pos):
                    reset_game()
                    game_state = "MENU"

    # -----------------------------------------------
    # PHASE 2: STATE UPDATES (Physics & Movement ONLY)
    # -----------------------------------------------
    if game_state == "PLAYING":
        # Move head
        snake_head.x += x_change
        snake_head.y += y_change

        # Record segment position (only record if moving)
        if x_change != 0 or y_change != 0:
            snake_body.append(snake_head.copy())
            if len(snake_body) > snake_length:
                snake_body.pop(0)

        # Check food collision
        if snake_head.colliderect(food):
            food.x = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
            food.y = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)
            snake_length += 1

        # Check self collision (only if moving)
        if x_change != 0 or y_change != 0:
            for segment in snake_body[:-1]:
                if snake_head.colliderect(segment):
                    game_state = "GAME_OVER"

        # Check wall collision
        if (snake_head.x < 0 or snake_head.x >= WIDTH or
            snake_head.y < 0 or snake_head.y >= HEIGHT):
            game_state = "GAME_OVER"

    # -----------------------------------------------
    # PHASE 3: DRAWING (Rendering to Screen)
    # -----------------------------------------------
    if game_state == "MENU":
        screen.fill((0, 0, 0))
        screen.blit(title_surf, title_rect)

        start_surf = font.render("Press ENTER to Start", True, WHITE)
        start_rect = start_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(start_surf, start_rect)

        ctrl_hint_surf = font.render("Press C for Controls", True, (180, 180, 180))
        ctrl_hint_rect = ctrl_hint_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
        screen.blit(ctrl_hint_surf, ctrl_hint_rect)

    elif game_state == "CONTROLS":
        screen.fill((0, 0, 0))
        for i, line in enumerate(control_lines):
            line_surf = font.render(line, True, WHITE)
            line_rect = line_surf.get_rect(center=(WIDTH // 2, 100 + (i * 35)))
            screen.blit(line_surf, line_rect)

    elif game_state in ("PLAYING", "PAUSED"):
        # 1. Draw Checkerboard Background
        for row in range(HEIGHT // BLOCK_SIZE):
            for col in range(WIDTH // BLOCK_SIZE):
                colour = green1 if (row + col) % 2 == 0 else green2
                pygame.draw.rect(screen, colour, (col * BLOCK_SIZE, row * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

        # 2. Draw Food (Circle inside grid cell)
        pygame.draw.circle(screen, RED, food.center, BLOCK_SIZE // 2)

        # 3. Draw Snake Body & Head
        for segment in snake_body:
            pygame.draw.rect(screen, SNAKE_COLOUR, segment)
        pygame.draw.rect(screen, SNAKE_COLOUR, snake_head)

        # 4. Draw Score
        score_surface = font.render(f"Score: {snake_length - 1}", True, SCORE_COLOUR)
        screen.blit(score_surface, (WIDTH - score_surface.get_width() - 10, HEIGHT - score_surface.get_height() - 10))

        # 5. Draw Pause Overlay if state is PAUSED
        if game_state == "PAUSED":
            # Translucent dark curtain
            overlay.fill((0, 0, 0, 170))
            screen.blit(overlay, (0, 0))

            # Header
            pause_title = title_font.render("PAUSED", True, WHITE)
            pause_rect = pause_title.get_rect(center=(WIDTH // 2, 120))
            screen.blit(pause_title, pause_rect)

            # Buttons list: (rect, label_text)
            buttons = [
                (resume_btn, "Resume"),
                (controls_btn, "Controls"),
                (menu_btn, "Main Menu")
            ]

            for btn, label in buttons:
                # Draw button background and border
                pygame.draw.rect(screen, BTN_BG, btn, border_radius=10)
                pygame.draw.rect(screen, BTN_BORDER, btn, width=2, border_radius=10)

                # Draw centered button label
                btn_text = btn_font.render(label, True, WHITE)
                btn_rect = btn_text.get_rect(center=btn.center)
                screen.blit(btn_text, btn_rect)

    elif game_state == "GAME_OVER":
        screen.fill((0, 0, 0))
        game_over_surf = font.render("Game Over!", True, RED)
        game_over_rect = game_over_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        screen.blit(game_over_surf, game_over_rect)

        sub_surf = font.render("Press ENTER to Restart or BACKSPACE for Menu", True, WHITE)
        sub_rect = sub_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20))
        screen.blit(sub_surf, sub_rect)

    # -----------------------------------------------
    # ALWAYS UPDATE DISPLAY & TICK ONCE PER FRAME
    # -----------------------------------------------
    pygame.display.flip()
    clock.tick(10)

pygame.quit()
sys.exit()