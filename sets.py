fruits={'mango','apple','strawberry','oranges','banana'}
print(fruits)
print(type(fruits))
print('oranges' in fruits)#boolean to confirm if true or false

#set methods
#.add()
fruits.add('lemon')
print(fruits)

#.update([iterable])
fruits.update(['cherry','grapes'])
print(fruits)

#.remove()
fruits.remove('apple')
print(fruits)

#discard()
#.clear()
fruits.clear()
print(fruits)


days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
print(days)

#Remove friday and sunday from the set using methods.
days.remove("friday")
days.remove("sunday")
print(days)
#Add them back to the set
days.update(["friday","sunday"])
print(days)

