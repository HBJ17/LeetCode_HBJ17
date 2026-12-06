class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        ans = ""
        count = 0

        for ch in s:
            if ch == " ":
                count += 1

            if count == k:
                break

            ans += ch

        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna