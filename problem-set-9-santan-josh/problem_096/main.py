n = int(input())

# Build phone book dictionary with nested dictionaries
contacts = {}

for _ in range(n):
    line = input().split()
    name = line[0]
    phone = line[1]
    fruit = line[2]
    contacts[name] = {"phone": phone, "fruit": fruit}

m = int(input())
queries = []

for _ in range(m):
    queries.append(input().split()) 

results = []

for q in queries:
    name = q[0]
    field = q[1]
    if name in contacts:
        results.append(contacts[name][field])
    else:
        results.append("None")

for r in results:
    print(r)