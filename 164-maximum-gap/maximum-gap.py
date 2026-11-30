class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        n = len(nums)

        if n < 2:
            return 0

        nums.sort()
        max_diff = 0
        for i in range(1,n):
            temp = nums[i] - nums[i-1]

            max_diff = max(max_diff , temp)


        return max_diff


