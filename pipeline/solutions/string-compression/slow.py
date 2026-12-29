class Solution:
    def compress(self, chars):
        size, i = len(chars), 0
        while i < size:
            run = 1
            while i + run < size and chars[i + run] == chars[i]:
                run += 1
            i += 1
            if run > 1:
                digits = str(run)
                for d in digits:
                    chars[i] = d
                    i += 1
                run -= len(digits)
            for j in range(i + run - 1, size):
                chars[j - run + 1] = chars[j]
            size -= run - 1
        return size
