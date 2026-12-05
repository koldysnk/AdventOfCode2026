top_three = [(1,0),(1,0),(1,0)]
tracker = {}

for line in open("Day01/day01input.txt"):
    num = int(line)
    count = tracker.get(num,0) + 1
    tracker[num] = count

    replaced = False
    for i, v in enumerate(top_three):
        if not replaced and count > v[1]:
            top_three.insert(i,(num,count))
            replaced = True
        if num == v[0]:
            top_three.pop(i)
    if len(top_three)>3:
        top_three.pop()

print(top_three)
print(top_three[0][0]*top_three[1][0]*top_three[2][0])    