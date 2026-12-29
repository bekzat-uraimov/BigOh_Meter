class Solution:
    def uniqueMorseRepresentations(self, words):
        code = '.- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... - ..- ...- .-- -..- -.-- --..'.split()
        return len({''.join(code[ord(ch) - 97] for ch in w) for w in words})
