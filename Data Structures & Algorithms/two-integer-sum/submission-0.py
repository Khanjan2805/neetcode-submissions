class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, num in enumerate(nums):
            seen[num] = i

        for i in range(len(nums)):
            difference = target - nums[i]

            if difference in seen and seen[difference] != i:
                return [i, seen[difference]]