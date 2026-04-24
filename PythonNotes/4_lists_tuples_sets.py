courses = ['History', "Math", 'Physics', "CompSci"]

print(courses)

print(len(courses))

print(courses[0])

print(courses[3])

print(courses[-1])

# print(courses[4])

print(courses[0:2])

print(courses[0:2])

print(courses[:2])

print(courses[2:])

courses.append('Art')
print(courses)

courses.insert(0,'Art')
print(courses)


# courses_2 = ['Art', 'Education']
# courses.insert(0, courses_2)
# print(courses)

# courses.extend(courses_2)
# print(courses)

courses.remove('Math')
print(courses)

popped = courses.pop() # Returns values it popped
print(courses)
print(popped)

courses.reverse()
print(courses)

courses.sort()
print(courses)

nums = [1, 5, 4, 3]
nums.sort()
print(nums)

nums = [1, 5, 4, 3]
nums.sort(reverse=True)
print(nums)

# sort -> inplace , sorted -> new list

sorted_courses = sorted(courses)

print(sorted_courses)

print(min(nums))
print(max(nums))
print(sum(nums))
print(courses.index('CompSci'))
print(courses.index('Art'))
# print(courses.index('ML'))
print(courses.count('Art'))
print('Art' in courses)
print('ML' in courses)

for item in courses:
    print(item)
print("========================")
courses = ['History', "Math", 'Physics', "CompSci"]

for index, item in enumerate(courses):
    print(index, item)
print("========================")
for index, item in enumerate(courses, start=1):
    print(index, item)
print("========================")
course_string = ''

course_string = ' , '.join(courses)
print(course_string)

course_string = ' - '.join(courses)
print(course_string)

new_list = course_string.split(' - ')
print(new_list)

# Tuples -> Cannot Modify -> Immutable

# Mutable
list_1 = ['History', 'Math', 'Physics', 'CompSci']
list_2 = list_1

print(list_1)
print(list_2)

list_1[0] = 'Art'

print(list_1)
print(list_2)


# Immutable
tuple_1 = ('History', 'Math', 'Physics', 'CompSci')
tuple_2 = tuple_1

print(tuple_1)
print(tuple_2)

# tuple_1[0] = 'Art'
#
# print(tuple_1)
# print(tuple_2)

# Sets -> Unordered & No Duplicates
cs_courses = {'History', 'Math', 'Physics', 'CompSci'}

print(cs_courses)

# Optimize for in membership
print('Math' in cs_courses)
print('ML' in cs_courses)

cs_courses = {'History', 'Math', 'Physics', 'CompSci'}
art_courses = {'History', 'Math', 'Art', 'Design'}

print(cs_courses.intersection(art_courses))
print(cs_courses.difference(art_courses))
print(cs_courses.union(art_courses))
print(cs_courses.symmetric_difference(art_courses))

# Empty Lists
empty_list = []
empty_list = list()

# Empty Tuples
empty_tuple = ()
empty_tuple = tuple()

# Empty Sets
empty_set = {} # This isn't right! It's a dict
empty_set = set()



