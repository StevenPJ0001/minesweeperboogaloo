import pygame
import sys

from constants import *
from grid import create_grid, plant_mines, adjacency_count, check_win, chord_reveal, resolve_reveal, flood_reveal
from gamestate import GameState

def main():
    if len(sys.argv) > 1:
        difficulty = sys.argv[1].lower()
    else:
        difficulty = "beginner"
    if difficulty not in DIFFICULTY_PRESETS:
        print(f"Unknown difficulty '{difficulty}', defaulting to beginner.")
        difficulty = "beginner"
    settings = DIFFICULTY_PRESETS[difficulty]
    rows = settings["rows"]
    cols = settings["cols"]
    mines = settings["mines"]
    screen_width = cols * CELL_SIZE
    screen_height = rows * CELL_SIZE + HEADER_HEIGHT
    print(f"Starting Minesweeper with pygame version: {pygame.version.ver}")
    print(f"Screen width: {screen_width}\nScreen height: {screen_height}")
    pygame.init()
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Minesweeper")
    clock = pygame.time.Clock()

    grid = create_grid(rows, cols)
    font = pygame.font.SysFont(None, 36)
    end_state_font = pygame.font.SysFont(None, 72)

    running = True
    state = GameState()
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if not state.end_state:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_x, mouse_y = event.pos
                    col = mouse_x // CELL_SIZE
                    row = (mouse_y - HEADER_HEIGHT) // CELL_SIZE
                    if row < 0:
                        continue
                    cell = grid[row][col]
                    if event.button == 1:
                        if state.start_ticks is None:
                            state.start_ticks = pygame.time.get_ticks()
                            plant_mines(grid, mines, row, col)
                            adjacency_count(grid)
                        flood_reveal(grid, row, col)
                        resolve_reveal(grid, state)
                        if state.game_over:
                            for r in range(rows):
                                for c in range(cols):
                                    if grid[r][c].is_mine:
                                        grid[r][c].revealed = True
                    if event.button == 3 and not cell.revealed:
                        cell.flagged = not cell.flagged
                    if event.button == 2:
                        chord_reveal(grid, row, col)
                        resolve_reveal(grid, state)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    grid = create_grid(rows, cols)
                    state.reset()
        state.update_timer()
        screen.fill((100, 100, 100))
        timer_text = font.render(f"Time: {state.elapsed_time}", True, WHITE)
        screen.blit(timer_text, (10, 10))
        for r in range(rows):
            for c in range(cols):
                cell = grid[r][c]
                x = c * CELL_SIZE
                y = r * CELL_SIZE + HEADER_HEIGHT
                rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

                if not cell.revealed:
                    if cell.flagged:
                        pygame.draw.rect(screen, RED, rect)
                    else:
                        pygame.draw.rect(screen, GREY, rect)
                else:
                    if cell.is_mine:
                        pygame.draw.line(screen, BLACK, (x, y), (x + CELL_SIZE, y + CELL_SIZE), 2)
                        pygame.draw.line(screen, BLACK, (x + CELL_SIZE, y), (x, y + CELL_SIZE), 2)
                        center = rect.center
                        pygame.draw.circle(screen, BLACK, center, CELL_SIZE // 4)
                    else:
                        if cell.adjacent_mines > 0:
                            text = font.render(str(cell.adjacent_mines), True, BLACK)
                            text_rect = text.get_rect(center=rect.center)
                            screen.blit(text, text_rect)
                pygame.draw.rect(screen, WHITE, rect, width=1)
        if state.end_state:
            if state.won:
                overlay_text = end_state_font.render("YOU WIN", True, WHITE)
            if state.game_over:
                overlay_text = end_state_font.render("GAME OVER", True, WHITE)
            text_rect = overlay_text.get_rect(center=(screen_width // 2, screen_height // 2))
            screen.blit(overlay_text, text_rect)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    
if __name__ == "__main__":
    main()
