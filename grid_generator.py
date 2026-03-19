import random

def generate_grid(size=70, density=0.2):
    grid = []

    for i in range(size):
        row = []
        for j in range(size):
            if random.random() < density:
                row.append(1)  # obstacle
            else:
                row.append(0)  # free
        grid.append(row)

    return grid
