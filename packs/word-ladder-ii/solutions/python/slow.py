class Solution:
    def findLadders(self, beginWord, endWord, wordList):
        paths, left = [[beginWord]], [w for w in wordList if w != beginWord]
        while paths:
            done = [p for p in paths if p[-1] == endWord]
            if done:
                return done
            nxt = []
            for p in paths:
                for w in left:
                    if sum(a != b for a, b in zip(p[-1], w)) == 1:
                        nxt.append(p + [w])
            used = {p[-1] for p in nxt}
            left = [w for w in left if w not in used]
            paths = nxt
        return []
