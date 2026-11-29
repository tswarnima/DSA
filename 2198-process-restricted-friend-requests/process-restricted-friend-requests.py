class Solution:
    def friendRequests(self, n, restrictions, requests):

        parent = [i for i in range(n)]

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:

            pu = find(u)
            pv = find(v)

            # Already in the same group
            if pu == pv:
                ans.append(True)
                continue

            possible = True

            # Check every restriction
            for x, y in restrictions:

                px = find(x)
                py = find(y)

                if (pu == px and pv == py) or (pu == py and pv == px):
                    possible = False
                    break

            if possible:
                parent[pu] = pv
                ans.append(True)
            else:
                ans.append(False)

        return ans