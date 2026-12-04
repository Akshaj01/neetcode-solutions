# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        dummy = ListNode(0, head)
        fast = dummy
        slow = dummy

        #split into halfs
        while fast != None and fast.next != None:
            fast = fast.next.next
            slow = slow.next

        #reverse second list
        prev = None
        second = slow.next
        slow.next = None
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp

        l2 = prev 
        l1 = head
        curr = dummy

        while l2:
            t1, t2 = l1.next, l2.next
            curr.next = l1
            curr = l1
            curr.next = l2
            curr = l2
            curr.next = t1
            l1, l2 = t1, t2
        





        
