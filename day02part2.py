instructions = open("Day02/day02input.txt").readline().strip()

counts = [instructions.count(x) for x in "roygbv"]

print(counts)
while counts[1]==0:
    counts.pop(1)

total = sum(counts)*6-len(counts)+1
print(total)