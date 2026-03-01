n = int(input())

results = []   

for _ in range(n):
    line = input().split()
    w1 = line[0]
    w2 = line[1]

    if len(w1) != len(w2):
        results.append("NO")
        continue

    freq1 = {}
    freq2 = {}

    for ch in w1:
        if ch in freq1:
            freq1[ch] += 1
        else:
            freq1[ch] = 1

    for ch in w2:
        if ch in freq2:
            freq2[ch] += 1
        else:
            freq2[ch] = 1

    is_anagram = True

    for ch in freq1:
        if ch not in freq2 or freq1[ch] != freq2[ch]:
            is_anagram = False
            break

    if is_anagram:
        for ch in freq2:
            if ch not in freq1:
                is_anagram = False
                break

    if is_anagram:
        results.append("YES")
    else:
        results.append("NO")


for r in results:
    print(r)