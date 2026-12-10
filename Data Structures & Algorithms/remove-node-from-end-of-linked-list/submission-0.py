
class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0)
        dummy.next = head

        first = dummy
        second = dummy

        # Move first n steps ahead
        for i in range(n):
            first = first.next

        # Move both pointers until first reaches the last node
        while first.next:
            first = first.next
            second = second.next

        # Remove the nth node from the end
        second.next = second.next.next

        return dummy.next
