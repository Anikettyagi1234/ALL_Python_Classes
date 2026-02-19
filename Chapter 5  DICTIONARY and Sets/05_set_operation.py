# SET{} Operatinos are :-
a = {1, 2, 45, "Aniket"}

#1. find out "length of set{}".
print(len(a))

#2. .remove(Element)
a = {1, 2, 45, "Aniket"}
a.remove(2)
print(a)

#3. .clear()
a = {1, 2, 45, "Aniket"}      # o/p: None
print(a.clear())

#4. .union(Element)
a = {1, 2, 45, "Aniket"}
print(a.union({111}))

#OR 
s1 = {1, 2, 3}
s2 = {4, 5, 6}
print(s1.union(s2))          # print a new set = {1, 2, 3, 4, 5, 6}

#5. intersection()
s1 = {1, 2, 3}
s2 = {1, 4, 5, 6, 3, 2}
print(s1.intersection(s2))    # Given a Common value {2, 3, 1} or {1, 2, 3} etc.

#6. .pop()
a = {1, 2, 45, 67}
a.pop()           
print(a)


