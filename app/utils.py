import numpy as np
import json
import os
import matplotlib.pyplot as plt
import seaborn as sns

# ---- Accuracy & Comparison ----

def accuracy(pred, target):
    """Returns 1 if prediction matches target grid, else 0."""
    return int(np.array_equal(np.array(pred), np.array(target)))

def accuracy_score(predictions, targets):
    """Returns mean accuracy over multiple predictions."""
    correct = sum(accuracy(p, t) for p, t in zip(predictions, targets))
    return correct / len(targets)

# ---- Grid I/O ----

def load_task(filepath):
    """Load ARC task JSON from file."""
    with open(filepath, 'r') as f:
        return json.load(f)

def save_submission(submission, path='submission.json'):
    """Save submission dictionary to JSON."""
    with open(path, 'w') as f:
        json.dump(submission, f)
    print(f"✅ Saved submission to {path}")

# ---- Visualization ----

def visualize_grid_difference(pred, target, title="Prediction Error Map"):
    """Shows a heatmap of differences between predicted and expected grid."""
    diff = np.array(pred) != np.array(target)
    plt.figure(figsize=(4, 4))
    sns.heatmap(diff, cbar=False, cmap='Reds', linewidths=1, linecolor='gray', square=True)
    plt.title(title)
    plt.show()

def print_grid(grid, title="Grid"):
    """Pretty-print a grid with a title."""
    print(f"--- {title} ---")
    for row in grid:
        print(row)

# ---- Logging ----

def log(message):
    print(f"[LOG] {message}")
