# write a python programm using a function to convert " Celsius to Fahrenhit ". 
# c = 5 * ( f - 32 ) / 9. formula of celsius.

def f_to_c (f):
    return 5 * (f - 32) / 9

f = int(input("Enter a Temperature in Fahernhit : "))

c = f_to_c(f)

print(f"{round(c,2)} celsius. ")   # round():- " It help to reduce a digit after decimal ". like 'round(245.8888,2)= 245.88'