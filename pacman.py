import pygame
import random
from collections import deque
import os

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 600, 600
GRID_SIZE = 30

ROWS, COLS = HEIGHT // GRID_SIZE, WIDTH // GRID_SIZE

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
LIGHT_BLUE = (0, 150, 255)

WALL = 1
PELLET = 2
GHOST = 3
PACMAN = 4
POWER_PELLET = 5

# Optional sounds (add files in a 'sounds' folder)
try:
    CHOMP_SOUND = pygame.mixer.Sound("sounds/chomp.wav")
    POWER_SOUND = pygame.mixer.Sound("sounds/power.wav")
    DEATH_SOUND = pygame.mixer.Sound("sounds/death.wav")
    WIN_SOUND = pygame.mixer.Sound("sounds/win.wav")
    GHOST_EAT_SOUND = pygame.mixer.Sound("sounds/ghost.wav")
except:
    CHOMP_SOUND = POWER_SOUND = DEATH_SOUND = WIN_SOUND = GHOST_EAT_SOUND = None

level1 = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 4, 2, 2, 2, 2, 2, 2, 2, 5, 0, 2, 2, 2, 2, 2, 2, 5, 2, 1],
    [1, 2, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 2, 1],
    [1, 2, 1, 3, 1, 2, 1, 3, 2, 2, 2, 2, 1, 3, 1, 2, 1, 3, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 5, 2, 2, 2, 2, 2, 2, 2, 5, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 0, 1, 0, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 5, 2, 2, 2, 2, 2, 2, 2, 5, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

level2 = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 4, 2, 2, 2, 2, 2, 2, 5, 2, 0, 2, 5, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 0, 1, 2, 1, 0, 1, 0, 1, 2, 1, 0, 1, 1, 2, 1],
    [1, 2, 1, 3, 1, 2, 1, 3, 2, 2, 2, 2, 1, 3, 1, 2, 1, 3, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 5, 2, 2, 2, 2, 2, 2, 2, 5, 2, 2, 2, 2, 2, 2, 2, 5, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 0, 1, 0, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 5, 2, 2, 2, 2, 2, 2, 2, 5, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

# Simple third level variation
level3 = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 4, 2, 2, 5, 2, 2, 2, 2, 0, 2, 2, 2, 2, 5, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 0, 1, 2, 1, 0, 1, 0, 1, 2, 1, 0, 1, 1, 2, 1],
    [1, 2, 1, 3, 1, 2, 1, 3, 2, 2, 2, 2, 1, 3, 1, 2, 1, 3, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 5, 2, 2, 2, 2, 2, 2, 2, 5, 2, 2, 2, 2, 2, 2, 2, 5, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 0, 1, 0, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 5, 2, 2, 2, 2, 2, 2, 2, 5, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

LEVELS = [level1, level2, level3]
current_level = 0

maze = []
pellet_positions = []
power_pellet_positions = []
pacman_pos = [0, 0]
ghost_positions = []
ghost_spawn_positions = []
ghost_types = []
pacman_direction = (0, 0)

score = 0
lives = 3

HIGHSCORE_FILE = "highscore.txt"
if os.path.exists(HIGHSCORE_FILE):
    try:
        highscore = int(open(HIGHSCORE_FILE).read().strip())
    except:
        highscore = 0
else:
    highscore = 0

mode = "scatter"
mode_end_time = pygame.time.get_ticks() + 7000
frightened = False
frightened_end_time = 0

pacman_anim_open = True
paused = False
ghost_anim_toggle = False

def display_message(screen, message, color=WHITE, delay=2000):
    font = pygame.font.Font(None, 50)
    text = font.render(message, True, color)
    rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(text, rect)
    pygame.display.flip()
    pygame.time.delay(delay)

def main_menu(screen):
    font_big = pygame.font.Font(None, 80)
    font_small = pygame.font.Font(None, 40)

    while True:
        screen.fill(BLACK)

        title = font_big.render("PAC-MAN", True, YELLOW)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 120))

        start = font_small.render("1 - Start Game", True, WHITE)
        quit_text = font_small.render("2 - Quit", True, WHITE)

        screen.blit(start, (WIDTH//2 - start.get_width()//2, 260))
        screen.blit(quit_text, (WIDTH//2 - quit_text.get_width()//2, 310))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return
                if event.key == pygame.K_2:
                    pygame.quit()
                    exit()

def start_screen(screen):
    font_big = pygame.font.Font(None, 80)
    font_small = pygame.font.Font(None, 40)

    while True:
        screen.fill(BLACK)

        title = font_big.render("Select Difficulty", True, YELLOW)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 120))

        easy = font_small.render("1 - Easy", True, WHITE)
        normal = font_small.render("2 - Normal", True, WHITE)
        hard = font_small.render("3 - Hard", True, WHITE)

        screen.blit(easy, (WIDTH//2 - easy.get_width()//2, 260))
        screen.blit(normal, (WIDTH//2 - normal.get_width()//2, 310))
        screen.blit(hard, (WIDTH//2 - hard.get_width()//2, 360))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return "easy"
                if event.key == pygame.K_2:
                    return "normal"
                if event.key == pygame.K_3:
                    return "hard"

def get_speed(level):
    if level == "easy":
        return 4
    if level == "normal":
        return 6
    if level == "hard":
        return 8

def get_positions_from_maze():
    pac = None
    ghosts = []
    for r, row in enumerate(maze):
        for c, cell in enumerate(row):
            if cell == PACMAN:
                pac = [r, c]
            elif cell == GHOST:
                ghosts.append([r, c])
    return pac, ghosts

def load_level(level_index):
    global maze, pellet_positions, power_pellet_positions
    global pacman_pos, ghost_positions, ghost_spawn_positions, ghost_types
    global mode, mode_end_time, frightened, frightened_end_time
    global pacman_direction

    maze = [row[:] for row in LEVELS[level_index]]

    pellet_positions = [(r, c) for r, row in enumerate(maze) for c, cell in enumerate(row) if cell == PELLET]
    power_pellet_positions = [(r, c) for r, row in enumerate(maze) for c, cell in enumerate(row) if cell == POWER_PELLET]

    pacman_pos, ghost_positions = get_positions_from_maze()
    ghost_spawn_positions = [g[:] for g in ghost_positions]

    ghost_types.clear()
    base_types = ["blinky", "pinky", "inky", "clyde"]
    for i in range(len(ghost_positions)):
        ghost_types.append(base_types[i % len(base_types)])

    pacman_direction = (0, 0)
    frightened = False
    frightened_end_time = 0
    mode = "scatter"
    mode_end_time = pygame.time.get_ticks() + 7000

def save_highscore():
    global highscore
    if score > highscore:
        highscore = score
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(highscore))

def bfs_next_step(start, goal):
    if start == goal:
        return None

    queue = deque([start])
    visited = {tuple(start): None}

    while queue:
        r, c = queue.popleft()
        if [r, c] == goal:
            break

        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS:
                if maze[nr][nc] != WALL and (nr, nc) not in visited:
                    visited[(nr, nc)] = (r, c)
                    queue.append([nr, nc])

    if tuple(goal) not in visited:
        return None

    path = []
    cur = tuple(goal)
    while cur is not None:
        path.append(cur)
        cur = visited[cur]
    path.reverse()

    return list(path[1]) if len(path) > 1 else None

def reset_pacman():
    global pacman_pos
    r, c = pacman_pos
    maze[r][c] = 0
    pacman_pos = [1, 1]
    maze[1][1] = PACMAN

def reset_ghost(i):
    ghost_positions[i] = ghost_spawn_positions[i][:]

def game_over_screen(screen):
    if DEATH_SOUND:
        DEATH_SOUND.play()
    display_message(screen, "Game Over!", RED, delay=2500)

def win_screen(screen):
    if WIN_SOUND:
        WIN_SOUND.play()
    display_message(screen, "You Win!", YELLOW, delay=2500)

def check_collision(screen):
    global lives, score, frightened

    for i, ghost in enumerate(ghost_positions):
        if pacman_pos == ghost:
            if frightened:
                score += 10
                if GHOST_EAT_SOUND:
                    GHOST_EAT_SOUND.play()
                reset_ghost(i)
            else:
                lives -= 1
                if lives == 0:
                    save_highscore()
                    game_over_screen(screen)
                    pygame.quit()
                    exit()
                else:
                    display_message(screen, "You lost a life!", RED)
                    reset_pacman()

def draw_maze(screen):
    global ghost_anim_toggle

    for r, row in enumerate(maze):
        for c, cell in enumerate(row):
            if cell == WALL:
                pygame.draw.rect(screen, BLUE, (c * GRID_SIZE, r * GRID_SIZE, GRID_SIZE, GRID_SIZE))

    for r, c in pellet_positions:
        pygame.draw.circle(screen, WHITE, (c * GRID_SIZE + 15, r * GRID_SIZE + 15), 4)

    for r, c in power_pellet_positions:
        pygame.draw.circle(screen, WHITE, (c * GRID_SIZE + 15, r * GRID_SIZE + 15), 8)

    for i, (r, c) in enumerate(ghost_positions):
        if frightened:
            color = LIGHT_BLUE
        else:
            color = RED if ghost_anim_toggle else (255, 100, 100)
        pygame.draw.circle(screen, color, (c * GRID_SIZE + 15, r * GRID_SIZE + 15), 12)

    r, c = pacman_pos
    center = (c * GRID_SIZE + 15, r * GRID_SIZE + 15)
    radius = 12

    if pacman_anim_open:
        pygame.draw.circle(screen, YELLOW, center, radius)
    else:
        pygame.draw.circle(screen, YELLOW, center, radius)
        pygame.draw.polygon(screen, BLACK, [
            center,
            (center[0] + radius, center[1] - 6),
            (center[0] + radius, center[1] + 6)
        ])

def get_ghost_target(i):
    global pacman_pos, pacman_direction, mode, frightened

    pr, pc = pacman_pos
    gr, gc = ghost_positions[i]
    gtype = ghost_types[i]

    scatter_targets = {
        "blinky": [1, COLS - 2],
        "pinky": [1, 1],
        "inky": [ROWS - 2, COLS - 2],
        "clyde": [ROWS - 2, 1],
    }

    if frightened:
        return [random.randint(1, ROWS - 2), random.randint(1, COLS - 2)]

    if mode == "scatter":
        return scatter_targets.get(gtype, [pr, pc])

    dr, dc = pacman_direction

    if gtype == "blinky":
        return [pr, pc]

    if gtype == "pinky":
        tr, tc = pr + 4 * dr, pc + 4 * dc
        tr = max(1, min(ROWS - 2, tr))
        tc = max(1, min(COLS - 2, tc))
        return [tr, tc]

    if gtype == "inky":
        br, bc = ghost_positions[0]
        tr, tc = (pr + br) // 2, (pc + bc) // 2
        tr = max(1, min(ROWS - 2, tr))
        tc = max(1, min(COLS - 2, tc))
        return [tr, tc]

    if gtype == "clyde":
        dist = abs(gr - pr) + abs(gc - pc)
        if dist > 8:
            return [pr, pc]
        else:
            return scatter_targets["clyde"]

    return [pr, pc]

def move_pacman(direction, screen):
    global pacman_pos, score, frightened, frightened_end_time, pacman_anim_open, pacman_direction

    r, c = pacman_pos
    nr, nc = r, c

    if direction == "UP":
        nr -= 1
        pacman_direction = (-1, 0)
    elif direction == "DOWN":
        nr += 1
        pacman_direction = (1, 0)
    elif direction == "LEFT":
        nc -= 1
        pacman_direction = (0, -1)
    elif direction == "RIGHT":
        nc += 1
        pacman_direction = (0, 1)

    if 0 <= nr < ROWS and 0 <= nc < COLS and maze[nr][nc] != WALL:

        if (nr, nc) in pellet_positions:
            pellet_positions.remove((nr, nc))
            score += 1
            if CHOMP_SOUND:
                CHOMP_SOUND.play()

        if (nr, nc) in power_pellet_positions:
            power_pellet_positions.remove((nr, nc))
            score += 5
            frightened = True
            frightened_end_time = pygame.time.get_ticks() + 6000
            if POWER_SOUND:
                POWER_SOUND.play()

        maze[r][c] = 0
        maze[nr][nc] = PACMAN
        pacman_pos = [nr, nc]

        pacman_anim_open = not pacman_anim_open
        pygame.time.delay(40)

    check_collision(screen)

def move_ghosts(screen, tick, start_delay):
    global ghost_anim_toggle

    if pygame.time.get_ticks() < start_delay:
        return

    ghost_anim_toggle = not ghost_anim_toggle
    pygame.time.delay(20)

    for i, (r, c) in enumerate(ghost_positions):

        if frightened and tick % 2 != 0:
            continue

        target = get_ghost_target(i)
        next_step = bfs_next_step([r, c], target)

        if next_step:
            ghost_positions[i] = next_step
        else:
            dirs = [(0,1),(0,-1),(1,0),(-1,0)]
            random.shuffle(dirs)
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and maze[nr][nc] != WALL:
                    ghost_positions[i] = [nr, nc]
                    break

    check_collision(screen)

def main():
    global frightened, mode, mode_end_time, current_level, paused

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pac-Man – Multi-Level, Ghost AI")
    clock = pygame.time.Clock()

    main_menu(screen)
    level_choice = start_screen(screen)
    game_speed = get_speed(level_choice)

    load_level(current_level)
    start_delay = pygame.time.get_ticks() + 1500

    tick = 0
    running = True

    while running:
        tick += 1
        screen.fill(BLACK)

        now = pygame.time.get_ticks()
        if now > mode_end_time and not frightened:
            if mode == "scatter":
                mode = "chase"
                mode_end_time = now + 20000
            else:
                mode = "scatter"
                mode_end_time = now + 7000

        if frightened and now > frightened_end_time:
            frightened = False

        draw_maze(screen)

        font = pygame.font.Font(None, 32)
        screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
        screen.blit(font.render(f"Lives: {lives}", True, WHITE), (WIDTH - 120, 10))
        screen.blit(font.render(f"High Score: {highscore}", True, WHITE), (WIDTH // 2 - 80, 10))
        screen.blit(font.render(f"Level: {current_level + 1}", True, WHITE), (10, 40))
        screen.blit(font.render("P = Pause", True, WHITE), (WIDTH - 140, 40))

        if paused:
            pause_font = pygame.font.Font(None, 80)
            text = pause_font.render("PAUSED", True, YELLOW)
            rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(text, rect)
            pygame.display.flip()
        else:
            if now < start_delay:
                ready_font = pygame.font.Font(None, 60)
                text = ready_font.render("READY!", True, YELLOW)
                rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
                screen.blit(text, rect)
                pygame.display.flip()
            else:
                move_ghosts(screen, tick, start_delay)
                pygame.display.flip()

        if not pellet_positions and not power_pellet_positions and not paused:
            current_level += 1
            if current_level >= len(LEVELS):
                save_highscore()
                win_screen(screen)
                pygame.quit()
                return
            else:
                display_message(screen, "Next Level!", YELLOW)
                load_level(current_level)
                start_delay = pygame.time.get_ticks() + 1500

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_highscore()
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    paused = not paused
                elif not paused:
                    if event.key == pygame.K_UP:
                        move_pacman("UP", screen)
                    elif event.key == pygame.K_DOWN:
                        move_pacman("DOWN", screen)
                    elif event.key == pygame.K_LEFT:
                        move_pacman("LEFT", screen)
                    elif event.key == pygame.K_RIGHT:
                        move_pacman("RIGHT", screen)

        clock.tick(game_speed)

    pygame.quit()

if __name__ == "__main__":
    main()
