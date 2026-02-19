number = int(input("Enter your number : "))

for i in range (2, number):
    if(number%i) == 0 :
        print("Number is not Prime ")
        break
else:
        print("Number is PRIME ")    