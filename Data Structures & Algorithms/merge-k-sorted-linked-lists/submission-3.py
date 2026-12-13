# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        minHeap = []
        count = 0
        for node in lists:
            if node:
                heapq.heappush(minHeap,[node.val, count, node])
            count += 1
        dummy = ListNode()
        curr = dummy
        while minHeap:
            _,_, node = heapq.heappop(minHeap)
            curr.next = node
            curr = curr.next
            node = node.next
            if node:
                heapq.heappush(minHeap, [node.val, count, node])
                count+=1
        return dummy.next
        