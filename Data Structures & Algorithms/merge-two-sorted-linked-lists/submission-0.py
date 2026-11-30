# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        new_dummy = ListNode()
        new_node = new_dummy
        while list1 and list2:
            if list1.val<list2.val: #the initial node
                new_node.next = list1
                list1 = list1.next
            else:
                new_node.next = list2
                list2 = list2.next
            new_node = new_node.next

        if list1:
            new_node.next = list1
        else:
            new_node.next = list2
        return new_dummy.next


        