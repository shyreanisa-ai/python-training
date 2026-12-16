fruits=('apples','pineapple','guava','grapes','banana')
print(type(fruits))
print(fruits[3])
print(fruits[1:4])#slicing

#change banana
fruits=list(fruits)#convert
print(type(fruits))
#modifying
fruits[4]='lemon'
print(fruits)

#convert to tuple()
fruits=tuple(fruits)
print(type(fruits))

#add watermelon
fruits=list(fruits)
print(type(fruits))
fruits.append('watermelon')
print(fruits)
fruits=tuple(fruits)
print(type(fruits))
print(fruits)


days=("monday","tuesday","wednesday","thursday","friday","saturday","sunday")
print(days[2])#wednesday
print(len(days))#lenth
#replace thursday to thur
days=list(days)#convert to list for it to be mutable
print(type(days))
days[3]='thur'#change the name
print(days)
days=tuple(days)#convert to tuple
print(type(days))
print(days)#result