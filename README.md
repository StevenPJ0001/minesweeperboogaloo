# Minesweeper

This project is a classic minesweeper clone built from scratch in Python using pygame.

## Requirements

- Python 3.12.3 (developed and tested on this version)
- pygame

## Setup

1. Clone the repository:
```bash
git clone <https://github.com/StevenPJ0001/minesweeperboogaloo.git>
cd minesweeperboogaloo
```

2. Create a virtual environment and activate it:
   python3 -m venv venv
   source venv/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

4. Run the game:
   python3 main.py [difficulty]

## Usage

Run with an optional difficulty argument:

python3 main.py beginner
python3 main.py intermediate
python3 main.py expert

If no argument is given, or an invalid one is provided, the game defaults to beginner.

## Controls

- Left click to reveal a cell.
- right click to flag a cell.
- middle click to chord click a numbered cell.
- R to restart.

## Features

- Displays "YOU WIN" or "GAME OVER" overlay when the game ends.
- Difficulty presets between beginner, intermediate, and expert with input validation and case-insensitivity.
- Header space with a timer, properly offset in rendering and click detection. Timer starts after the first click.
- First-click safety that guarantees the first click is never on a mine.
- Flood-fill where clicking a 0 cell will fill in the surrounding cells and do the same for all 0 cells connected to it.
- Chord clicking where middle clicking a numbered cell will reveal the surrounding cells if there are as many flags as there are mines around the cell. Any 0 cells will also flood-fill.
