## Problem: Anagram Pair Checker

### Description

Given a pair of words, determine whether the pair is an anagram. Two words are anagrams if they contain the exact same characters with the same frequencies, regardless of order. For each pair, output "YES" if they are anagrams, or "NO" if they are not.

### Input Format

The first line contains an integer n, representing the number of word pairs.

The next n lines each contain two words separated by a space. Each word consists of lowercase English letters only.

### Output Format

Output n lines, each containing either "YES" or "NO" indicating whether the corresponding pair of words are anagrams.

### Examples

---
Input:
```
5
listen silent
enlist tinsel
hello world
abc bca
cat dog
```
Output:
```
YES
YES
NO
YES
NO
```

---
Input:
```
3
a a
ab ba
abc def
```
Output:
```
YES
YES
NO
```

---
Input:
```
4
racecar carrace
dormitory dirtyroom
conversation voices rant on
evil vile
```
Output:
```
YES
YES
NO
YES
```

---
Input:
```
6
listen silent
abc cab
test tset
hello olleh
python typhon
anagram nagaram
```
Output:
```
YES
YES
YES
YES
YES
YES
```

---
Input:
```
4
rat tar
car arc
dog god
apple elppa
```
Output:
```
YES
YES
YES
YES
```

---
Input:
```
4
cat cats
ab abc
hello helo
test tests
```
Output:
```
NO
NO
NO
NO
```
