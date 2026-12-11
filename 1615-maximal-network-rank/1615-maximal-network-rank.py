class Solution:
    def maximalNetworkRank(self, n: int, roads: list[list[int]]) -> int:
        degree = [0]*n
        has_road = [[False] * n for _ in range(n)]
        # print(degree)
        for u,v in roads:
            degree[u] += 1
            degree[v] += 1
            has_road[u][v] = True
            has_road[v][u] = True
        ans = float("-inf")
        for i in range(len(degree)):
            for j in range(i+1,len(degree)):
                curr = degree[i] + degree[j]
                if has_road[i][j] or has_road[j][i]:
                    curr-=1
                ans = max(ans,curr)
        return ans
                




