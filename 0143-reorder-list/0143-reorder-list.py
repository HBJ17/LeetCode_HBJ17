class Solution:
    def reorderList(self, head: ListNode | None) -> None:

        stack = []
        temp = head

        while temp:
            stack.append(temp)
            temp = temp.next

        temp = head
        n = len(stack)

        for i in range(n // 2):
            last = stack.pop()

            nextNode = temp.next

            temp.next = last
            last.next = nextNode

            temp = nextNode

        temp.next = None

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna