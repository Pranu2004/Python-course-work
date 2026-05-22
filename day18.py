'''
add=lambda a,b:a+b
print(add(3,4))


wish = lambda name: f'{name}, welcome to the python'
print(wish('sahil'))

#2
check= lambda num:"even" if num%2==0 else 'odd'
print(check(18))

#1
square=lambda num:num**2
print(square(4))

check=lambda a,b: a if a>b else b
print(check(19,17))
#3

check=lambda a,b: max(a,b)  or a if a>b else b
print(check(19,17))

#10
check=lambda s: len(s)
print(check('hello'))

#11
check=lambda s:'True' if s[0] in 'aeiouAEIOU' else 'False'
print(check('esghdu'))
print(check('tgvgfh'))


check=lambda s:'starts with vol' if s[0] in 'aeiouAEIOU' else 'not start with v'
s=input()
print(check(s))

#18
check=lambda email: email.split('@')[-1]
print(check('pranaya@gmail.com'))
print(check('pranaya@yahoo.com'))

#20
check=lambda year: "leap year" if year%400==0 or (year%4==0 and year%100!=0) else "not a leap year"
print(check(2024))
print(check(2026))

#19 last digit
check=lambda year: year%10
print(check(2024))
print(check(2026))

#list, tuple,set,dict
l=[1,2,3,4,6,6]
res=list(map(lambda i:i**2,l))
print(res)

#8
l=['hello','world','python','lambda']
res=list(map(lambda i:i.upper(),l))
print(res)


l=['hello','world','python','lambda']
res=list(map(lambda i:i.lower(),l))
print(res)

l={'sahil':45,'niha':80,'amulya':65,'pranaya':99}
print(dict(sorted(l.items())))
print(dict(sorted(l.items(),reverse=True)))

#9
l={'sahil':45,'niha':80,'amulya':65,'pranaya':99}
print(dict(sorted(l.items(),key=lambda i:i[1])))
print(dict(sorted(l.items(),key=lambda i:i[1],reverse=True)))

#4
mul=lambda a,b:a*b
print(mul(7,3))

#5
l=[(1,3),(2,1),(4,2)]
l.sort(key=lambda x:x[1])
print(l)
      
#6
e=[1,2,3,4,5,6]
res=list(filter(lambda x:x%2==0,e))
print(res)


#7
l=[1,2,3]
s=list(map(lambda x:x**2,l))
print(s)


#12
l=[1,2,3]
r=list(map(lambda x:x+10,l))
print(r)

#13
l=["a", "the", "lamp", "cat"]
r=list(filter(lambda x:len(x)>3 ,l))
print(r)

#17
l=["car", "elephant", "cat"]
sort=sorted(l,key=lambda x:len(x))
print(sort)

#16
l=[1, 3, 4, 6, 9]
r=list(filter(lambda x:x%3==0,l))
print(r)

#15
from functools import reduce
l=[1, 2, 3, 4]
r=reduce(lambda x,y :x*y,l)
print(r)

#14
l=[1, 2, 3, 4] 
r=list(map(lambda x:x[0] *x[1] , enumerate(l)))
print(r)
'''
