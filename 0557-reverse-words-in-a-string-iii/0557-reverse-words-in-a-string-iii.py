class Solution:
    def reverseWords(self, s: str) -> str:
        l = s.strip().split(" ")
        t = []
        for i in l:
            t.append(i[::-1])
        return " ".join(t)


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna