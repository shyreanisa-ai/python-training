#Questions create a new file
#Convert a float to an integer with an inbuilt function in Python
#temp = 56.8926 to 57
temp=56.8926
#temp=int(56.8926)
print(temp)
temp=round(temp)
print(temp)
#Convert the float below to give the results as follows
#temp = 56.8926 to 56.89 
temp=56.8926
temp=round(temp,2)
print(temp)
#Convert the float below to give the results as follows
#temp = 56.8926 to 56.893 
temp=56.8926
temp=round(temp,3)
print(temp)
#Convert the float below to give the results as follows
#temp=56.8926 to 8.926 
temp=56.8926
temp=str(temp)
print(type(temp))
print(temp[3:7])#8926
temp1=temp[3:7]
temp1=temp1[0]+'.'+temp1[1:4]
print(temp1)

#conert to float
temp1=float(temp1)
print(type(temp1))
#NB: Use string  slice & concatenation, but have result as float 


#conert to 1.234
x=1234.4567
x=str(x)
print(type(x))

x1=x[0:4]
print(x1)#1234

x1=x1[0]+'.'+x1[1:4]#1.234
print(x1)

