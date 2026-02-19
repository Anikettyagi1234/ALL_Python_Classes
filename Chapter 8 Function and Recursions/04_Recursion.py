# Recursion:- Recursion is a function which call itself. 

# Find out a (n) no. of Factorial using a function.
# Factorial = n * factorial(n-1). " It is Formula of Factorial"

def factorial (n):
    if(n == 1 or n == 0):
        return 1
    return n *factorial(n-1)

n = int(input("Enter a number : "))
print(f" The Factorial of this number is : {factorial(n)}")


