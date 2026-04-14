from copy import deepcopy
bcalls = 0
bfailures = 0


# for validation
def issafe(grid, r, c, val):
    for i in range(9):    #check row and column
        if grid[r][i] == val or grid[i][c] == val:
            return False

    # checking for 33*3 box
    br = (r // 3) * 3
    bc = (c // 3) * 3

    for i in range(3):
        for j in range(3):
            if grid[br + i][bc + j] == val:
                return False

    return True
# cheking cells that are empty
def findempty(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return i, j
    return None

# AC-3 
def ac3(grid):
    changed = True

    while changed:
        changed = False

        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0:
                    possible = []

                    for val in range(1, 10):
                        if issafe(grid, r, c, val):
                            possible.append(val)

                    if len(possible) == 0:
                        return False

                    if len(possible) == 1:
                        grid[r][c] = possible[0]
                        changed = True

    return True

# Forward Checking
def forwardcheck(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                has_value = False
                for val in range(1, 10):
                    if issafe(grid, r, c, val):
                        has_value = True
                        break
                if not has_value:
                    return False
    return True

# Backtracking CSP 
def solve(grid):
    global bcalls, bfailures

    bcalls += 1

    empty = findempty(grid)
    if not empty:
        return True

    r, c = empty

    for val in range(1, 10):
        if issafe(grid, r, c, val):
            new_grid = deepcopy(grid)
            new_grid[r][c] = val

            if ac3(new_grid) and forwardcheck(new_grid):
                if solve(new_grid):
                    for i in range(9):
                        for j in range(9):
                            grid[i][j] = new_grid[i][j]
                    return True

    bfailures += 1
    return False
def readfile(filename):
    grid = []
    with open(filename, "r") as f:
        for line in f:
            grid.append([int(x) for x in line.strip()])
    return grid
def printgrid(grid):
    for row in grid:
        print(" ".join(map(str, row)))
files = ["easy.txt", "medium.txt", "sudokohard.txt", "veryhard.txt"]

for file in files:
    print("\n*********************")
    print("Solving:", file)
    print("**********************")

    grid = readfile(file)

    bcalls = 0
    bfailures = 0

    if solve(grid):
        print("\nSolved Sudoku:")
        printgrid(grid)
    else:
        print("No solution found")

    print("\nBacktrack Calls:", bcalls)
    print("Backtrack Failures:", bfailures)