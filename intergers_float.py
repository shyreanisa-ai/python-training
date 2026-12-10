num1='1000'
num2='2000' 
#convert to intergers
num1=int(num1)
num2=int(num2)
total=num1+num2
print(total)

num3=1234.5678
num4=int(num3)
print(num4)

num5=round(num3)
print(num5)

#decimals
num5=round(num3,3)
print(num5)



#566 to 56.6
num6=566
num7=float(num6)
print(num7)
#convert to str slice and concat
num8=str(num6)
print(type(num8))

#56.6 "56"+'.'+'6'
num9=num8[0:2]+'.'+num8[2]
print(num9)
num9=float(num9)
print(type(num9))