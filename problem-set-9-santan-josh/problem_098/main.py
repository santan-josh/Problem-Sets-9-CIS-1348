n = int(input())

words_by_length = {}  
lengths = []         

for _ in range(n):
    word = input()
    l = len(word)

    if l not in words_by_length:
        words_by_length[l] = [word]
        lengths.append(l)  
    else:
        words_by_length[l].append(word)

length_count = len(lengths)
for i in range(length_count):
    for j in range(0, length_count - 1):
        if lengths[j] > lengths[j + 1]:
            temp = lengths[j]
            lengths[j] = lengths[j + 1]
            lengths[j + 1] = temp

for l in lengths:
    line = str(l) + " "
    for w in words_by_length[l]:
        line += w + " "
    print(line.strip())