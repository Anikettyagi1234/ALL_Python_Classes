a = 5
t = type(a) #class <int>
print(t)

b = 4.9
d = type(b) #class <float>
print(d)
e  = "Aniket"
r = type(e) #class <string>
print(r)

# Change a DataTYPEs():

a = 5.9          # a is convert into "Float" Type to "int" Type.
b = int(a)
t = type(b)
print(t)

a = 345          # a is convert into "int" Type to "string"  Type.
b = str(a)
t = type(b)
print(t)

# Type(conversion) in simple_way.
t = 234
print(type(t))
t = str(234)
print(type(t))
t = float(234)
print(type(t),t)
print(70 + float("100.50"))     #***********************


print(str(100) + str(50))



