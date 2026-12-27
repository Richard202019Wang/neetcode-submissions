class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        result = []
        for x, y in points:
            cur_dis = - (x**2 + y ** 2)
            heapq.heappush(result, (cur_dis, [x, y]))
            while len(result) > k:
                heapq.heappop(result)
        
        output = []

        for dis, (x, y) in result:
            output.append([x, y])
        
        return output
        