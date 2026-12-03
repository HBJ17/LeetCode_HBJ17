class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

        k = 0
        temp = head

        while temp:
            k += 1
            temp = temp.next

        t = k - n

        if t == 0:
            return head.next

        temp = head

        for i in range(t - 1):
            temp = temp.next

        temp.next = temp.next.next

        return head

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna