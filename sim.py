import math
import random
from game2048 import Game2048

def generate_data(num_games=500):
    inputs = []
    targets = []

    for _ in range(num_games):
        game = Game2048()
        moves = ["left", "right", "up", "down"]
        history = []

        # Play until no moves are possible
        while any(game.canmove(dir) for dir in moves):
            board_log = [math.log2(v) if v > 0 else 0 for row in game.board for v in row]
            score_snapshot = game.score

            # Save only non-trivial states
            if any(v > 0 for v in board_log):
                inputs.append(board_log)
                targets.append(score_snapshot)

            move = random.choice(moves)
            getattr(game, f"move_{move}")()

    # Convert to tensors
    X = torch.tensor(inputs, dtype=torch.float32)
    y = torch.tensor(targets, dtype=torch.float32).unsqueeze(1)

    return X, y

import torch
import torch.nn as nn
import torch.optim as optim

# Define the neural network
class Net(nn.Module):
    def __init__(self):
        super(Net, self).__init__()
        self.model = nn.Sequential(
            nn.Linear(16, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, 1)  # Output: predicted score
        )

    def forward(self, x):
        return self.model(x)

def train():
    print("Generating data...")
    X, y = generate_data(num_games=1000)
    print(f"Data shape: X={X.shape}, y={y.shape}")

    model = Net()
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    print("Starting training...")
    for epoch in range(20):
        model.train()

        outputs = model(X)
        loss = criterion(outputs, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        print(f"Epoch {epoch+1}/20, Loss: {loss.item():.4f}")

    torch.save(model.state_dict(), "model2048.pth")
    print("Model saved as model2048.pth")

if __name__ == "__main__":
    train()
