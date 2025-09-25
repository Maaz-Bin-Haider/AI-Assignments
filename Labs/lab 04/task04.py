from task02 import NRoomVacuumCleanerEnvironment

class ScoringVacuumEnvironment(NRoomVacuumCleanerEnvironment):
    def __init__(self, agent, n=3):
        super().__init__(agent, n)
        self.score = 0

    def executeStep(self, n=1):
        for _ in range(n):
            if self.allRoomsClean():
                print(f"All rooms clean. Final Score: {self.score}")
                break

            self.displayPerception()
            self.agent.sense(self)
            res = self.agent.act()
            self.action = res

            idx = self.room_order.index(self.currentRoom.location)

            if res == 'clean':
                if self.currentRoom.status == 'dirty':
                    self.score += 25
                self.currentRoom.status = 'clean'
            elif res in ['left', 'right']:
                self.score -= 1
                if res == 'right' and idx < len(self.room_order) - 1:
                    self.currentRoom = self.rooms[self.room_order[idx + 1]]
                elif res == 'left' and idx > 0:
                    self.currentRoom = self.rooms[self.room_order[idx - 1]]

            # Penalty for each dirty room
            for room in self.rooms.values():
                if room.status == 'dirty':
                    self.score -= 10

            self.displayAction()
            print(f"Score at step {self.step}: {self.score}")
            self.step += 1
