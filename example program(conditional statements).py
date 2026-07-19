'''
num = int(input())

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
'''


'''
n=int(input())
if n%2==0:
        print('even')
else:
        print('odd')

'''

'''
n=int(input())
if n%5==0:
        print('divisible by 5')
else:
        print('not divisible by 5')
'''

'''
n=int(input())
if n%3==0 and n%7==0:
        print('n is divisible by 3 &7')
else:
        print('n is not divisible by 3 &7')
'''

'''
y=int(input())
if y%4==0 and y%100!=0:
        print('leap year')
else:
        print('not a leap year')
'''

'''
n=int(input())
if n>=35:
        print('pass')
else:
        print('fail')
'''
'''
n=int(input())
if n>=100 and n<=999:
        print('3 digit number')
else:
        print('not a 3 digit number')
'''
'''
ch=input()
if ch in "aeiouAEIOU":
        print('vowel')
else:
        print('not a vowel')
'''
'''
a=int(input())
b=int(input())
if a>b:
        print(a, "is greater")
else:
        print(b, "is greater")
'''

'''
n=int(input())
if n==0:
        print('zero')
else:
        print('not a zero')
'''

'''
n=int(input())
if n%10==0:
        print('Multiple of 10')
else:
        print('not a Multiple of 10')
'''

'''
age=int(input())
if age>18:
        print('Eligible to vote')
else:
        print('not Eligible to vote')
'''

'''
n=int(input())
if n>=1 and n<=100:
        print('in range')
else:
        print('not in range')
'''

'''
a=int(input())
b=int(input())
if a==b:
        print('Strings are equal')
else:
        print('Strings are not equal')
'''
'''
t=int(input())
if t>30:
        print('Its hot')
else:
        print('not hot')
'''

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


#9
a,b=map(int,input().split())
if a>b:
    print("a is greater")
else:
    print("b is greater")


#10
a,b=map(int,input().split())
small=min(a,b)
print(small,'is a smaller')


#15
a,b=map(int,input().split())
if a*a == b or b*b==a:
    print(a ,'is sqaure of',b)
else:
    print('not a square')

#16
a=input()
b=input()
if a==b:
    print('strings are equal')
else:
    print('not equal')

#17
n=int(input())
if n%2!=0:
    print("prime number")

#18
n=int(input())
if n>0 & n%2==0:
    print('Positive and even ')
    
#19
n=input()
if n.isupper():
    print('uppercase')
else:
    print('lowercase')

#1
n=int(input())
if n%2==0:
    print('4-digit even number')

#2
ch=input()
if ch.isalpha():
    ch.lower()
    if ch not in 'aeiou':
        print('consonent')
    else:
        print('vowel')

#3
n=int(input())
if n%2==0 and n%3==0:
    print('Divisible by both 2 and 3')
elif n%2==0:3 
    print('Divisible by 2 only')
else:
    print('not divisible by both')

#4
n=int(input())
if n<0 and n%2!=0:
    print("Negative and odd number")
   
#5
s=input()
if s[0].lower() in 'aeiou':
    print('Starts with a vowel')

#6
a,b,c=map(int,input().split())
if a+b>c and a+c>b and b+c>a:
    print('valid triangle')
else:
    print('not a valid triangle')

#7
a,b,c=map(int,input().split())
res=max(a,b,c)
print(res,'is the greatest')

#8
n = int(input())
if n % 100 == 0 and n % 400 == 0:
    print("Century and Leap Year")

#9
ch=input()
if ch.isdigit():
    print('digit')
else:
    print('not a digit')

#10
n=input()
if n==n[::-175
75]:
    print('palindrome')
else:
    print('not a palindrome')

#11
a,b=input().split()
if len(a)>len(b):
    print('first string is longer')
elif len(b)>len(a):
    print('second is longer')

#12
n=int(input())
if n in range(50,100):
    
        if n%5==0:
            print('In range and divisible by 5')
        else:
            print('In range and not divisible by 5')
else:
    print('not in range')

#13
n=input()
if len(n)>=8:
    print('strong password')
else:
    print('weak password')

#14
a,b=map(int,input().split())
sum=a+b
if sum%2==0:
    print('Sum is even')
else:
    print('not a even')

#15
ch = input()
if not ch.isalnum():
    print("Special character")
else:
    print("Not a special character")

#16
t=int(input())
if t<15:
    print('cold')
elif t<=30:
    print('moderate')
else:
    print('hot')

#17
n=int(input())
if n in range(10,55):
    print('in range')
else:
    print('Outside the range')


#19
a,b=map(int,input().split())
if a>b:
    print('first person is older')
elif a<b:
    print('second person is older')
else:
    print('both are same age')

#18
n=int(input())
root=int(n**0.5)
if root*root==n:
    print("perfect square")
else:
    print('not a perfect square')  
'''
#20
angle = int(input())
if angle < 90:
    print("Acute angle")
elif angle == 90:
    print("Right angle")
else:
    print("Obtuse angle")


















    









