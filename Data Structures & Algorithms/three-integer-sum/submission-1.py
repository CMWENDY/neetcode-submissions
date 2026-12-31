class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []

        nums.sort()

        for i in range(len(nums)):
            # avoids getting a duplicate trip in "ans"
            if i > 0 and nums[i] == nums[i - 1]: 
                continue 
            j = i + 1
            k = len(nums) - 1

            target = -nums[i]

            while j < k:
                
                if nums[j] + nums[k] == target:
                    ans.append([nums[i],nums[j],nums[k]])
                    j += 1
                    k -= 1

                    while j < k and nums[j] == nums[j-1]:
                        j += 1
                        
                elif nums[j] + nums[k] < target:
                    j += 1
                elif nums[j] + nums[k] > target:
                    k -= 1

        return ans
                
        