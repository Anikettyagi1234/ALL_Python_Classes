a = { 2, 3, 56, "Aniket"}
print(a, type(a))

# Property of SET{} :-
#1. set are "UNORDER".
#2. Set are "Unindexed".
#3. There is no way to Change items in SET{}.
#4. Set cannot Contain a "Duplicate values".

# Methos of Set{} are:-

#1. .add()
s = set()           # Empty Set{}.
s.add(1)
s.add(2)
print(s)

#2.  .clear()
s = {1, 2, 1, 34}
print(s.clear())         # output is 'None'.

#3. .difference_update(*other)
set1 = {1, 2, 3}
set2 = {3, 4, 5}
set1.difference_update(set2)
print(set1)

#4.  .copy()
s = {1,3,45,690}
new_set = s.copy()        # one set{} "copy" into another set{}.
print("new_set is :", new_set)
print(new_set == s)

#5. .difference()
set1 = {1, 2, 3}
set2 = {3, 4, 5}
print(set1.difference(set2))   
#Returns a new set with elemebts in the set that are not in the other set{}. which means
# o/p is : {1,2} are not present in a set2.

#6. .discard()
c = {45, 35, 1, 3}
c.discard(1)
print( c, type(c))

#7. intersection(*other)
print(set1.intersection(set2))   # Return a new set with element commom to the set ansd all other set(s).

#8. issubset()
print({4, 3}.issubset(set2))

#9. .issupetset()
set1 = {3, 4, 5, 6}
set2 = {3,4}
print(set1.issuperset(set2))
print(set2.issuperset(set1))
print(set2.issubset(set1))
#10. .pop()
set1.pop()       # pop a upper value in a set{} "like = 3".
print(set1)