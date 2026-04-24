student = {
    'name': 'John',
    'age': 25,
    'courses': ['Math', 'CompSci']
}

print(student)

print(student.get('name'))
print(student['name'])
print(student['courses'])

student = {
    1: 'John',
    'age': 25,
    'courses': ['Math', 'CompSci']
}
print(student.get(1))

student = {
    'name': 'John',
    'age': 25,
    'courses': ['Math', 'CompSci']
}

# print(student['phone'])
print(student.get('name'))
print(student.get('phone'))

print(student.get('phone', 'Not found'))

student['phone'] = '555-5555'
print(student)
print(student.get('phone'))

print(student.get('phone', 'Not found'))

student['name'] = 'Jane'
print(student)
print(student.get('name'))

print(student.get('name', 'Not found'))

student.update({'name': 'Jane', 'age': 26, 'phone': '555-5555'})
print(student)

del student['age']
print(student)

name = student.pop('name')
print(name)

student = {
    'name': 'John',
    'age': 25,
    'courses': ['Math', 'CompSci']
}

print(len(student))
print(student.keys())
print(student.values())
print(student.items())


for key in student:
    print(key)


for key, value in student.items():
    print(key, value)