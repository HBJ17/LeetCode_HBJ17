class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k = k % len(nums)
        for i in range(k):
            last = nums[len(nums) - 1]
            for j in range(len(nums)-1,0,-1):
                nums[j] = nums[j-1]
            nums[0] = last
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna