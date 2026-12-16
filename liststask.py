#create a new file list_task.py
#trainees = ["John", [2, ["James","Mary"]]]
#1. Display 2 from the list.
trainees=["John",[2,["James","Mary"]]]
trainees.pop(trainees[1][1][0])
print(trainees)
#2. Output James  from the list.

#3. Using a method add 56 at the end of the list.
trainees.append(56)
print(trainees)
#4. Using a method add the name Mike between James and Mary
#5. Change the value of 2 to 8
trainees[1]="8"
print(trainees)
#6. Remove John and Mary from the list.
trainees.remove('John')
print(trainees)
#7. Using a function, determine the length of the list
print(len(trainees))
#Attempt questions in the link below. Whether you get the
