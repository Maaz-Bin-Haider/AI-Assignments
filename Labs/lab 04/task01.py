# Lab Task 1: Three Room Environment
# ----------------------------------
# Extending the TwoRoomVacuumCleanerEnvironment to handle three rooms: A, B, C

class Room:
    def __init__(self, location, status="dirty"):
        self.location = location
        self.status = status

        
class ThreeRoomVacuumCleanerEnvironment:
    def __init__(self, agent):
        # Initialize three rooms: A, B, C (all dirty at start)
        self.rooms = {
            'A': Room('A', 'dirty'),
            'B': Room('B', 'dirty'),
            'C': Room('C', 'dirty')
        }
        self.agent = agent
        self.currentRoom = self.rooms['A']  # start in room A
        self.step = 1
        self.action = ""

    def executeStep(self, n=1):
        for _ in range(n):
            self.displayPerception()
            self.agent.sense(self)
            res = self.agent.act()
            self.action = res

            if res == 'clean':
                self.currentRoom.status = 'clean'
            elif res == 'right':
                # move right from A->B, B->C
                if self.currentRoom.location == 'A':
                    self.currentRoom = self.rooms['B']
                elif self.currentRoom.location == 'B':
                    self.currentRoom = self.rooms['C']
            elif res == 'left':
                # move left from C->B, B->A
                if self.currentRoom.location == 'C':
                    self.currentRoom = self.rooms['B']
                elif self.currentRoom.location == 'B':
                    self.currentRoom = self.rooms['A']

            self.displayAction()
            self.step += 1

    def displayPerception(self):
        print(f"Perception at step {self.step}: "
              f"[{self.currentRoom.status}, {self.currentRoom.location}]")

    def displayAction(self):
        print(f"Action at step {self.step}: [{self.action}]")
