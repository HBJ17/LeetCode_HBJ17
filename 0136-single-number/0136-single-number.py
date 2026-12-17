class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        for i in range(len(nums)):
            c = 0
            for j in range(len(nums)):
                if(nums[i] == nums[j]):
                    c = c + 1
            if(c == 1):
                return nums[i]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna