from collections import deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:

        # Step 1: Give each ungrouped item its own group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create group and item graphs
        groupGraph = [set() for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        for item in range(n):
            for prev in beforeItems[item]:

                if group[prev] == group[item]:
                    # Dependency within the same group
                    itemGraph[prev].append(item)
                    itemIndegree[item] += 1

                else:
                    # Dependency between different groups
                    g1 = group[prev]
                    g2 = group[item]

                    if g2 not in groupGraph[g1]:
                        groupGraph[g1].add(g2)
                        groupIndegree[g2] += 1

        # Topological sort helper
        def topoSort(nodes, graph, indegree):
            degree = {node: indegree[node] for node in nodes}

            queue = deque(
                node for node in nodes if degree[node] == 0
            )

            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for nei in graph[node]:
                    degree[nei] -= 1

                    if degree[nei] == 0:
                        queue.append(nei)

            if len(order) != len(nodes):
                return []

            return order

        # Step 3: Sort groups
        groupOrder = topoSort(
            list(range(m)),
            groupGraph,
            groupIndegree
        )

        if not groupOrder:
            return []

        # Step 4: Collect items belonging to each group
        groupItems = [[] for _ in range(m)]

        for item in range(n):
            groupItems[group[item]].append(item)

        # Step 5: Sort items within each group
        result = []

        for g in groupOrder:
            items = groupItems[g]

            itemOrder = topoSort(
                items,
                itemGraph,
                itemIndegree
            )

            if len(itemOrder) != len(items):
                return []

            result.extend(itemOrder)

        return result
