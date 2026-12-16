#if statements
if 20>10:
    print('20 is greater')



#if else statement
password='Admin12'
correct_password='Admin123'

if correct_password==password:
    print('Access granted')
else:
    print('Access denied')    

#check if a variable temperature is above 30 print too hot otherwise print normal temperature

temperature=67
if temperature >30:
    print('Too hot')  
else:
    print('normal')



#if elif else
#age above 60 old if
#age above 25 adult elif
#age above 14 teenager elif 
#otherwise a child else

age=26
if age>60:
    print('Old')
elif age>25:
    print('Adult')
elif age>14:
    print('Teenager')
else:
    print('Child')            



#check if a variable temperature is above 40 print too hot ,temperature above 25 print normal teperature ,above 15 print warm temperature otherwise cold temperature
#     
temperature=10
if temperature>40:
    print('Too hot')
elif temperature>25:
    print('Normal temperature')
elif temperature>15:
    print('Warm temperature')
else:
    print('Cold temperature')            



     