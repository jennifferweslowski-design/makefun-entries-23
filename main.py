"""Multi-source Dijkstra over up to 32 weighted directed road networks.

For each map, print how many nodes the nearest dispatch hub can reach
and the sum of those shortest distances.
"""

import glob
import heapq
import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out_lines = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        graph = [[] for _ in range(n)]
        for _ in range(m):
            u, v, w = nums[pos], nums[pos + 1], nums[pos + 2]
            pos += 3
            graph[u].append((v, w))
        dist = [-1] * n
        heap = []
        for hub in hubs:
            if dist[hub] != 0:
                dist[hub] = 0
                heap.append((0, hub))
        heapq.heapify(heap)
        pop = heapq.heappop
        push = heapq.heappush
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in graph[u]:
                nd = d + w
                if dist[v] < 0 or nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        reached = [d for d in dist if d >= 0]
        out_lines.append(f"{len(reached)} {sum(reached)}")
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
