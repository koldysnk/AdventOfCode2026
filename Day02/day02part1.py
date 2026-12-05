instructions = open("Day02/day02input.txt").readline().strip()
waypoints={
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5,
}

distance = 0
current = 0

for i in instructions:
    if current == waypoints[i]:
        distance += 6
        #print(6)
    else:
        step = (waypoints[i]-current)%6
        current = waypoints[i]
        distance += step
        #print(step)

print(distance)