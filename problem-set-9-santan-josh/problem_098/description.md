## Problem: Group Words by Length

### Description
Write a program that reads a list of unique words and groups them by their length. Print each length in ascending order followed by all words with that length. Words of the same length should be printed in the order they appear in the input.

### Input Format
First line: an integer `n` indicating the number of words
Next `n` lines: each contains one word

### Output Format
Print one line for each unique word length, in ascending order. Each line should start with the length, followed by a space, then all words of that length separated by single spaces, in order of appearance

### Examples

---
Input:
```
7
cat
elephant
dog
bird
ox
butterfly
ant
```
Output:
```
2 ox
3 cat dog ant
4 bird
8 elephant
9 butterfly
```

---
Input:
```
5
a
ab
abc
abcd
abcde
```
Output:
```
1 a
2 ab
3 abc
4 abcd
5 abcde
```

---
Input:
```
4
hello
world
great
place
```
Output:
```
5 hello world great place
```

---
Input:
```
6
python
java
go
c
javascript
rust
```
Output:
```
1 c
2 go
4 java rust
6 python
10 javascript
```

---
Input:
```
3
computer
science
code
```
Output:
```
4 code
7 science
8 computer
```