n = int(input())

seen = {} 
numbers = []

for _ in range(n):
    num = int(input())
    numbers.append(num)

first_repeat = None

for num in numbers:
    if num in seen:
        first_repeat = num
        break
    else:
        seen[num] = True

print(first_repeat)


#this was a good break lol