# In the current design, the agent never stops — it keeps looping.

# To make it stop, we add a condition: stop when all rooms are clean.

def allRoomsClean(self):
    return all(room.status == 'clean' for room in self.rooms.values())

def executeStep(self, n=1):
    for _ in range(n):
        if self.allRoomsClean():
            print("All rooms clean ✅ Agent stopped.")
            break
        ...

# Rational
# Yes, because a rational agent maximizes performance.

# If all rooms are clean, moving further wastes energy, so stopping is rational.