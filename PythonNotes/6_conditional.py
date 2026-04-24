if (False):
    print("Conditional was True")
else:
    print("Conditional was False")


language = "Python"
if language == "Python":
    print("Language is Python")
else:
    print("No Match")


language = "Java"
if language == "Python":
    print("Language is Python")
else:
    print("No Match")


language = "Java"
if language == "Python":
    print("Language is Python")
elif language == "Java":
    print("Language is Java")
elif language == "JavaScript":
    print("Language is JavaScript")
else:
    print("No Match")


# Comparisons:
# Equal:            ==
# Not Equal:        !=
# Greater Than:     >
# Less Than:        <
# Greater or Equal: >=
# Less or Equal:    <=
# Object Identity:  is

# and
# or
# not

user = 'Admin'
logged_in = True

if user == 'Admin' and logged_in:
    print("Admin Page")
else:
    print("Bad Credentials")

user = 'Admin'
logged_in = False

if user == 'Admin' and logged_in:
    print("Admin Page")
else:
    print("Bad Credentials")



user = 'Admin'
logged_in = False

if user == 'Admin' or logged_in:
    print("Admin Page")
else:
    print("Bad Credentials")


if not logged_in:
    print("Please login")
else:
    print("Welcome")

a = [1,2,3]
b = [1,2,3]
print(a == b)
print(a is b) # is -> check whether ids of 2 objects are same or not
# a is b => id(a) == id(b)
print(id(a))
print(id(b))







# False Values:
    # False
    # None
    # Zero of any numeric type
    # Any empty sequence. For example, '', (), [].
    # Any empty mapping. For example, {}.

condition = False
if condition:
    print('Evaluated to True')
else:
    print('Evaluated to False')

condition = None
if condition:
    print('Evaluated to True')
else:
    print('Evaluated to False')

condition = 0
if condition:
    print('Evaluated to True')
else:
    print('Evaluated to False')

condition = ''
if condition:
    print('Evaluated to True')
else:
    print('Evaluated to False')

condition = ()
if condition:
    print('Evaluated to True')
else:
    print('Evaluated to False')

condition = []
if condition:
    print('Evaluated to True')
else:
    print('Evaluated to False')

condition = {}
if condition:
    print('Evaluated to True')
else:
    print('Evaluated to False')

condition = dict()
if condition:
    print('Evaluated to True')
else:
    print('Evaluated to False')
