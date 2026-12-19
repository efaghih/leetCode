from collections import deque, defaultdict

class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:
        supSet = set(supplies)
        graph = defaultdict(list)
        indeg = {recipe: 0 for recipe in recipes}

        for r in range(len(recipes)):
            for ing in ingredients[r]:
                if ing not in supSet:
                    indeg[recipes[r]] += 1
                    graph[ing].append(recipes[r])

        q = deque()

        for recipe in recipes:
            if indeg[recipe] == 0:
                q.append(recipe)

        order = []

        while q:
            node = q.popleft()
            order.append(node)

            for nxt in graph[node]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    q.append(nxt)

        return order