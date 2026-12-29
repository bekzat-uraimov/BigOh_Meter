class Solution:
    def constructMaximumBinaryTree(self, nums):
        st = []
        for x in nums:
            node = TreeNode(x)
            while st and st[-1].val < x:
                node.left = st.pop()
            if st:
                st[-1].right = node
            st.append(node)
        return st[0]
