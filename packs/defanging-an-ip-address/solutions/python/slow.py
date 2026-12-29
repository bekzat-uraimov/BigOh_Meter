class Solution:
    def defangIPaddr(self, address):
        res = ''
        for i in range(len(address) - 1, -1, -1):
            res = ('[.]' if address[i] == '.' else address[i]) + res
        return res
