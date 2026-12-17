class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        total_rows = len(rooms)
        visited = set()
        

        def dfs(room, rooms, visited):
            if room not in visited:
                visited.add(room)
            for key in rooms[room]:
                if key not in visited:
                    dfs(key, rooms, visited)
        
        dfs(0, rooms, visited)

        return len(visited) == total_rows