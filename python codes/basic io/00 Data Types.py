
a = "subodh"

print(f"{a} is {type(a)}")

a = 2

print(f"{a} is {type(a)}")

a = 89.45

print(f"{a} is {type(a)}")

a = True

print(f"{a} is {type(a)}")

a = False

print(f"{a} is {type(a)}")

a = None

print(f"{a} is {type(a)}")

# [ "" / 0 / false ] all are valid data types so we require none (like null in js)


# some pythonic ehheheheh

x = int(input("enter  a nymebre"))
if isinstance(x, int):
  print("It's an integer!")
else:
  print("It's not an integer!")




  #  python doesnt have ==== but is 
  # is for exact comparison and == for value comparison

  # dynamicaly typed = you dont have to declare variables (no declaration shit like C) (types checkd: in runtime, ie while the program is actively running  ) 
  # statically typed = you have to declare that while writing code ( compile time check, before the program even stars to run )
  # Strongly typed means a language strictly enforces data types and refuses to mix incompatible ones (like adding text to a number), get lost JS





# • Mutable types: Lists, dictionaries, and sets can be modified in place (such as appending an item to a list or updating a dictionary value).
# • Immutable types: Numbers (int, float), strings, and tuples cannot be altered directly; attempting to modify an item in a tuple or string raises an error or produces a new object