'''
1.
s=lambda x:x*x
print(s(5))

2.
e=lambda x:x%2==0
print(e(6))

3.

max=lambda x,y:x if x>y else y
print(max(6,7))

4.
mul=lambda x,y:x*y
print(mul(2,3))

5.
i=[(5,10),(3,7),(4,5)]
i.sort(key=lambda x:x[1])
print(i)

6.
n=[1,2,3,4,5,6]
r=list(filter(lambda x:x%2==0, n))
print(r)

7.
n=[1,2,4,5]
r=list(map(lambda x:x**2 ,n))
print(r)

8.
w=['hello','world']
u=list(map(lambda x:x.upper(),w))
print(u)

9.
data=[{'name':'pranu','age':23},{'name':'appu','age':22}]
data.sort(key =lambda x:x['age'])
print(data)

10.
s=lambda s:len(s)
print(s('hello'))

11.
c=lambda s:s[0].lower() in 'aeiou'
print(c('banana'))

12.
n=[1,2,3]
r=list(map(lambda x:x+10,n))
print(r)

13.

s=['a','the','lamp','cat']
r=list(filter(lambda x:len(x)>3,s))
print(r)

14.
l=[1,2,3,4]
s=list(map(lambda x:x[0]*x[1],enumerate(l)))
print(s)

15.
from functools import reduce
l=[1,2,3,4]
s=reduce(lambda x,y:x*y,l)
print(s)

17.
l=input().split()
s=sorted(l,key=lambda x:len(x))
print(s)

18.
d=lambda email:email.split('@')[1]
email=input()
print(d(email))

16.
l=list(map(int,input().split()))
r=list(filter(lambda x:x%3==0,l))
print(r)

19.
s=lambda x:x%10
print(s(257))

20.
'''
y=lambda year: (year%400==0) or(year % 4 == 0 and year % 100 != 0) 
print(y(2024))


