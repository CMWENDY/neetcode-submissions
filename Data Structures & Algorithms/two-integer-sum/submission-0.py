class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        k = 0

        for num in nums:
            comp = target - num
            if comp in map:
                return [map[comp], k]
            else: 
                map[num] = k
            k += 1

        