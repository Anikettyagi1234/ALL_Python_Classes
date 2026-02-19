# Find out Greatest 3 numbers by useing a Function .

def greatest(a, b, c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c

a = int(input("Enter a no. "))
b = int(input("Enter a no. "))
c = int(input("Enter a no. "))
 
print(greatest(a, b, c))
