
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:

        n = len(s)
        parent = [i for i in range(n)]

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            x = find(a)
            y = find(b)

            if x != y:
                parent[y] = x

        # Step 1: DSU
        for a, b in pairs:
            union(a, b)

        # Step 2: Group indices
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(i)

        # Step 3: Sort characters and place them
        ans = list(s)

        for indices in groups.values():

            chars = []

            for i in indices:
                chars.append(s[i])

            chars.sort()
            indices.sort()

            for j in range(len(indices)):
                ans[indices[j]] = chars[j]

        return "".join(ans)
