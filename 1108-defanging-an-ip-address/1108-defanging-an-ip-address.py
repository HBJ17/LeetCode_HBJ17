class Solution:
    def defangIPaddr(self, address: str) -> str:
        ans = ""

        for ch in address:
            if ch == ".":
                ans += "[.]"
            else:
                ans += ch

        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna