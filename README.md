# 2048 AI

An AI that plays the game 2048 by itself. It looks a few moves ahead with **expectimax search** and judges each board by combining a small **PyTorch neural network** with hand-written heuristics.

## How it works

- **Game** (`game2048.py`): a 4×4 2048 implementation in plain Python, with moves, merging, scoring and random tile spawns.
- **Search** (`main.py`): at every turn the AI tries each possible move and simulates what could happen next, 3 levels deep:
  - on the player's turn it picks the move with the highest value (max),
  - on the game's turn it averages over every empty cell where a new tile could appear, as a 2 (90%) or a 4 (10%) (expectation).
- **Board evaluation**: each board gets one score, a weighted blend of:
  - the neural network's predicted score,
  - **smoothness**: neighbouring tiles have similar values,
  - **monotonicity**: tiles increase or decrease steadily along rows and columns,
  - **empty tiles**: more free space is better,
  - **corner bonus**: the largest tile sits in a corner.
- **Neural network** (`sim.py`): a small fully connected network (16 → 128 → 64 → 1). It takes the board as log2 tile values and predicts the game score. It was trained on board states from 1,000 random games.

## Requirements

- Python 3
- PyTorch

```bash
pip install torch
```

## Usage

Run the commands from the project folder, because the model file is loaded from the current directory.

Watch the AI play a game:

```bash
python main.py
```

Each move and the board after it are printed to the terminal until no moves are left.

Retrain the network (this overwrites `model2048.pth`):

```bash
python sim.py
```

## Project structure

```
game2048.py     2048 game logic
main.py         expectimax AI and board evaluation
sim.py          training data generation and neural network training
model2048.pth   trained model weights
```
