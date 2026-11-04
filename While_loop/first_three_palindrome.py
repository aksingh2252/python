# Write a Python program to Find first three 10 digit palindrome numbers.
num =999
i=100
rev =0
count =0
while i< num:
    digit= i%10
    rev =rev*10+digit
    i=i//10
    
    if rev == i:
        pass

