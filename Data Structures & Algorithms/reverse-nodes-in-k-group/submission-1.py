# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        left_group = dummy
        # prevgroup should be attached to kth
        # leftgroup.next should be rightgroup
        # new leftgroup is rightgroup
        # repeat
        while True:
            kth = self.get_kth(left_group, k)
            if not kth:
                break
            
            new_tail, right_group = left_group.next, kth.next
            cur, prev = new_tail, right_group
            while cur != right_group:
                tmp = cur.next
                cur.next = prev
                prev = cur
                cur = tmp
            
            left_group.next = prev
            left_group = new_tail
        
        return dummy.next
            



    def get_kth(self, curr, k) -> Optional[ListNode]:
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr