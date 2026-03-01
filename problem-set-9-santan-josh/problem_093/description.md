## Problem: Unique Integers in Ascending Order

### Description
Write a program that reads a list of integers (which can be positive, negative, or zero) and prints each unique integer exactly once, in ascending sorted order.

### Input Format
First line: an integer n indicating the number of integers to follow
Next n lines: each contains one integer

### Output Format
Print each unique integer on a separate line, in ascending sorted order

### Examples

---
Input:
```
7
10
-5
20
10
-5
30
20
```
Output:
```
-5
10
20
30
```

---
Input:
```
7
-3
-3
-3
-3
-3
-3
-3
```
Output:
```
-3
```

---
Input:
```
8
-100
200
-50
300
200
-100
400
-50
```
Output:
```
-100
-50
200
300
400
```

---
Input:
```
9
42
-17
42
0
-17
99
0
42
-17
```
Output:
```
-17
0
42
99
```

---
Input:
```
1
-777
```
Output:
```
-777
```
