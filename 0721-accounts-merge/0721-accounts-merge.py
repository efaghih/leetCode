from collections import defaultdict

class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:

        graph = defaultdict(list)
        email_to_name = {}

        # Build undirected graph
        for account in accounts:

            name = account[0]
            first = account[1]

            for email in account[1:]:

                email_to_name[email] = name

                if email != first:
                    graph[first].append(email)
                    graph[email].append(first)

        # Find connected components
        visited = set()
        result = []

        for email in email_to_name:

            if email in visited:
                continue

            stk = [email]
            visited.add(email)
            group = []

            while stk:
                node = stk.pop()
                group.append(node)

                for nbr in graph[node]:
                    if nbr not in visited:
                        visited.add(nbr)
                        stk.append(nbr)

            result.append([email_to_name[email]] + sorted(group))

        return result