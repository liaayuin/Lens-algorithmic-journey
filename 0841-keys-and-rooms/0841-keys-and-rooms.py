class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        visited_rooms = set()
        stack = [0]  # start from room 0

        while stack:
            room = stack.pop()
            if room not in visited_rooms:
                visited_rooms.add(room)
                for key in rooms[room]:
                    stack.append(key)

        return len(visited_rooms) == len(rooms)