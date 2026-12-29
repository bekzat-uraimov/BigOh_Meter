class Solution:
    def uniqueMorseRepresentations(self, words):
        code = '.- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... - ..- ...- .-- -..- -.-- --..'.split()
        def morse(w):
            return ''.join(code[ord(ch) - 97] for ch in w)
        return sum(all(morse(words[i]) != morse(words[j]) for j in range(i)) for i in range(len(words)))
