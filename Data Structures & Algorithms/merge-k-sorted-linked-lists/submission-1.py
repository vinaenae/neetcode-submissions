# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # res = []
        # prev = None = temp
        # if lists:
        #     prev.next = lists[0]
        # else:
        #     return []
        # for linked in lists:
        #     if temp:
        #         temp.next = linked
        #     while linked.next:
        #         temp = linked
        #         linked = linked.next
        # return prev.next if prev.next else None 

        # curr = list1
        # curr2 = list2
        # dummy = ListNode()
        # node = dummy
        # while curr and curr2:
        #     if curr.val <= curr2.val:
        #         node.next = curr
        #         curr = curr.next
        #     else:
        #         node.next = curr2
        #         curr2 = curr2.next
        #     node = node.next
            
        # node.next = curr or curr2
        # return dummy.next
        if not any(lists):
            return None

        while len(lists) > 1:
            mergedLists = []

            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if (i + 1) < len(lists) else None

                mergedLists.append(self.mergeLists(l1, l2))
            lists = mergedLists
        return lists[0]
                            
    def mergeLists(self, l1, l2):
        dummy = ListNode()
        start = dummy
        first = l1
        second = l2
        while first and second:
            if first.val <= second.val:
                dummy.next = first
                dummy = dummy.next
                first = first.next
            else:
                dummy.next = second
                dummy = dummy.next
                second = second.next
        if first:
            dummy.next = first
        if second:
            dummy.next = second
        return start.next



            

            
            
        