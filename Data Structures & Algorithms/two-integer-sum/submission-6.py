class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_table = {}
        for idx in range(len(nums)):
            if nums[idx] not in hash_table:
                hash_table[nums[idx]] = [idx]
            else:
                hash_table[nums[idx]].append(idx)
        
        for i, num in enumerate(nums):
            if (target - num) in hash_table and i != hash_table[target - num][0]:
                if i > hash_table[target - num][0]:
                    return [hash_table[target - num][0], i]
                else:
                    return [i, hash_table[target - num][0]]
        # return [-1, -1]

        
        