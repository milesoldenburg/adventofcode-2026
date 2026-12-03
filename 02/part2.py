from collections import Counter

distances = ['r', 'o', 'y', 'g', 'b', 'v']
current_position = 0

with open('input.txt') as file:
    program = list(file.read())

new_program = []
instruction_counter = Counter(program)

while instruction_counter.total() > 0:
    waypoint = distances[current_position]
    if instruction_counter[waypoint] > 0:
        new_program.append(waypoint)
        instruction_counter[waypoint] -= 1
    else:
        if current_position == 0:
            current_position = 5
        else:
            current_position -= 1

print(''.join(new_program))
