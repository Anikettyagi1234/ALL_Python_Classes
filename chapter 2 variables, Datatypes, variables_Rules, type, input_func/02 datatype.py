# Only Same_Data_Type are  added  to each other like:-

# (int + int) , (string + string), (Float + float):-  "It is a True Statements"

a = 1                       # a is a integer.
b = 1.22                    # b is a float datatype.
c = False                   # c is a bollen data type variable.
d = "Aniket"                # d is a string datatype  variable.
e = None                    # e is none type variabe.


# num_char = len(input("Enter your name : "))
# print("You name are " + num_char + " characters")   # O/P:- It show Errors ( b/c different Data_TYPE are not added each other)


num_char = len(input("Enter your name : "))
new_char = str(num_char)
print("Your name are " + new_char + " characters")     # 0/p:- Your name are 6 characters