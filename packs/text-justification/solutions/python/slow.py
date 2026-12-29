class Solution:
    def fullJustify(self, words, maxWidth):
        out, i = [], 0
        while i < len(words):
            line = [words[i]]
            i += 1
            while i < len(words) and len(' '.join(line + [words[i]])) <= maxWidth:
                line.append(words[i])
                i += 1
            if i == len(words) or len(line) == 1:
                s = ' '.join(line)
                while len(s) < maxWidth:
                    s += ' '
            else:
                g = 0
                while len(''.join(line)) < maxWidth:
                    line[g] += ' '
                    g = (g + 1) % (len(line) - 1)
                s = ''.join(line)
            out.append(s)
        return out
