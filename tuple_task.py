#create a new file tuples_task.py
#1. numbers = (10, 20, 30, 40, 50)Add 60 to the end,Replace 30 with 35.
numbers=(10,20,30,40,50,)
print(numbers)

#add60 to the end
numbers=list(numbers)
print(type(numbers))
numbers.append(60)
print(numbers)
#replace 30 with 35
numbers[2]=(35)
print(numbers)
#convert to tuple
numbers=tuple(numbers)
print(type(numbers))
print(numbers)
#2. values = (15, 5, 30, 25, 10) arrange the elements in ascending order.
values=(15,5,30,25,10)
print(values)

values=list(values)
print(type(values))
#arrange in ascending order
values.sort()
print(values)
values=tuple(values)
print(type(values))
print(values)
#3. fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
fruits=("apple","banana","cherry","banana","mango","banana")
print(fruits)
#Count occurrences of "banana",Remove all occurrences of "banana".
x=fruits.count('banana')
print(x)#count occurences

fruits=list(fruits)
print(type(fruits))
print(fruits)
fruits.remove('banana')
fruits.remove('banana')
fruits.remove('banana')
print(fruits)

#4. names = ("Alice", "Bob", "Charlie", "David") Reverse the order of elements using sort method.
names = ("Alice", "Bob", "Charlie", "David") 
names=list(names)
print(type(names))
names.sort(reverse=True)
print(names)
names=tuple(names)
print(type(names))
print(names)
#5. colors = ("red", "blue", "green")add "yellow" at index 1,Extend with ["purple", "orange"]
colors=("red","blue","green")
colors=list(colors)
print(type(colors))
colors.insert(1,"yellow")
print(colors)
y=("purple","orange")
colors.extend(y)
print(colors)
colors=tuple(colors)
print(type(colors))


