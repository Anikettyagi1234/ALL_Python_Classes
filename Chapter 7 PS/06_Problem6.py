# write a program to calcuate the factorial of a given number using LOOP.

n = int(input("Enter your number : "))
i = 1
product = 1

for i in range(1, n+1):
    product = product * i
    i += 1
print(product)