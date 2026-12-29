class Solution:
    def mincostTickets(self, days, costs):
        week, month, total = deque(), deque(), 0
        for d in days:
            week.append((d, total + costs[1]))
            month.append((d, total + costs[2]))
            while week[0][0] + 7 <= d:
                week.popleft()
            while month[0][0] + 30 <= d:
                month.popleft()
            total = min(total + costs[0], week[0][1], month[0][1])
        return total
