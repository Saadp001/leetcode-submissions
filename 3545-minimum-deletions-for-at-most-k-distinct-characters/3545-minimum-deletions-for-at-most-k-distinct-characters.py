from collections import Counter
import heapq

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hm = Counter(s)

        val = max(0, len(hm) - k)

        heap = list(hm.values())
        heapq.heapify(heap)

        ans = 0

        while val > 0:
            freq = heapq.heappop(heap)
            ans += freq
            val -= 1

        return ans