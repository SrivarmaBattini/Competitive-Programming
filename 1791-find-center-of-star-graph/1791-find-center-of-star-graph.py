class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        
        freq = {}

        for edge in edges:
            u, v = edge[0], edge[1]
            freq[u] = freq.get(u, 0) + 1
            freq[v] = freq.get(v, 0) + 1
        
        ans = 0
        maxi = 0
        for u, v in freq.items():
            if maxi <= v:
                maxi = v
                ans = u
        
        return ans