class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        i = 0
        k = 1
        ans = 0
        while(k<=n):
            i = i + 1
            if(i%a == 0 or i%b == 0 or i%c == 0):
                ans = i
                k = k + 1
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna