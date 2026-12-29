class Solution:
    def fullJustify(self, words, maxWidth):
        out, line, size = [], [], 0
        for w in words:
            if size + len(w) + len(line) > maxWidth:
                gaps = len(line) - 1
                if gaps == 0:
                    out.append(line[0].ljust(maxWidth))
                else:
                    q, r = divmod(maxWidth - size, gaps)
                    out.append(''.join(x + ' ' * (q + (i < r)) for i, x in enumerate(line[:-1])) + line[-1])
                line, size = [], 0
            line.append(w)
            size += len(w)
        out.append(' '.join(line).ljust(maxWidth))
        return out
