class Solution:
    def canVisitAllRooms(self, rooms):
        seen, changed = {0}, True
        while changed:
            changed = False
            for i in range(len(rooms) - 1, -1, -1):
                if i in seen:
                    for k in rooms[i]:
                        if k not in seen:
                            seen.add(k)
                            changed = True
        return len(seen) == len(rooms)
