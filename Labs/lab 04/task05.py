# A model-based reflex agent maintains an internal model (memory) of the environment.

# If we remove sensors, the agent still works using its internal model.

class ModelBasedVacuumAgent:
    def __init__(self, n):
        # Internal model: assume all rooms dirty at start
        self.model = {chr(ord('A')+i): "dirty" for i in range(n)}
        self.environment = None

    def sense(self, env):
        self.environment = env
        # Update internal model with current perception
        loc = env.currentRoom.location
        status = env.currentRoom.status
        self.model[loc] = status

    def act(self):
        loc = self.environment.currentRoom.location
        if self.model[loc] == 'dirty':
            self.model[loc] = 'clean'
            return 'clean'
        # Move right if not last room, else left
        idx = self.environment.room_order.index(loc)
        if idx < len(self.environment.room_order) - 1:
            return 'right'
        return 'left'
