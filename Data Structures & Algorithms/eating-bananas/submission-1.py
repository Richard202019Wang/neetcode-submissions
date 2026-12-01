class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        result = float("inf")
        while l <= r:
            mid = (r + l) // 2
            cur_time = 0
            for p in piles:
                cur_time += -(-p // mid)
            if cur_time > h:
                l = mid + 1
            else:
                result = min(result, mid)
                r = mid - 1
        
        return result

                

        