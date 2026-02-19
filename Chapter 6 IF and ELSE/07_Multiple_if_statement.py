print("Welcome to the PollerCoaster! ")

height = int(input(" Enter Your Heigth in cm :- "))
bill = 0

if height >= 120 :
    print(" ok , YOU can Ride Rollercoaster and Enter Your Age ")
    age = int(input("Enter Your Age :-"))
    if age <= 12:
        bill = 5
        print(" You can Pay $5 ")
    if 12 < age < 18:
        bill = 7
        print(" You can Pay $7 ")
    if 18 < age :
        bill = 12
        print(" You can Pay $12 ")
    Photo = input("Do You want a photo taken? Y or N :- ")
    if Photo == "Y":
        bill += 3
    print(f" Your Total_bill is ${bill}.")

else:
    print("ok, You can NOt Ride Rollercoaster ")


    