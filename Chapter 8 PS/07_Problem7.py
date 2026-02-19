# write a progamm function to remove a given word from a list and strip it at same time .  


def rem( l, word):
    n = 0
    for item in l:
        if not (item == word):
            n.append(item.strip(word))
    return n


l = ["Aniket", "mann", "Nikhel"]
m = l.upper()
word = input("Enter a word :- ")
print(f"new list :- {rem(l,word)}")