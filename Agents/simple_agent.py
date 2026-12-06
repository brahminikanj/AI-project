environment = {
    "Room1": "Clean",
    "Room2": "Dirty"
}

location = "Room1"

print(environment[location])

def perceive(environment, location):
    return environment[location]


def decide(perception):
    if perception == "Clean":
        return "Move"
    else:
        return "Clean"


# 3. Execute action
def act(environment, location, action):
    if action == "Clean":
        environment[location] = "Clean"

    elif action == "Move":
        if location == "Room1":
            location = "Room2"
        else:
            location = "Room1"

    return location


while "Dirty" in environment.values():

    perception = perceive(environment, location)
    action = decide(perception)
    location = act(environment, location, action)

    print("Action:", action)
    print("Location:", location)
    print("Environment:", environment)
    print("--------------------")


print("All rooms are clean!")

