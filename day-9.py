'''
#1
a,b,c=map(int,input().split())
if a==b==c:
    print("Equilateral")
elif a==b or b==c or c==a:
    print("Isosceles")
else:
    print('scalene')

#2
ch=input()
if ch.isalpha():
    if ch.lower() in 'aeiou':
        print('Vowel')
    else:
        print('consonant')
else:
    print('special character')

#4
u=int(input())
if u<=100:
    bill=u*1
elif u<=200:
    bill=(u*1)+((u-100)*2)
else:
    bill=(100*1)+(2*100)+((u-200)*3)
print(bill)
'''
#3 
