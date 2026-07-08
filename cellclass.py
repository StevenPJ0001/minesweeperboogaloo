
class Cell:
    def __init__(self) -> None:
        self.is_mine = False
        self.adjacent_mines = 0
        self.revealed = False
        self.flagged = False
