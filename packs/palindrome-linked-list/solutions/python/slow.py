class Solution:
    def isPalindrome(self, head):
        n, node = 0, head
        while node:
            n += 1
            node = node.next
        for i in range(n // 2):
            a = b = head
            for _ in range(i):
                a = a.next
            for _ in range(n - 1 - i):
                b = b.next
            if a.val != b.val:
                return False
        return True
