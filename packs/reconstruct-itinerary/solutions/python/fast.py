class Solution:
    def findItinerary(self, tickets):
        adj = defaultdict(list)
        for a, b in sorted(tickets, reverse=True):
            adj[a].append(b)
        st, out = ['JFK'], []
        while st:
            while adj[st[-1]]:
                st.append(adj[st[-1]].pop())
            out.append(st.pop())
        return out[::-1]
