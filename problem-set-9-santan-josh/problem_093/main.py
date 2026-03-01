n = int(input())

unique_list = []

for _ in range(n):
    num = int(input())

    seen = False
    for x in unique_list:
        if x == num:
            seen = True
            break

    if not seen:
        unique_list.append(num)

length = len(unique_list)
for i in range(length):
    for j in range(0, length - 1):
        if unique_list[j] > unique_list[j + 1]:
            temp = unique_list[j]
            unique_list[j] = unique_list[j + 1]
            unique_list[j + 1] = temp

# Print results
for x in unique_list:
    print(x)