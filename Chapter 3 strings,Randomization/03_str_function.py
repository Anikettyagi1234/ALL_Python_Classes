a = "      aniket tyagi  ji  "

# Some String Functions:

#1
print(a.startswith("anik"))

#2
print(a.endswith("ikt"))

#3
print(a.capitalize())      # In this Function capitalize only a starting elphabhate.

#4
print(a.title())          # capitalize the first character of each word in the string.

#5
print(a.find("k"))        # find() function print "k" index value 

#6
print(a.replace("i","e"))

#7
print(a.strip())  # Removing leading and trailing Whitespace.

#8
print(a.lstrip())          # Removing leading Whitespace.

#9
b = a.index("k")           # .index() func. return(index value).
print(b)

#10
print(a.isnumeric())        # isnumeric is use to find out numeric value present in a  Orginal String or not. return (false or True).

#11
print(a.islower())          # IT is use for find out a String in a write small letters or not . return "(false or True)"

#12
print(a.isupper())          # IT is use for find out a String in a write greater letters or not . return "(false or True)"

#13
print(a.split('/'))

#14
print(a.count(" "))    # This is a count only space Present in a String .    

#15
print(a.center(30,"-"))

#16
print(a.upper())

#17
print(a.lower())

