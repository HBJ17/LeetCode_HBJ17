class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        temp = head
        l = []

        while temp:
            l.append(temp.val)
            temp = temp.next

        n = len(l)

        i = 0
        k = n - 1
        temp = head

        while i < k:
            temp.val = l[i]
            temp = temp.next

            temp.val = l[k]
            temp = temp.next

            i += 1
            k -= 1

        if i == k:
            temp.val = l[i]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna