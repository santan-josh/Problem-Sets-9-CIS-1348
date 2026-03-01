n = int(input())

counts = {}

# Count occurrences
for _ in range(n):
    num = int(input())

    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

# Find the number that appears once
for key in counts:
    if counts[key] == 1:
        print(key)
        break