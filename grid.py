import random

from cellclass import Cell
from gamestate import GameState

def create_grid(rows: int,cols: int) -> list:
    return [[Cell() for c in range(cols)] for r in range(rows)]

def plant_mines(grid: list, mines: int, safe_row: int, safe_col: int) -> None:
    rows = len(grid)
    cols = len(grid[0])
    position = [
        grid[r][c]
        for r in range(rows)
        for c in range(cols)
        if not (r == safe_row and c == safe_col)
    ]
    mined_grid = random.sample(position, mines)
    for cell in mined_grid:
        cell.is_mine = True

def adjacency_count(grid: list) -> None:
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            for n in range(r - 1, r + 2):
                for m in range(c - 1, c + 2):
                    if 0 <= n < rows and 0 <= m < cols and not (n == r and m == c):
                        if grid[n][m].is_mine:
                            grid[r][c].adjacent_mines += 1

def check_win(grid: list) -> bool:
    for row in grid:
        for cell in row:
            if not cell.is_mine and not cell.revealed:
                return False
    return True

def chord_reveal(grid: list, row: int, col: int) -> None:
    cell = grid[row][col]
    if not cell.revealed or cell.adjacent_mines == 0:
        return

    rows = len(grid)
    cols = len(grid[0])
    flagged_count = 0
    neighbors = []

    for n in range(row - 1, row + 2):
        for m in range(col - 1, col + 2):
            if 0 <= n < rows and 0 <= m < cols and not (n == row and m == col):
                neighbor = grid[n][m]
                neighbors.append((n, m, neighbor))
                if neighbor.flagged:
                    flagged_count += 1

    if flagged_count == cell.adjacent_mines:
        for n, m, neighbor in neighbors:
            if not neighbor.flagged:
                flood_reveal(grid, n, m)

def resolve_reveal(grid: list, state: GameState) -> None:
    for row in grid:
        for cell in row:
            if cell.revealed and cell.is_mine:
                state.game_over = True
                state.end_state = True
                return
    if check_win(grid):
        state.won = True
        state.end_state = True
    return

def flood_reveal(grid, row, col):
    cell = grid[row][col]
    if cell.revealed or cell.flagged:
        return
    cell.revealed = True
    if cell.is_mine:
        return
    if cell.adjacent_mines > 0:
        return
    rows = len(grid)
    cols = len(grid[0])
    for n in range(row - 1, row + 2):
        for m in range(col - 1, col + 2):
            if 0 <= n < rows and 0 <= m < cols and not (n == row and m == col):
                flood_reveal(grid, n, m)