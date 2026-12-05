import math
tracker = {}

for line in open("Day01/day01input.txt"):
    num = int(line)
    count = tracker.get(num,0) + 1
    tracker[num] = count

st = sorted(tracker,key=lambda x: tracker.get(x))
print(st[:3])  
print(math.prod(st[:3]))  
