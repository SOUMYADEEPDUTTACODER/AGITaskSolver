import numpy as np
from collections import deque

def flood_fill(grid, x, y, new_val):
    """Basic flood fill algorithm starting from (x, y)."""
    grid = grid.copy()
    original_val = grid[x][y]
    q = deque()
    q.append((x, y))

    while q:
        i, j = q.popleft()
        if grid[i][j] != original_val:
            continue
        grid[i][j] = new_val
        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            ni, nj = i + dx, j + dy
            if 0 <= ni < grid.shape[0] and 0 <= nj < grid.shape[1]:
                if grid[ni][nj] == original_val:
                    q.append((ni, nj))
    return grid.tolist()

def flood_fill_solver_from_task(task):
    """Wrapper for flood fill using task info."""
    input_grid = np.array(task['train'][0]['input'])
    output_grid = np.array(task['train'][0]['output'])

    for i in range(input_grid.shape[0]):
        for j in range(input_grid.shape[1]):
            if input_grid[i][j] != output_grid[i][j]:
                x, y = i, j
                new_val = output_grid[i][j]
                return flood_fill(input_grid, x, y, new_val)

    return input_grid.tolist()
