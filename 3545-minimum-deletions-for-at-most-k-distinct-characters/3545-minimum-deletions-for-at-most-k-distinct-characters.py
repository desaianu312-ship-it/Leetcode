from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Step 1: Count the frequency of each character
        counts = sorted(Counter(s).values())
        
        # Step 2: Determine how many distinct characters need to be removed
        d = len(counts) - k
        if d <= 0:
            return 0
            
        # Step 3: Sum the frequencies of the d least frequent characters
        return sum(counts[:d])