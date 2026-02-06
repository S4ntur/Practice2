# Booleans represent one of two values: True or False.
print(10 > 9)   #True
print(10 == 9)  #False
print(10 < 9)   #False

#Print a message based on whether the condition is True or False:
a = 200
b = 33

if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")

#The bool() function allows you to evaluate any value, and give you True or False in return
print(bool("Hello"))  #True
print(bool(15))       #True

#Almost any value is evaluated to True if it has some sort of content.
bool("abc")
bool(123)
bool(["apple", "cherry", "banana"])

#The following will return False:
bool(False)
bool(None)
bool(0)
bool("")
bool(())
bool([])
bool({})

#isinstance() function, which can be used to determine if an object is of a certain data type:
x = 200
print(isinstance(x, int))