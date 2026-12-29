class Solution:
    def ladderLength(self, beginWord, endWord, wordList):
        words = set(wordList)
        if endWord not in words:
            return 0
        front, back, steps = {beginWord}, {endWord}, 1
        words -= {beginWord, endWord}
        while front and back:
            if len(front) > len(back):
                front, back = back, front
            nxt = set()
            for w in front:
                for i in range(len(w)):
                    for ch in 'abcdefghijklmnopqrstuvwxyz':
                        x = w[:i] + ch + w[i + 1:]
                        if x in back:
                            return steps + 1
                        if x in words:
                            words.remove(x)
                            nxt.add(x)
            front = nxt
            steps += 1
        return 0
