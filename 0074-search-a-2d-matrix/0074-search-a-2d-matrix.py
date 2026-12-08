class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):

                if matrix[i][j] == target:
                    return True

        return False


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna