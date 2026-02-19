n = int(input("Enter your number : "))
i = 1
product = 1
for i in range(1, n+1):
    print(" "*(n - i), end ="")      #(end = ""):- It is a Python Arrgument , it gives a " New_Line_automatic".
    print("*"*(2*i-1), end ="")      #(end = ""):- It is a Python Arrgument , it gives a " New_Line_automatic".
    print(" ")