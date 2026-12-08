
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        for row in matrix:

            low = 0
            high = len(row) - 1

            while low <= high:

                mid = (low + high) // 2

                if row[mid] == target:
                    return True

                elif row[mid] > target:
                    high = mid - 1

                else:
                    low = mid + 1

        return False


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna