n = int(input())

phonebook = {}

for _ in range(n):
    line = input().split()
    name = line[0]
    number = line[1]
    phonebook[name] = number

m = int(input())
queries = []

for _ in range(m):
    queries.append(input())

results = []

for query in queries:
    if query in phonebook:
        results.append(phonebook[query])
    else:
        results.append("None")

for r in results:
    print(r)