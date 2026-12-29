class Solution:
    def sortedListToBST(self, head):
        def build(a, end):
            if a is end:
                return None
            slow = fast = a
            while fast is not end and fast.next is not end:
                slow, fast = slow.next, fast.next.next
            return TreeNode(slow.val, build(a, slow), build(slow.next, end))
        return build(head, None)
