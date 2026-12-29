class Solution:
    def reorderLogFiles(self, logs):
        letters, digits = [], []
        for log in logs:
            name, rest = log.split(' ', 1)
            if rest[0].isdigit():
                digits.append(log)
                continue
            i = 0
            while i < len(letters) and (letters[i].split(' ', 1)[1], letters[i].split(' ', 1)[0]) < (rest, name):
                i += 1
            letters.insert(i, log)
        return letters + digits
