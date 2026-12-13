"""Generate the fixed-seed large maze used by the Project 1 extension."""
from pathlib import Path
import random

WIDTH, HEIGHT = 61, 41
SEED = 1882026
rng = random.Random(SEED)
grid = [['%' for _ in range(WIDTH)] for _ in range(HEIGHT)]

def row(y):
    return HEIGHT - 1 - y

cells_x = (WIDTH - 1) // 2
cells_y = (HEIGHT - 1) // 2
for cy in range(cells_y):
    for cx in range(cells_x):
        grid[row(2 * cy + 1)][2 * cx + 1] = ' '

visited = {(0, 0)}
stack = [(0, 0)]
while stack:
    cx, cy = stack[-1]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    rng.shuffle(directions)
    for dx, dy in directions:
        neighbor = (cx + dx, cy + dy)
        if 0 <= neighbor[0] < cells_x and 0 <= neighbor[1] < cells_y and neighbor not in visited:
            grid[row(2 * cy + 1 + dy)][2 * cx + 1 + dx] = ' '
            visited.add(neighbor)
            stack.append(neighbor)
            break
    else:
        stack.pop()

# Add extra passages so the map has loops as well as long corridors.
for cy in range(cells_y):
    for cx in range(cells_x):
        for dx, dy in ((1, 0), (0, 1)):
            if cx + dx < cells_x and cy + dy < cells_y and rng.random() < 0.08:
                grid[row(2 * cy + 1 + dy)][2 * cx + 1 + dx] = ' '

# Pacman starts in the upper-right; the single food goal is at (1, 1).
grid[row(1)][1] = '.'
grid[row(HEIGHT - 2)][WIDTH - 2] = 'P'
output = Path(__file__).resolve().parent / 'layouts' / 'extensionLargeMaze.lay'
output.write_text('\n'.join(''.join(line) for line in grid) + '\n', encoding='ascii')
print(f'Wrote {output.name}: {WIDTH}x{HEIGHT}, seed={SEED}, {len(visited)} maze cells.')

