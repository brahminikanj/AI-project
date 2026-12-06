environment = {
    "Room1": "Clean",
    "Room2": "Dirty",
    "Room3": "Dirty"
}

memory = {
    "Room1": "Unknown",
    "Room2": "Unknown",
    "Room3": "Unknown"
}

location = "Room1"

def perceive(environment, location):
    return environment[location]

def update_memory(memory, location, perception):
    memory[location] = perception

def decide(memory, location):
    if memory[location] == "Dirty":
        return "Clean"

    for room, state in memory.items():
        if state == "Unknown" or state == "Dirty":
            return room

    return "Stop"

def act(environment, memory, location, action):
    if action == "Clean":
        environment[location] = "Clean"
        memory[location] = "Clean"

    elif action in environment:
        location = action

    return location

while True:
    perception = perceive(environment, location)

    update_memory(memory, location, perception)

    action = decide(memory, location)

    if action == "Stop":
        break

    location = act(environment, memory, location, action)

    print("Action:", action)
    print("Location:", location)
    print("Environment:", environment)
    print("Memory:", memory)
    print("--------------------")

print("All rooms are clean!")



