marks1 = int(input("Enter the marks 1 : "))
marks2 = int(input("Enter the marks 2 : "))
marks3 = int(input("Enter the marks 3 : "))

# Check a Total_Percentage:-

total_percentage =(100*(marks1 + marks2 + marks3 ))/300

if(total_percentage >= 40 , marks1>=33 and marks2 >= 33 and marks3 >=33):
    print("Student is a psses", total_percentage)

else:
    print("You are a failed ",total_percentage)