import random
from string import ascii_uppercase
from typing import Dict


class RoomManager:
    def __init__(self):
        self.rooms: Dict = {}

    def generate_unique_code(self, length: int) -> str:
        if length <= 0:
            raise ValueError("Length must be a positive integer.")
        while True:
            code = ""
            for _ in range(length):
                code += random.choice(ascii_uppercase)

            if code not in self.rooms:
                break

        return code

    def create_room(self) -> str:
        room_code = self.generate_unique_code(4)
        self.rooms[room_code] = {"members": 0, "messages": []}
        return room_code


room_manager = RoomManager()
