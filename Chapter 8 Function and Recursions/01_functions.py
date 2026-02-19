# Function Definition:-
#  The part the containing the exact set of instruction which are executed during the function call.

#Syntax of FUnction :-
def avg ():
    a = int(input("Enter a NUMBERS : "))
    b = int(input("Enter a NUMBERS : "))
    c = int(input("Enter a NUMBERS : "))
    average = round((a + b + c) / 3)   
    print(average)
    if(average / 2 == 0):
        print("Average is a Even_Number")
    else:
        print("Average is a Odd_Number")
        
avg ()               # IN this step calling Function.                         
print("Thanks")

# Types of Functions in PYTHON.:- " TWO Types of Functions in Python. "

#1. Built in Functions.  (""Already present in python. "")
# Example:-
# len(),print(),range(), reverse() etc.

#2. User define functions. ("" Define by the users. "")
#Example:-
# fun():, my_fun():, etc *we define by the user.* 