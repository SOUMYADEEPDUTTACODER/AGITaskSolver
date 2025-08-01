import numpy as np
from collections import Counter

def color_frequency(grid):
    """Returns a dictionary of color frequencies in a grid."""
    flat = [val for row in grid for val in row]
    return dict(Counter(flat))

def color_matching_solver(task):
    """Simple color frequency matcher for demo/debug."""
    input_grid = np.array(task['train'][0]['input'])
    freq = color_frequency(input_grid.tolist())
    print("Color Map:", freq)
    return input_grid.tolist()  # No transformation applied
