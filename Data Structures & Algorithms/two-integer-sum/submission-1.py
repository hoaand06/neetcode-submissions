class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}

        for i, a in enumerate(nums):
            diff = target - a
            if diff in hash_map:
                return [hash_map[diff], i]
            hash_map[a] = i
        
        return []