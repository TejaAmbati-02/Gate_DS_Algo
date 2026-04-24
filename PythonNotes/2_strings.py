message = "Hello World"
message1 = 'Teja\'s World'
message2= "Teja's World"
message3 = """Bobby's World was a good 
cartoon in the 1990s"""
print(message)
print(len(message))
print(message[0])
print(message[10])
# print(message[11])
print(message[0:5])
print(message[:5])
print(message[6:])
print(message.lower())
print(message.upper())
print(message.count('o'))
print(message.find('o'))
print(message.find('World'))
print(message.find('Universe'))
print(message.replace('World', 'Universe'))

greeting = 'Hello'
name = 'Michael'
message = greeting + ", " + name + '. Welcome!'
print(message)

message = '{}, {}. Welcome!'.format(greeting, name)
print(message)

message = f'{greeting}, {name}. Welcome!'
print(message)

message = f'{greeting}, {name.upper()}. Welcome!'
print(message)

print(dir(name))

print(help(str))
print(help(str.lower))