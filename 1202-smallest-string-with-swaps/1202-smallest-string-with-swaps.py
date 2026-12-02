from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return

            if rank[root_a] < rank[root_b]:
                parent[root_a] = root_b
            elif rank[root_a] > rank[root_b]:
                parent[root_b] = root_a
            else:
                parent[root_b] = root_a
                rank[root_a] += 1

        # Step 1: Connect swappable indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group characters by connected component
        groups = defaultdict(list)

        for i in range(n):
            root = find(i)
            groups[root].append(s[i])

        # Step 3: Sort characters in each component
        for root in groups:
            groups[root].sort(reverse=True)

        # Step 4: Place smallest available character at each index
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)