# In dictionary two key are same in this case update method take a last key value.
#But
#In case of value are same not updated .

a = {}
name = input("Enter your name : ")
language = input("Enter your favorite language : ")
a.update({name : language})
name = input("Enter your name : ")
language = input("Enter your favorite language : ")
a.update({name : language})
name = input("Enter your name : ")
language = input("Enter your favorite language : ")
a.update({name : language})
name = input("Enter your name : ")
language = input("Enter your favorite language : ")
a.update({name : language})
print(a)