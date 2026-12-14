
class Solution:
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        def count(grid):
            dp = [[0] * n for _ in range(m)]
            ans = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):

                    if grid[i][j] == 0:
                        continue

                    dp[i][j] = 1

                    if i + 1 < m and j > 0 and j < n - 1:
                        dp[i][j] += min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        )

                    ans += dp[i][j] - 1

            return ans

        normal = count(grid)

        inverse = count(grid[::-1])

        return normal + inverse
