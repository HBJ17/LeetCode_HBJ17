class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        t = []
        i = 0
        j = 0

        while i < m and j < n:
            if nums1[i] > nums2[j]:
                t.append(nums2[j])
                j += 1
            else:
                t.append(nums1[i])
                i += 1

        while i < m:
            t.append(nums1[i])
            i += 1

        while j < n:
            t.append(nums2[j])
            j += 1

        nums1[:] = t

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna