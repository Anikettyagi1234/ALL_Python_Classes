# Some List methods are:-

#1
a = ["Aniket", "orange", 5 , 78.89, False, "harry"]
a.append("Mann")                                       # AT THE END added the new input in a LIST.
print(a)

#2.
a.insert(1,"Tyagi")                                   
print(a)

#3.
b = [16, 1,3, 40, 15 ,67 , 89, 100]
b.sort()                                 # sorting the LIST in assending order.
print(b)


#4.
b.pop(3)                                  # pop any index value.      OR
print(b)
t = b.pop(3)                               # POP return persent Index Value.
print(t)

#5.
b.reverse()
print(b)


#6.
a.remove(False)
print(a)

#7

b.extend(3)
print(b)