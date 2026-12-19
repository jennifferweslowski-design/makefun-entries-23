"""Solve Futoshiki grids: Latin squares with inequality clues.

Backtracking search picks the empty cell with the fewest legal values
(minimum-remaining-values), using row/column bitmasks plus the
inequality neighbours of each cell to prune candidates early.
"""

import glob
import os
import sys

sys.setrecursionlimit(10000)


def solve_one(n, grid, less_than, greater_than):
    row_mask = [0] * n
    col_mask = [0] * n
    empties = []
    for r in range(n):
        for c in range(n):
            value = grid[r][c]
            if value:
                row_mask[r] |= 1 << value
                col_mask[c] |= 1 << value
            else:
                empties.append((r, c))
    full = (1 << (n + 1)) - 2  # bits 1..n

    def candidates(r, c):
        mask = full & ~row_mask[r] & ~col_mask[c]
        low = 1
        high = n
        for nr, nc in less_than[r][c]:
            other = grid[nr][nc]
            if other and other - 1 < high:
                high = other - 1
        for nr, nc in greater_than[r][c]:
            other = grid[nr][nc]
            if other and other + 1 > low:
                low = other + 1
        if low > 1:
            mask &= ~((1 << low) - 1)
        if high < n:
            mask &= (1 << (high + 1)) - 1
        return mask

    def search(remaining):
        if remaining == 0:
            return True
        best = None
        best_mask = 0
        best_count = n + 1
        for r, c in empties:
            if grid[r][c]:
                continue
            mask = candidates(r, c)
            count = mask.bit_count()
            if count == 0:
                return False
            if count < best_count:
                best = (r, c)
                best_mask = mask
                best_count = count
                if count == 1:
                    break
        r, c = best
        mask = best_mask
        while mask:
            bit = mask & -mask
            value = bit.bit_length() - 1
            grid[r][c] = value
            row_mask[r] |= bit
            col_mask[c] |= bit
            if search(remaining - 1):
                return True
            row_mask[r] &= ~bit
            col_mask[c] &= ~bit
            grid[r][c] = 0
            mask &= mask - 1
        return False

    search(len(empties))
    return grid


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out_lines = []
    for _ in range(nums[0]):
        n, k = nums[pos], nums[pos + 1]
        pos += 2
        grid = []
        for _ in range(n):
            grid.append(nums[pos:pos + n])
            pos += n
        less_than = [[[] for _ in range(n)] for _ in range(n)]
        greater_than = [[[] for _ in range(n)] for _ in range(n)]
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            less_than[r1][c1].append((r2, c2))
            greater_than[r2][c2].append((r1, c1))
        solved = solve_one(n, grid, less_than, greater_than)
        out_lines.extend(" ".join(map(str, row)) for row in solved)
    return "\n".join(out_lines) + "\n"


def main():
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            with open(path, "rb") as handle:
                result = solve(handle.read())
            name = os.path.basename(path)[:-3] + ".out"
            with open(os.path.join("/output", name), "w") as handle:
                handle.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
