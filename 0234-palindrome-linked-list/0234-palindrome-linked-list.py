# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        curr = head
        newarray = []
        while curr:
            newarray.append(curr.val)
            curr = curr.next
        return newarray == newarray[::-1]

