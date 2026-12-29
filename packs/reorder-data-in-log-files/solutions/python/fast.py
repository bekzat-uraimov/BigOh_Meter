class Solution:
    def reorderLogFiles(self, logs):
        def key(log):
            name, rest = log.split(' ', 1)
            return (1,) if rest[0].isdigit() else (0, rest, name)
        return sorted(logs, key=key)
