import time
environment = {
    "Living Room": True,
    "Kitchen": True,
    "Bedroom": False,
    "Bathroom": True,
    "Hall": False
}


class VacuumAgent:
    def __init__(self, rooms):
        self.rooms = list(rooms.keys())   # all rooms the agent knows about
        self.visited = []                 # memory: rooms already checked
        self.location = None

    def perceive(self, environment, room):
        """PERCEIVE: sense whether the current room is dirty."""
        self.location = room
        is_dirty = environment[room]
        return is_dirty

    def think(self, is_dirty):
        """THINK: decide the action based on what was perceived."""
        if is_dirty:
            decision = "CLEAN"
        else:
            decision = "MOVE_ON"
        return decision

    def act(self, environment, room, decision):
        """ACT: perform the chosen action on the environment."""
        if decision == "CLEAN":
            environment[room] = False  # room is now clean
            print(f"[ACT]      Cleaning '{room}'... Done!")
        else:
            print(f"[ACT]      '{room}' is already clean. Moving on.")

        self.visited.append(room)

    def goal_reached(self, environment):
        """Check if ALL rooms are clean (the agent's goal)."""
        return all(not dirty for dirty in environment.values())


def run_agent(environment):
    agent = VacuumAgent(environment)

    print("=" * 50)
    print("STARTING STATE OF THE HOUSE:")
    for room, dirty in environment.items():
        print(f"  {room}: {'Dirty' if dirty else 'Clean'}")
        print("=" * 50)

    for room in agent.rooms:
        is_dirty = agent.perceive(environment, room)   # 1. PERCEIVE
        decision = agent.think(is_dirty)                # 2. THINK
        agent.act(environment, room, decision)           # 3. ACT
        time.sleep(0.3)  # just to simulate "thinking time"

    print("\n" + "=" * 50)
    if agent.goal_reached(environment):
        print("GOAL REACHED: All rooms are now clean!")
    else:
        print("Goal not fully reached yet.")
        print("=" * 50)

    print("\nFINAL STATE OF THE HOUSE:")
    for room, dirty in environment.items():
        print(f"  {room}: {'Dirty' if dirty else 'Clean'}")



if __name__ == "__main__":
    run_agent(environment)
    