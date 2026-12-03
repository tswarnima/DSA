
from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create group and item graphs
        groupGraph = [[] for i in range(m)]
        itemGraph = [[] for i in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Build graphs
        for i in range(n):
            for j in beforeItems[i]:

                # Item dependency
                itemGraph[j].append(i)
                itemIndegree[i] += 1

                # Group dependency
                if group[i] != group[j]:
                    groupGraph[group[j]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort function
        def topo(graph, indegree, size):

            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(result) == size:
                return result

            return []

        # Sort groups
        groupOrder = topo(groupGraph, groupIndegree, m)

        if not groupOrder:
            return []

        # Sort items
        itemOrder = topo(itemGraph, itemIndegree, n)

        if not itemOrder:
            return []

        # Store items group-wise
        groupItems = [[] for i in range(m)]

        for item in itemOrder:
            groupItems[group[item]].append(item)

        # Combine according to group order
        ans = []

        for g in groupOrder:
            ans.extend(groupItems[g])

        return ans
