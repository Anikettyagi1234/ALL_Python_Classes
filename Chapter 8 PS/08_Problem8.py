# write a Table using function.

def table(n):
    for i in range (1, 11 ):
        print(f" {n} * {i} = {n * i }")
        i += 1
     
    
n = int(input("Enter a number :- "))
table(n)