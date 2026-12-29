class Solution:
    def numUniqueEmails(self, emails):
        seen = set()
        for e in emails:
            name, host = e.split('@')
            seen.add(name.split('+')[0].replace('.', '') + '@' + host)
        return len(seen)
