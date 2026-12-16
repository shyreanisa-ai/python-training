person={
    'name':'Mike',
    'id':3457689,
    'age':22,
    'city':'kisumu'

}
print(person)
print(type(person))

#we use the key to display values
print(person['name'])

#add it should not exist in the list
person['state']='kenya'
print(person)

#update on existing keys
person['age']=40
print(person)

#add occupation
person['occupation']='Doctor'
print(person)

#update name
person['name']='Jesus'
print(person)

#delete
del person['city']
print(person)


#dictionary methods
#keys()-displays a list of all keys
print(person.keys)
#values()-list of all values
print(person.values())
#items()-a list of tuples of each property
print(person.items())
#.get(key)
print(person['age'])
#.clear()-makes the dictionary empty