class Solution:
    def leafSimilar(self, root1, root2):
        def leaves(node):
            st = [node]
            while st:
                x = st.pop()
                if not x.left and not x.right:
                    yield x.val
                if x.right:
                    st.append(x.right)
                if x.left:
                    st.append(x.left)
        return all(a == b for a, b in itertools.zip_longest(leaves(root1), leaves(root2)))
