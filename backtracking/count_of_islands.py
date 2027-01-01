def num_islands(grid):
    visited = set()                                 # was: path
    rows, cols = len(grid), len(grid[0])
    count = 0

    def backtrack(row, col):                        # no i
        if not (0 <= row < rows and 0 <= col < cols):
            return
        if (row, col) in visited or grid[row][col] != "1":
            return

        visited.add((row, col))
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            backtrack(row + dr, col + dc)
        # no remove

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                count += 1                          # new island
                backtrack(r, c)                     # mark all of it
    return count


grid = [
    ["1", "1", "0", "0"],
    ["1", "0", "0", "1"],
    ["0", "0", "1", "1"],
    ["1", "0", "0", "0"],
]
print(num_islands(grid))   # 3