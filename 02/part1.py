distances = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
current_position = 0
distance_travelled = 0

with open('input.txt') as file:
    program = list(file.read())

for instruction in program:
    waypoint_position = distances[instruction]
    if waypoint_position > current_position:
        distance_travelled += waypoint_position - current_position
    else:
        distance_travelled += waypoint_position + (6 - current_position)
    current_position = waypoint_position

print(distance_travelled)
