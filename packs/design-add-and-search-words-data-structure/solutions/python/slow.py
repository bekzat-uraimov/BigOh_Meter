class WordDictionary:
    def __init__(self):
        self.words = []

    def addWord(self, word):
        self.words.append(word)

    def search(self, word):
        for w in self.words:
            if len(w) == len(word) and all(b == '.' or a == b for a, b in zip(w, word)):
                return True
        return False
