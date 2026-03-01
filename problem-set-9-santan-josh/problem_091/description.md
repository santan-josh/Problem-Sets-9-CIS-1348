## Problem: Name Score Accumulator (Sorted by Score)

### Description
Write a program that reads a list of name-score pairs, calculates the total score for each name, and prints each name with their total score sorted by total score in descending order (highest score first).

### Input Format
First line: an integer n (number of name-score pairs)
Next n lines: each contains a name (string) and a score (integer) separated by a space

### Output Format
Print each name and their total score separated by a space, one per line, sorted by total score in descending order (highest to lowest)

### Examples

---
Input:
```
6
Alice 10
Bob 15
Alice 20
Charlie 5
Bob 25
Alice 15
```
Output:
```
Alice 45
Bob 40
Charlie 5
```

---
Input:
```
4
David 100
Eve 50
Frank 75
George 25
```
Output:
```
David 100
Frank 75
Eve 50
George 25
```

---
Input:
```
5
John 10
John 20
John 30
John 40
John 50
```
Output:
```
John 150
```

---
Input:
```
1
Sarah 100
```
Output:
```
Sarah 100
```

---
Input:
```
7
Zoe 10
Alice 5
Bob 20
Alice 15
Zoe 30
Bob 10
Alice 25
```
Output:
```
Alice 45
Zoe 40
Bob 30
```
