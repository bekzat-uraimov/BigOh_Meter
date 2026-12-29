class Trie:
    def __init__(self):
        self.words = []

    def insert(self, word):
        self.words.append(word)

    def search(self, word):
        for w in self.words:
            if w == word:
                return True
        return False

    def startsWith(self, prefix):
        for w in self.words:
            if w.startswith(prefix):
                return True
        return False
