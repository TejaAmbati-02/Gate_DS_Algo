# DRY -> Don't Repeat Yourself

def hello_func():
    pass

print(hello_func)

print(hello_func())

def hello_func():
    print("Hello Function!!")

print(hello_func)

hello_func()


def hello_func():
    return "Hello Function!!"

print(hello_func)
print(hello_func())
print(hello_func().upper())

def hello_func(greeting):
    return "{} function".format(greeting)

print(hello_func(greeting="Hi"))

def hello_func(greeting, name = "You"):
    return "{}, {}".format(greeting, name)

print(hello_func("Hi"))
print(hello_func("Hi", "Corey"))


def student_info(*args, **kwargs):
    print(args) # Tuple
    print(kwargs) # Dictionary

student_info("Math", "Art", name='John', age=35)

courses = ['Math', 'Art']
info = {'name': 'John', 'age': 35}

student_info(courses, info)
student_info(*courses, **info)



month_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def is_leaf(year):
    """ Return True if the given year is a leaf """
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)



def days_in_month(year, month):
    """ Return number of days in that month in the year """
    if not 1 <= month <= 12:
        return 'Invalid Month'

    if month == 2 and is_leaf(year):
        return 29
    return month_days[month]

print(is_leaf(2017))
print(days_in_month(2017, 2))
print(is_leaf(2020))
print(days_in_month(2020, 2))
