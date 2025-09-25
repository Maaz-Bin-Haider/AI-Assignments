# Lab Task 2: N Room Environment
# -------------------------------
# Now generalize to n rooms (n >= 2).
# Rooms are arranged in a line: A, B, C, ... n

class Room:
    def __init__(self, location, status="dirty"):
        self.location = location
        self.status = status

class NRoomVacuumCleanerEnvironment:
    def __init__(self, agent, n=3):
        self.rooms = {}
        for i in range(n):
            room_name = chr(ord('A') + i)  # Room names: A, B, C...
            self.rooms[room_name] = Room(room_name, 'dirty')
        self.agent = agent
        self.room_order = list(self.rooms.keys())
        self.currentRoom = self.rooms[self.room_order[0]]  # start in first room
        self.step = 1
        self.action = ""

    def executeStep(self, n=1):
        for _ in range(n):
            self.displayPerception()
            self.agent.sense(self)
            res = self.agent.act()
            self.action = res

            idx = self.room_order.index(self.currentRoom.location)
            if res == 'clean':
                self.currentRoom.status = 'clean'
            elif res == 'right' and idx < len(self.room_order) - 1:
                self.currentRoom = self.rooms[self.room_order[idx + 1]]
            elif res == 'left' and idx > 0:
                self.currentRoom = self.rooms[self.room_order[idx - 1]]

            self.displayAction()
            self.step += 1

    def displayPerception(self):
        print(f"Perception at step {self.step}: "
              f"[{self.currentRoom.status}, {self.currentRoom.location}]")

    def displayAction(self):
        print(f"Action at step {self.step}: [{self.action}]")
