class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        visited_rooms = set()
        stack = [0]
        while stack:
            room = stack.pop()
            visited_rooms.add(room)
            for i in rooms[room]:
                if i not in visited_rooms:
                    stack.append(i)
        return len(visited_rooms) == len(rooms)
        