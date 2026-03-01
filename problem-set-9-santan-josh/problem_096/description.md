## Problem: Phone Book Field Lookup

### Description
Write a program that reads a phone book with contact information and processes field lookup queries. For each query, return the requested field (phone number or favorite fruit) for the specified person. If a person is not found, return "None".

### Input Format
First line: an integer `n` indicating the number of contacts
Next `n` lines: each contains a name, phone number, and favorite fruit (three space-separated values)
Next line: an integer `m` indicating the number of queries
Next `m` lines: each contains a name and a field to look up ("phone" or "fruit"), separated by a space

### Output Format
Print the result of each query on a separate line. Print the requested field value, or "None" if the person is not found.

### Examples

---
Input:
```
3
John 555-1234 apple
Mary 555-5678 banana
Bob 555-9012 orange
5
Mary phone
John fruit
Alice phone
Bob fruit
Mary fruit
```
Output:
```
555-5678
apple
None
orange
banana
```

---
Input:
```
4
Alice 123-4567 grape
Bob 234-5678 melon
Charlie 345-6789 kiwi
Diana 456-7890 peach
6
Alice phone
Alice fruit
Bob phone
Eve phone
Charlie fruit
Diana phone
```
Output:
```
123-4567
grape
234-5678
None
kiwi
456-7890
```

---
Input:
```
1
Sam 777-8888 strawberry
2
Sam phone
Sam fruit
```
Output:
```
777-8888
strawberry
```

---
Input:
```
2
Tom 111-2222 lemon
Jerry 333-4444 cherry
4
Tom phone
Tom fruit
Jerry phone
Jerry fruit
```
Output:
```
111-2222
lemon
333-4444
cherry
```

---
Input:
```
5
Anna 555-0001 mango
Ben 555-0002 pear
Cara 555-0003 plum
Dan 555-0004 lime
Eve 555-0005 fig
7
Anna phone
Ben fruit
Cara phone
Frank phone
Dan fruit
Eve fruit
Ben phone
```
Output:
```
555-0001
pear
555-0003
None
lime
fig
555-0002
```