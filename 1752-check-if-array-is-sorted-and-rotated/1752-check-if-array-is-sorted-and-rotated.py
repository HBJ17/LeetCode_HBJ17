class Solution:
    def check(self, nums: list[int]) -> bool:
        c = 0
        for i in range(len(nums)):
            if(nums[i] > nums[(i+1)%len(nums)]):
                c = c + 1
        return c<=1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna