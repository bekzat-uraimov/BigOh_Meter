class Solution:
    def copyRandomList(self, head):
        old = []
        while head:
            old.append(head)
            head = head.next
        new = [Node(x.val) for x in old]
        for i, x in enumerate(old):
            if i + 1 < len(new):
                new[i].next = new[i + 1]
            if x.random:
                for j in range(len(old)):
                    if old[j] is x.random:
                        new[i].random = new[j]
                        break
        return new[0] if new else None
