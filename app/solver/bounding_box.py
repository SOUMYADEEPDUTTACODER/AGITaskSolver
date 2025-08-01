import numpy as np

def get_bounding_box(grid):
    """Return the top-left and bottom-right corners of the bounding box."""
    grid = np.array(grid)
    rows, cols = np.where(grid != 0)

    if len(rows) == 0 or len(cols) == 0:
        return None  # no non-zero values found

    min_row, max_row = rows.min(), rows.max()
    min_col, max_col = cols.min(), cols.max()

    return (min_row, min_col), (max_row, max_col)

def extract_bounding_box(grid):
    """Extracts and returns just the bounding box content."""
    top_left, bottom_right = get_bounding_box(grid)
    if top_left is None:
        return np.array(grid)  # fallback
    r1, c1 = top_left
    r2, c2 = bottom_right
    return np.array(grid)[r1:r2+1, c1:c2+1]

def bounding_box_solver(task):
    """Extract bounding box and fill with the majority value (as a guess)."""
    input_grid = np.array(task['train'][0]['input'])
    top_left, bottom_right = get_bounding_box(input_grid)

    if top_left is None:
        return input_grid.tolist()

    r1, c1 = top_left
    r2, c2 = bottom_right

    # Copy grid
    result = input_grid.copy()

    # Simple fill example: replace bounding box with 1s
    result[r1:r2+1, c1:c2+1] = 1
    return result.tolist()
