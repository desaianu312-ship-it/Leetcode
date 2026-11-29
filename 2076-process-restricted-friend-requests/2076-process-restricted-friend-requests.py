from typing import List

class Solution:
    def friendRequests(
        self,
        n: int,
        restrictions: List[List[int]],
        requests: List[List[int]]
    ) -> List[bool]:

        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra = find(a)
            rb = find(b)

            if ra == rb:
                return

            if size[ra] < size[rb]:
                ra, rb = rb, ra

            parent[rb] = ra
            size[ra] += size[rb]

        ans = []

        for u, v in requests:
            ru = find(u)
            rv = find(v)

            # Already in the same group
            if ru == rv:
                ans.append(True)
                continue

            valid = True

            # Check every restriction
            for x, y in restrictions:
                rx = find(x)
                ry = find(y)

                if (rx == ru and ry == rv) or \
                   (rx == rv and ry == ru):
                    valid = False
                    break

            if valid:
                union(ru, rv)

            ans.append(valid)

        return ans
