# Relational operators == Conditional opterators.(Both are Sames)

#1.
# == : equals operator.
#  >= : greater than / equal to.
# <= : less than / equal to.  etc.....

# Logical operators :-

#  and_true  if both operators are true else false.
#  or_true  if at least one operators is true  or else false.
#  not _ inverts true into false & false into true.


print("Welcome to the PollerCoaster! ")

height = int(input(" Enter Your Heigth in cm :- "))
bill = 0

if height >= 120 :
    print(" ok , YOU can Ride Rollercoaster and Enter Your Age ")
    age = int(input("Enter Your Age :-"))
    if age <= 12:
        bill = 5
    if 12 < age < 18:
        bill = 7 
    if 18 < age :
        bill = 12
    if 45 <= age <= 55:
        bill = 0
        print(" Everything is ok to be going . Have a Free Ride on us. ")
        
    Photo = input("Do You want a photo taken? Y or N :- ")
    if Photo == "Y":
        bill += 3

    print(f" Your Total_bill is ${bill}.")

else:
    print("ok, You can NOt Ride Rollercoaster ")
