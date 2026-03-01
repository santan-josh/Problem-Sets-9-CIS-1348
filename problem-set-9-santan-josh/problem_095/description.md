## Problem: Phone Book Lookup

### Description

Write a program that reads a phone book and query names, then looks up and prints the corresponding phone numbers. For each query name, print the phone number if the name is found in the phone book. If a name is not found, print "None".

### Input Format

First line: an integer n indicating the number of phone book entries
Next n lines: each contains a name and phone number separated by a space
Next line: an integer m indicating the number of queries
Next m lines: each contains a name to look up

### Output Format

Print the phone number for each query name, one per line. If a name is not found, print "None"

### Examples

---
Input:
```
3
John 555-1234
Mary 555-5678
Bob 555-9012
4
Mary
John
Alice
Bob
```
Output:
```
555-5678
555-1234
None
555-9012
```

---
Input:
```
4
Alice 123-4567
Bob 234-5678
Charlie 345-6789
David 456-7890
4
Alice
Bob
Charlie
David
```
Output:
```
123-4567
234-5678
345-6789
456-7890
```

---
Input:
```
2
Emma 111-2222
Frank 333-4444
3
Grace
Henry
Ivan
```
Output:
```
None
None
None
```

---
Input:
```
1
Zoe 999-8888
1
Zoe
```
Output:
```
999-8888
```

---
Input:
```
5
Aaron 100-0001
Beth 200-0002
Carl 300-0003
Diana 400-0004
Eric 500-0005
3
Carl
Aaron
Diana
```
Output:
```
300-0003
100-0001
400-0004
```
