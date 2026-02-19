# write a programm to convert a inch to cm using a function.

def inch_to_cm(inch):
    return inch * 2.54


n = int(input("Enter value in  inch :- "))
print(f"The cooresponding value in cms is :- {inch_to_cm(n)}")