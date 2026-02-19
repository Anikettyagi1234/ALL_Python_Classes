#1
a = (1, 5 ,45,False,"Aniket", 6.345,6778 , 45, 45)
no = a.count(45)
print(no)

#2
b = a.index(45)       
print(b)

# Operations with TUPLE.
#1. Cocatenation : Tuples can be cocenation(combine a TWO Tuples) uing "+" operator.

a = (1,2,3,4)
b = (5, 6, 7, 8, 9, 10)
i = a + b
print(i)

#2. Repetition : Tuple can be repeated using a "*" operator.

a = (1,2,3,4)
b = a*2
print(b)

#3. Membership: You can check if an item exist in a tuple  using the "in" Keyword.

a = (1,2,3,4)
b = (3 in a)
print(b)
b = (5 in a)
print(b)

#4. length : "len()" function to get the Length of Tuple.

a = (1,2,3,4)
print(len(a))

#5. Min and Max : Use the "min()" ad "max()" function to get rhe smallest and largest value in a Tuple.

a = (1,2,3,4)
b = min(a)               #Min()
print(b)

a = (1,2,3,8)
b = max(a)               #Max()
print(b)

# "Max() and Min() function Error In THIS Case. "

a = (1,2,3,"Aniket")      #Max() function given a Error because ("str"and "int" ) both are not allowed in a single TUPLE.
b = max(a)               
print(b)

#6. slicing : Tuple support slicing to creat a new tuple from a subset of the orginal.

a = (1,2,3,4)
sliced = a[1:4]
print(sliced)



#7. Unpacking : Tuple can be unpacked into individual variable.

My_tuple = (1, 2, 3, 4)
a, b, c, d = My_tuple 
print(a, b, c, d )
