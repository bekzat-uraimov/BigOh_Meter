class WordDictionary:
    def __init__(self):
        self.root = {}

    def addWord(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node['$'] = True

    def search(self, word):
        def go(node, i):
            if i == len(word):
                return '$' in node
            if word[i] != '.':
                return word[i] in node and go(node[word[i]], i + 1)
            return any(go(node[ch], i + 1) for ch in node if ch != '$')
        return go(self.root, 0)
