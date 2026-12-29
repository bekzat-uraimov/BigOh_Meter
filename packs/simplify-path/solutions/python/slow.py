class Solution:
    def simplifyPath(self, path):
        cur = ''
        for p in path.split('/'):
            if p == '..':
                cur = '/'.join(cur.split('/')[:-1])
            elif p and p != '.':
                cur = '/'.join(cur.split('/') + [p])
        return cur or '/'
