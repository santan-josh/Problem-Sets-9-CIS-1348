n = int(input())

totals = {}      
names = []       


for i in range(n):
    line = input().split()
    name = line[0]
    score = int(line[1])

    if name not in totals:
        totals[name] = score
        names.append(name)
    else:
        totals[name] += score


length = len(names)
for i in range(length):
    for j in range(0, length - 1):
        if totals[names[j]] < totals[names[j + 1]]:  
            temp = names[j]
            names[j] = names[j + 1]
            names[j + 1] = temp

for i in range(len(names)):
    name = names[i]
    print(name, totals[name])
