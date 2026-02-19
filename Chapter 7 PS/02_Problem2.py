# write a program to greet all the person name store in a list "l" and which start with "S".
# l = ["Harry", "Aniket", "Sunny", "Sachine", "Rahule"]
#ANSWER:-

l = ["Harry", "Aniket", "Sunny", "Sachine", "Rahule"]
count = 0
for name in l :
    if(name.startswith("S")):
        t = name.count("S")
        print(f"Hello {name} ")