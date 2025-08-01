import numpy as np
from scipy.ndimage import label

def connected_components_solver(task):
    """Label connected components in a binary version of input."""
    input_grid = np.array(task['train'][0]['input'])
    binary = (input_grid != 0).astype(int)
    labeled_grid, _ = label(binary)
    return labeled_grid.tolist()
