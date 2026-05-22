Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #list of str
>>> input().split()
[]
['[]']
>>> list(map(float,input().split())
...      1 2 3 4
...      
SyntaxError: '(' was never closed
>>> list(map(float,input().split()))
...      
1 2 3 4
[1.0, 2.0, 3.0, 4.0]
>>> list(map(int,input().split()))
...      
1 2 3 4
[1, 2, 3, 4]
>>> tuple(input().split())
...      
tuple(input().split())
('tuple(input().split())',)
>>> tuple(input().split())
...      
adfdeff hgy rdtfgvg juj
('adfdeff', 'hgy', 'rdtfgvg', 'juj')
>>> tuple(map(int,input().split()))
...      
1 2 3 4
(1, 2, 3, 4)
\
tuple(map(float,input().split()))
     
1 2 3 4
(1.0, 2.0, 3.0, 4.0)
set(input().split()))
SyntaxError: unmatched ')'
set(input().split())
gfg ghy hgf
{'hgf', 'gfg', 'ghy'}
set(map(int,input().split())
    1 2 3 4 5
    
SyntaxError: '(' was never closed
set(map(int,input().split()))
    

set()
set(map(int,input().split())
    1 2 3 4 5
    
SyntaxError: '(' was never closed
set(map(int,input().split()))
    
1 2 3 4 5
{1, 2, 3, 4, 5}
set(map(float,input().split()))
    
1 2 3 4
{1.0, 2.0, 3.0, 4.0}
a,b,c=[10,20,30]
    
a
    
10
b
    
20
c
    
30
a,b,c=list(map(int,input("enter the a b c values: ").split()))
    
enter the a b c values: 2 3 4
a
    
2
b
    
3
c
    
4
email,password = input("Enter the email and password: ").split()
    
Enter the email and password: sowmya@codegnan.com  123456
email
    
'sowmya@codegnan.com'
password
    
'123456'
a,b = list(map(float,input("Enter the a and b values: ").split()))
    
Enter the a and b values: 12.3 34.5
a
    
12.3
b
    
34.5
a='fdxtry6yiuhkjnm,34567890#$%^&*(,.<>?'
    
a
    
'fdxtry6yiuhkjnm,34567890#$%^&*(,.<>?'
t=('<>?$%^&*()000,',3546,2+3j)
    
t
    
('<>?$%^&*()000,', 3546, (2+3j))
a=10
    
b=5
    
a+b
    
15
a-b
    
5
a*b
    
50
a/b
    
2.0
a//b
    
2
10/3
    
3.3333333333333335
10//3
    
3
a%b
    
0
2**3
    
8
8**2
    
64
3**3
    
27
a
    
10
b
    
5
a==b
    
False
a!=b
    
True
a>b
    
True
a>=b
    
True
a
    
10
,
    
SyntaxError: invalid syntax
a<=b
    
False
a=40
    
a=a+10
    
a
    
50
a=a+20
    
a
    
70
a+=10
    
a
    
80
a-=30
    
a
    
50
a*=2
    
a
    
100
a//=30
    
a
    
3
a**=3
    
a
    
27
a%=4
    
a
    
3
a/=
    
SyntaxError: invalid syntax
a/=2
    
a
    
1.5
b=20
    
a+=b
    
a
    
21.5
a=6
    
a%2==0 and a%3==0 and a%6==0
    
True
a=12
    
a%2==0 and a%3==0 and a%6==0

True
a=24
a%2==0 and a%3==0 and a%6==0
    
SyntaxError: multiple statements found while compiling a single statement
a=24
    
a%2==0 and a%3==0 and a%6==0
    
True
a=32
    
a%2==0 and a%3==0 and a%6==0
    
False
a=47
    
a%2==0 or a%3==0 or a%6==0
    
False
a%2==0
    
False
not a%2==0
    
True
#str,list,tuple,set,dict
    
'p' in 'python'
    
True
'z' in 'python'
    
False
'i' not in 'python'
    
True
l=[1,2,3,4]
    
4 in l
    
True
2 in l
    
True
9 not in l
    
True
1 not in l
    
False
t=(80,70,60)
    
60 in t
    
True
100 not in t
    
True
s={2,5,7,8,9}
    
7 in s
    
True
15 not in s
    
True
9 not in s
    
False
d={1:1,2:4,3:6,4:8,5:10}
    
6 in d
    
False
4 in d
    
True
d.keys()
    
dict_keys([1, 2, 3, 4, 5])
dict_keys([1, 2, 3, 4, 5])
    
Traceback (most recent call last):
  File "<pyshell#117>", line 1, in <module>
    dict_keys([1, 2, 3, 4, 5])
NameError: name 'dict_keys' is not defined
d=[]
    
'2' in d
    
False
a=[1,2,3,4]
    
b=[1,2,3,4]
    
a==b

True
a is b
    
False
c=a

c
    
[1, 2, 3, 4]
a==c
    
True
a is c
    
True
id(a)
    
1829327810112
id(b)
    
1829329235776
id(c)
    
1829327810112
a is not c
    
False
a is not b
    
True
a
    
[1, 2, 3, 4]
c
    
[1, 2, 3, 4]
d=c
    
id(d)
    
1829327810112
a id d
    
SyntaxError: invalid syntax
a is d
    
True
e=[]
    
e=d
    
id(e)
    
1829327810112
a is e
    
True
10&11
    
10
7&13
    
5
7 | 13
    
15
7^13
    
10
8<<1
    
16
16<<1
    
32
8>>2
    
2
9>>2
    
2
15>>2
    
3
15>>3
    
1
~12
    
-13
~78
    
-79
~12
    
-13
~56
    
-57
~45
    
-46
