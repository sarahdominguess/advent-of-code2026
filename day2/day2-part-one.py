with open("day2/input.txt", "r", encoding="utf-8") as input:
    text = input.read()

program = [caractere for caractere in text if caractere.isalpha()]
#print(program)

#roygbvroygbv
waypoints = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}

positions = [waypoints[color] for color in program]
#print(positions)

distance = 0
current = 1
for i in range(len(positions)):
    if positions[i] - current > 0:
        distance += (positions[i] - current)
        current = positions[i]

    elif positions[i] - current < 0:
        distance += ((6 - current) + positions[i])
        current = positions[i]

    elif positions[i] - current == 0:
        distance += 6


print(f"The robot has traveled a total distance of {distance}")