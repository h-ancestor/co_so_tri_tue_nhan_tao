"""Benchmark Project 1 search methods on mediumMaze and the large extension."""
from pathlib import Path
import os
from statistics import median
from time import perf_counter

os.chdir(Path(__file__).resolve().parent)
import layout
import pacman
import search
import searchAgents

ALGORITHMS = [
    ("DFS", search.depthFirstSearch, None),
    ("BFS", search.breadthFirstSearch, None),
    ("UCS", search.uniformCostSearch, None),
    ("A* Manhattan", search.aStarSearch, searchAgents.manhattanHeuristic),
]
LAYOUTS = ["mediumMaze", "extensionLargeMaze"]
REPEATS = 51

def make_problem(layout_name):
    board = layout.getLayout(layout_name, back=0)
    if board is None:
        raise FileNotFoundError(f"Could not load layouts/{layout_name}.lay")
    state = pacman.GameState()
    state.initialize(board, 0)
    problem = searchAgents.PositionSearchProblem(state, goal=(1, 1), warn=False, visualize=False)
    return board, problem

def solve(problem, function, heuristic):
    if heuristic is None:
        return function(problem)
    return function(problem, heuristic=heuristic)

def main():
    print("layout,width,height,open_cells,algorithm,path_steps,expanded,median_ms")
    for layout_name in LAYOUTS:
        board, _ = make_problem(layout_name)
        open_cells = board.width * board.height - board.walls.count()
        for label, function, heuristic in ALGORITHMS:
            runs = []
            for _ in range(REPEATS):
                _, problem = make_problem(layout_name)
                started = perf_counter()
                actions = solve(problem, function, heuristic)
                elapsed_ms = (perf_counter() - started) * 1000
                if not actions and problem.getStartState() != problem.goal:
                    raise RuntimeError(f"{label} did not find the goal on {layout_name}")
                runs.append((len(actions), problem._expanded, elapsed_ms))
            steps, expanded, _ = runs[0]
            if any(run[:2] != (steps, expanded) for run in runs):
                raise RuntimeError(f"Non-deterministic path or expansion count: {label}/{layout_name}")
            print(f"{layout_name},{board.width},{board.height},{open_cells},{label},{steps},{expanded},{median(run[2] for run in runs):.3f}")

if __name__ == '__main__':
    main()
