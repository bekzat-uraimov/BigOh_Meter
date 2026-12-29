class Solution:
    def numUniqueEmails(self, emails):
        seen = []
        for e in emails:
            at, out, plus = e.index('@'), '', False
            for i, ch in enumerate(e):
                if i < at:
                    plus = plus or ch == '+'
                    if ch != '.' and not plus:
                        out = out + ch
                else:
                    out = out + ch
            if out not in seen:
                seen.append(out)
        return len(seen)
