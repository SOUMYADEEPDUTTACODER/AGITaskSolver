import numpy as np

def rotate_grid(grid, k=1):
    """Rotate grid 90 degrees counterclockwise k times."""
    return np.rot90(grid, k)

def flip_grid(grid, axis='horizontal'):
    """Flip grid along given axis."""
    if axis == 'horizontal':
        return np.fliplr(grid)
    elif axis == 'vertical':
        return np.flipud(grid)
    else:
        raise ValueError("Axis must be 'horizontal' or 'vertical'")

def is_symmetric(grid):
    """Check if grid is symmetric horizontally or vertically."""
    return np.array_equal(grid, np.fliplr(grid)) or np.array_equal(grid, np.flipud(grid))

def recognizer(task):
    """
    Dummy recognizer: returns a strategy string based on task input.
    Replace with real logic as needed.
    """
    # Example: always return 'bounding_box'
    return "bounding_box"
