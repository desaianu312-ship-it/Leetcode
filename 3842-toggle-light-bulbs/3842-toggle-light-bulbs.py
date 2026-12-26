class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [False] * 101
        for b in bulbs:
            state[b] = not state[b]
        return [b for b in range(1, 101) if state[b]]