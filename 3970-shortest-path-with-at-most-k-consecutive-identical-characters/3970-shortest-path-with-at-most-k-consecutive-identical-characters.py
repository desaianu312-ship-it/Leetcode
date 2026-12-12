import heapq
from collections import defaultdict
from typing import List


class Solution:
    def shortestPath(
        self, n: int, edges: List[List[int]], labels: str, k: int
    ) -> int:
        if n == 1:
            return 0

        graph = defaultdict(list)
        for u, v, w in edges:
            graph[u].append((v, w))

        INF = float("inf")
        # dist[u][c] = min cost to reach node u with a run of c identical labels ending at u (1 <= c <= k)
        dist = [[INF] * (k + 1) for _ in range(n)]
        dist[0][1] = 0

        # Min-heap entries: (current_cost, node, consecutive_count)
        pq = [(0, 0, 1)]

        while pq:
            d, u, run_len = heapq.heappop(pq)
            if d > dist[u][run_len]:
                continue

            if u == n - 1:
                return d

            for v, w in graph[u]:
                if labels[v] == labels[u]:
                    next_run = run_len + 1
                    if next_run > k:
                        continue
                else:
                    next_run = 1

                nd = d + w
                if nd < dist[v][next_run]:
                    dist[v][next_run] = nd
                    heapq.heappush(pq, (nd, v, next_run))

        return -1