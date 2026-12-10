fruits=['Banana','Apple','Mango','Pineapple','Grapes']
print(type(fruits))

#ordered
print(fruits[2])

#slicing[start_index:end_index+1]
print(fruits[1:3])

#display'  'mango','pinapple','grapes'
print(fruits[2:5])

#updating items in a list
fruits[2]='oranges'
print(fruits)

#counting the number of itemsin a list
print(len(fruits))

#in is used to check for the membership of the return boolean(confirms wether true or false to check if its in the list)
print('Apple' in fruits)


numbers=[10,20,30,40,50]
numbers.append(60)
numbers.insert(1,70)
print(numbers)

numbers.pop(3)
numbers.remove(40)
print(numbers)