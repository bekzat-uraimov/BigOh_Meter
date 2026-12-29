class Solution:
    def finalValueAfterOperations(self, operations):
        x = 0
        while operations:
            op, operations = operations[0], operations[1:]
            x = x + 1 if op in ('++X', 'X++') else x - 1
        return x
