class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        graph = {}
        indegree = {}
        outdegree = {}

        # Build graph
        for u, v in pairs:

            if u not in graph:
                graph[u] = []

            graph[u].append(v)

            outdegree[u] = outdegree.get(u, 0) + 1
            indegree[v] = indegree.get(v, 0) + 1

        # Find starting node
        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree.get(node, 0) == 1:
                start = node
                break

        # DFS
        path = []

        def dfs(node):

            while graph.get(node):

                next_node = graph[node].pop()

                dfs(next_node)

            path.append(node)

        dfs(start)

        path.reverse()

        # Convert nodes into pairs
        ans = []

        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans