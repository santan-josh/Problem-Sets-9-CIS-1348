line = input().split()
n = int(line[0])
target = int(line[1])

numbers = []
for _ in range(n):
    numbers.append(int(input()))

found = False


for i in range(n):
    for j in range(i + 1, n):  
        if numbers[i] + numbers[j] == target:
            found = True
            break
    if found:
        break


if found:
    print("Yes")
else:
    print("No")