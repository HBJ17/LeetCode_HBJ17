class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in nums:
            k = str(i)
            j = int(k[::-1])
            if j not in nums:
                return i
        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna