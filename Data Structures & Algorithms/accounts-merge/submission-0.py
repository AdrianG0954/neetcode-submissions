class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        email_to_name = defaultdict(str)
        graph = defaultdict(set)

        for acc in accounts:
            name = acc[0]
            first = acc[1]
            email_to_name[first] = name
            for i in range(2, len(acc)):
                currEmail = acc[i]
                graph[first].add(currEmail)
                graph[currEmail].add(first)

                email_to_name[currEmail] = name

        visited = set()
        def dfs(node):
            res = [node]
            stack = [node]
            visited.add(node)

            while stack:
                curr = stack.pop()
                for nei in graph.get(curr, []):
                    if nei not in visited:
                        visited.add(nei)
                        stack.append(nei)
                        res.append(nei)
            return res

        res = []
        
        for email in email_to_name.keys():
            if email in visited:
                continue
            name = email_to_name[email]
            component = dfs(email)
            to_add = [name] + sorted(component)
            res.append(to_add)

        return res
