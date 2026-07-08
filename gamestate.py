import pygame

class GameState:
    def __init__(self):
        self.game_over = False
        self.won = False
        self.end_state = False
        self.start_ticks = None
        self.elapsed_time = 0

    def reset(self):
        self.game_over = False
        self.won = False
        self.end_state = False
        self.start_ticks = None
        self.elapsed_time = 0

    def update_timer(self):
        if self.start_ticks is not None and not self.end_state:
            self.elapsed_time = (pygame.time.get_ticks() - self.start_ticks) // 1000
