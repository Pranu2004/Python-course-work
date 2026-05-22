#class examples (CS)
#simple if 
'''
ch=int(input('enter the batter per: '))
if ch<=20:
        print('Alert:Battery is low')

'''

'''
discount=int(input('enter the discount: '))
price=int(input('enter the price: '))
if discount:
        price == price*(discount/100)
        print("discount applied")
print('price:',price)
'''
#else
'''
data={
        'niharika@gmail.com':'ni@123',
        'charan@gmail.com':'ch@123',
        'pavitra@gmail.com':'pa@123',
}
email=input("enter the email: ")
password=input("enter the password: ")
if data.get(email)==password:
        print("login successful")
else:
        print("login invalid")
'''

'''
import random
otp=random.randint(1001,9999)
print("your otp:",otp)
entered_otp=int(input('enter OTP: '))
if otp==entered_otp:
        print("verified successfully")
else:
        print("Invalid OTP")
'''
#nested if
'''
hr,min=list(map(int,input("enter  the time(HH:MM): ").split(':')))
fare=0
price=350
if 0<=hr<=23 and 0<=min<=59:
        if 8<=hr<=16:
                fare=40
        elif 17<=hr<=23:
                fare=100
        elif 0<=hr<=7:
                fare=150
        print('total fare: ',fare+price)
else:
        print('invalid time')

'''

data={
    'saniya':{'status':True,'python':50,'mysql':80,'flask':85},
    'niharika':{'status':True,'python':90,'mysql':98,'flask':95},
    'charan':{'status':False,'python':None,'mysql':None,'flask':None},
    'surya':{'status':True,'python':40,'mysql':39,'flask':20},
    'pavitra':{'status':True,'python':55,'mysql':48,'flask':62},
    'sreeja':{'status':True,'python':68,'mysql':73,'flask':76},
    }

name =int(input('enter the student name:'))
if name in data:
    print(name,'s Report:')
    if data[name]['status']:
        avg=(data[name]['python']+data[name]['mysql']+data[name]['flask'])/3
        if avg>80:
            print('congrts,well done')
        elif avg>60:
            print('')
