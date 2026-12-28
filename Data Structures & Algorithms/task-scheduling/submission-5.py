class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        char_map = defaultdict(int)
        total = 0
        for task in tasks:
            char_map[task] += 1

        freq_list = []
        in_q = deque()

        for key, val in char_map.items():
            freq_list.append(-val)
        
        heapq.heapify(freq_list)

        while freq_list or in_q:
            total += 1
            if freq_list:
                cur_freq = heapq.heappop(freq_list)
                cur_freq += 1
                if cur_freq < 0:
                    in_q.append((cur_freq, total + n))
            if in_q and in_q[0][1] == total:
                heapq.heappush(freq_list, in_q.popleft()[0])
            
        
        return total