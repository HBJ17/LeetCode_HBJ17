class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max = 0
        c = 0
        for i in nums:
            if(i == 1):
                c = c + 1
                if(c > max):
                    max = c
            else:
                c = 0
        
        return max

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna