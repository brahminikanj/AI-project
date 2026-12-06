routes = {
    "RouteA": {"time": 20, "cost": 15},
    "RouteB": {"time": 30, "cost": 10},
    "RouteC": {"time": 60, "cost": 5}
}

time_weight = 0.1
cost_weight = 0.9

def calculate_utility(time, cost):
    utility = -(time_weight * time + cost_weight * cost)
    return utility

utilities = {}

for route, details in routes.items():
    utilities[route] = calculate_utility(
        details["time"],
        details["cost"]
    )

best_route = max(utilities, key=utilities.get)

print(utilities)

print("Best route:", best_route)
print("Utility score:", utilities[best_route])


