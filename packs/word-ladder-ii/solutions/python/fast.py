class Solution:
    def findLadders(self, beginWord, endWord, wordList):
        left = set(wordList) - {beginWord}
        if endWord not in left:
            return []
        parents, level = defaultdict(list), {beginWord}
        while level and endWord not in level:
            nxt = set()
            for w in level:
                for i in range(len(w)):
                    for ch in 'abcdefghijklmnopqrstuvwxyz':
                        x = w[:i] + ch + w[i + 1:]
                        if x in left:
                            nxt.add(x)
                            parents[x].append(w)
            left -= nxt
            level = nxt
        paths = [[endWord]] if endWord in level else []
        while paths and paths[0][0] != beginWord:
            paths = [[p] + path for path in paths for p in parents[path[0]]]
        return paths
