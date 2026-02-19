# Dictinaries Methods :

#1. .items()
Marks = {
    "Aniket": 100,
    "mann": 90,
    "ankit":56
}
print(Marks.items())     # It gives a dictioneries in a "Tuples forms".

#2. .Key()
print(Marks.keys())      # It return(only keys).

#3. .values
print(Marks.values())     # It return (only values ).

#4. .update()
Marks.update({"Aniket": 99, "SHAM": 100})
print(Marks)

#5. .clear()
Marks.clear()               # Gives the Empty Dictionarie.
print(Marks)

#6. Finout a Length of dictionary:
d = { "aniket": 78,
     0: 36
     }
print(len(d))

#7. .get()
print(Marks.get("Aniket2"))   # print() None
print(Marks["Aniket2"])        # return an Error.

