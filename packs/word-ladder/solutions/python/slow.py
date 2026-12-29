class Solution:
    def ladderLength(self, beginWord, endWord, wordList):
        left, level, steps = list(wordList), [beginWord], 1
        while level:
            if endWord in level:
                return steps
            nxt = []
            for w in level:
                rest = []
                for x in left:
                    if sum(a != b for a, b in zip(w, x)) == 1:
                        nxt.append(x)
                    else:
                        rest.append(x)
                left = rest
            level = nxt
            steps += 1
        return 0
