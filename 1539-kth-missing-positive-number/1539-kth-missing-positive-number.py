class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        seen = set(arr)
        missing = []

        t = 1

        while len(missing) < k:
            if t not in seen:
                missing.append(t)

            t += 1

        return missing[-1]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna