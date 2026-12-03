class TimeMap:

    def __init__(self):
        self.time_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time_map[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        current_vals = self.time_map[key]
        if len(current_vals) == 0:
            return ""

        l, r = 0, len(current_vals) - 1
        result_idx = float("inf")
        while l <= r:
            mid = (l + r) // 2
            if current_vals[mid][1] > timestamp:
                r = mid - 1
            elif current_vals[mid][1] < timestamp:
                l = mid + 1
                result_idx = mid
            else:
                result_idx = mid
                break

        return current_vals[result_idx][0] if result_idx != float("inf") else ""

