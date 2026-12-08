class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # count the numbers and rewrite
        count = [0, 0, 0]
        for i in nums:
            count[i] += 1

        k = 0
        for i in range(len(count)):
            for j in range((count[i])):
                nums[k] = i
                k += 1
            
