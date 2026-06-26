# Creating variables
u = "first variable"
v = 30
print(u,v)

# Changing type of the variable
w = "String"
print(w)
w = 10
print(w)

# Casting
x = str(3)    # x will be '3'  This will convert the entered numeric value into string data.
y = int(3)    # y will be 3    This will considerate only the number before the comma
z = float(3)  # z will be 3.0  This will convert the integer value into a value with a decimal point.

# Get the type of the variable using the "type()" function
a = "word"
b = 100

print(type(a))
print(type(b))

# Variables name can be set with pascal case, camel case and snake case, but has some rules about it,
# the variables can't begin with a number, for example. Others forms also can be accepted.

MyVariable = "Afonso"
myVariable = "Afonso"
my_variable = "Afonso"

# Many values to multiple variables on the same line
c,d,e = "string", 45, "String"
print(c,d,e)

# You can assign the same value to multiple variables in one line
f = g = h = "Multiple variables, one same value"

# If you have a collection of values in a list, tuple etc. Python allows you to extract the values into variables.
# This is called unpacking.

tools = ("screw driver", "hammer", "clipper")
m, n, o = tools
print(m,n,o)

# Global variables can be used by everyone, both inside of functions and outside.
i = "global variable"

def myfunc():
  print("My " + i)

myfunc()

# Variable with the same name inside the scope of the function but with different value, the variable outside scope
# remains with same value
j = "awesome"

def myfunc():
  j = "fantastic"
  print("Python is " + j)

myfunc()

print("Python is " + j)

# To create a global variable inside a function, you can use the global keyword.
def myfunc():
  global l
  l = "fantastic"

myfunc()

print("Python is " + l)

# Changing the value of a global variable inside a function
k = "awesome"

def myfunc():
  global k
  k = "fantastic"

myfunc()

print("Python is " + k)