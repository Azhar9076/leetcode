class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        # create depth first search
        def dfs(graph, source, destination, visited = None):
            if visited is None:
                visited = set()
            
            if source == destination:
                return True

            if source not in visited:
                visited.add(source)
            
            for neighbour in graph[source]:
                # recursive calling
                if neighbour not in visited:
                    if dfs(graph, neighbour, destination, visited):
                        return True
            return False

        # create graph adjecent
        graph = {i : [] for i in range(n)}
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        # return answer
        return dfs(graph, source, destination)
        
        
