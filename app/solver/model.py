from app.solver.grid_utils import recognizer
from app.solver.flood_fill import flood_fill_solver_from_task
from app.solver.components import connected_components_solver
from app.solver.color_match import color_matching_solver
from app.solver.bounding_box import bounding_box_solver


def solve_arc_task(task):
    strategy = recognizer(task)

    if strategy == "flood_fill":
        return flood_fill_solver_from_task(task)
    elif strategy == "connected_components":
        return connected_components_solver(task)
    elif strategy == "color_match":
        return color_matching_solver(task)
    
    elif strategy == "bounding_box":
        return bounding_box_solver(task)

    # fallback
    return task['train'][0]['input']
