# Write a programm to print nultiplion of n using "for_loop" in reverse order.
n = int(input("Enter your number : "))
i = 10
for i in range (i, n+1):
    print(f"{n} * {i} = {n * i}")
    i -= 1
 