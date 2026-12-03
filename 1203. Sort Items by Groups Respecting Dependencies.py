from collections import defaultdict, deque

class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_graph: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_graph: list[list[int]] = [[] for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_grp = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                prev_grp = group[prev]
                if prev_grp != curr_grp:
                    group_graph[prev_grp].append(curr_grp)
                    group_indegree[curr_grp] += 1

        def topo_sort(graph: list[list[int]], indegree: list[int], count: int) -> list[int]:
            q = deque(node for node in range(count) if indegree[node] == 0)
            order: list[int] = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == count else []

        sorted_groups = topo_sort(group_graph, group_indegree, total_groups)
        if not sorted_groups:
            return []

        sorted_items = topo_sort(item_graph, item_indegree, n)
        if not sorted_items:
            return []

        grouped_items: dict[int, list[int]] = defaultdict(list)
        for item in sorted_items:
            grouped_items[group[item]].append(item)

        ans: list[int] = []
        for grp in sorted_groups:
            ans.extend(grouped_items[grp])

        return ans