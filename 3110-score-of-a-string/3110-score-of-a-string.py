class Solution:
    def scoreOfString(self, s: str) -> int:
        score = 0

        for i in range(len(s) - 1):
            a = 0
            b = 0

            for j in range(26):
                if s[i] == chr(97 + j):
                    a = 97 + j

                if s[i + 1] == chr(97 + j):
                    b = 97 + j

            if a > b:
                score += a - b
            else:
                score += b - a

        return score

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna