class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        total = 0

        for i in range(len(nums)):
            count = 0

            for j in range(len(nums)):
                if nums[i] == nums[j]:
                    count += 1

            if count == 1:
                total += nums[i]

        return total

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna