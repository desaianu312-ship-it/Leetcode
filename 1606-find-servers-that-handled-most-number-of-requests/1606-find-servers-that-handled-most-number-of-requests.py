import heapq
from typing import List

class Solution:
    def busiestServers(
        self,
        k: int,
        arrival: List[int],
        load: List[int]
    ) -> List[int]:

        busy = []  # (finish_time, server_id)
        free = list(range(k))
        heapq.heapify(free)

        count = [0] * k

        for i, (start, duration) in enumerate(zip(arrival, load)):

            # Release servers that have completed their requests
            while busy and busy[0][0] <= start:
                _, server = heapq.heappop(busy)

                # Map server to its next valid circular position
                position = i + (server - i) % k
                heapq.heappush(free, position)

            # All servers are busy
            if not free:
                continue

            # Select the next available server
            server = heapq.heappop(free) % k

            # Assign request
            count[server] += 1
            heapq.heappush(
                busy,
                (start + duration, server)
            )

        # Find busiest servers
        maximum = max(count)

        return [
            i for i in range(k)
            if count[i] == maximum
        ]
