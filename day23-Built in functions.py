'''
#1
import sys

print(sys.argv)
print()
print(sys.path)
print()
print(sys.version)
sys.exit()

print('End')

#2
import platform

print(platform.sys)
print(platform.release())
print(platform.processor)


#3
import math
print(math.pi)
print(math.e)

print(math.sqrt(16))
print(math.pow(2,3))

print(math.ceil(-12.0000000001))
print(math.ceil(-12.3))
print(math.ceil(-12.6))
print(math.ceil(-12.999999))

print(math.floor(-12.000000001))
print(math.floor(12.3))
print(math.floor(12.6))
print(math.floor(12.99999))

#4
import math
print(math.fabs(-123))
print(math.factorial(6))

print(math.gcd(44,12))
print(math.log(2,2))
print(math.sin(30))
print(math.cos(30))
print(math.tan(30))

print(math.degrees(190))
print(math.radians(190))


#5
import random
print(random.random())
print(random.randint(1,3))
print(random.uniform(1,3))

l = ['python','java','c++','c','html']
print(random.choice(l))
print(random.choices(l,k=2))

print("Before:",l)
random.shuffle(l)
print("After:",l)


#6
import collections

#s='python programming'
s = [1,2,3,4,5,2,4,5,2,5,6,3,2,6,7,6,3,2,1,5,4,2,5,6,6,3,3,6,]
print(collections.Counter(s))

d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)


#7
import collections

d=collections.deque([])
d.append(10)
d.append(20)
d.popleft()
d.append(30)
d.popleft()
d.popleft()
d.append(40)
d.append(50)

print(d)


#8
import collections

d=collections.deque([])
d.appendleft(10)
d.appendleft(20)
d.popleft()
d.appendleft(30)
d.popleft()
d.popleft()
d.appendleft(40)
d.appendleft(50)

print(d)
'''

#9
from itertools import combinations,permutations

print(list(combinations('ABCD', 2)))
print(list(permutations('ABCD', 2)))




