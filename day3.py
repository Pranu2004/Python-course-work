Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
s='python'
s="pythn"
s='''xfdghhjkl'''
s=""'dfghjkl;'""
type(s)
<class 'str'>
s
'dfghjkl;'
l=[]
l=[1,2,3,4,4]
l
[1, 2, 3, 4, 4]
type(l)
<class 'list'>
l={4567,546,3245,234,3452,3,6}
l
{546, 3, 6, 4567, 234, 3452, 3245}
s=set()
type(s)
<class 'set'>
type(l)
<class 'set'>
d={'name':'niharika','course':'pfs','batch':53}
d
{'name': 'niharika', 'course': 'pfs', 'batch': 53}
d=None
type(d)
<class 'NoneType'>
a=False
True
True
##day3
a=10
float(a)
10.0
complex(a)
(10+0j)
str(a)
'10'
list(a)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
tuple(a)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    tuple(a)
TypeError: 'int' object is not iterable
set(a)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    set(a)
TypeError: 'int' object is not iterable
dict(a)
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    dict(a)
TypeError: 'int' object is not iterable
bool(a)
True
bool(0)
False
b=12.3
int(b)
12
str(b)
'12.3'
complex(b)
(12.3+0j)
list(b)
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    list(b)
TypeError: 'float' object is not iterable
tuple(b)
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    tuple(b)
TypeError: 'float' object is not iterable
set(b)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    set(b)
TypeError: 'float' object is not iterable
dict(b)
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    dict(b)
TypeError: 'float' object is not iterable
bool(b)
True
c=3+5j
int(c)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    int(c)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
float(c)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    float(c)
TypeError: float() argument must be a string or a real number, not 'complex'
str(c)
'(3+5j)'
list(c)
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    list(c)
TypeError: 'complex' object is not iterable
tuple(c)
Traceback (most recent call last):
  File "<pyshell#46>", line 1, in <module>
    tuple(c)
TypeError: 'complex' object is not iterable
set(c)
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    set(c)
TypeError: 'complex' object is not iterable
dict(c)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    dict(c)
TypeError: 'complex' object is not iterable
bool(c)
True
s = 'python'
int(s)
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    int(s)
ValueError: invalid literal for int() with base 10: 'python'
float(s)
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    float(s)
ValueError: could not convert string to float: 'python'
complex(s)
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    complex(s)
ValueError: complex() arg is a malformed string
list(s)
['p', 'y', 't', 'h', 'o', 'n']
tuple(s)
('p', 'y', 't', 'h', 'o', 'n')
set(s)
{'t', 'y', 'p', 'h', 'o', 'n'}
dict(s)
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    dict(s)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
bool(s)
True
s='10'
int(s)
10
float(s)
10.0
list(s)
['1', '0']
complex(s)
(10+0j)
l=[1,2,3,4,5]
int(l)
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    int(l)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
float(l)
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    float(l)
TypeError: float() argument must be a string or a real number, not 'list'
str(l)
'[1, 2, 3, 4, 5]'
complex(l)
Traceback (most recent call last):
  File "<pyshell#68>", line 1, in <module>
    complex(l)
TypeError: complex() argument must be a string or a number, not list
tuple(l)
(1, 2, 3, 4, 5)
set(l)
{1, 2, 3, 4, 5}
dict(l)
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    dict(l)
TypeError: object is not iterable
Cannot convert dictionary update sequence element #0 to a sequence
bool(l)
True
t=(1,2,3,4,5)
int(t)
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    int(t)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
float(t)
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    float(t)
TypeError: float() argument must be a string or a real number, not 'tuple'
str(t)
'(1, 2, 3, 4, 5)'
complex(t)
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    complex(t)
TypeError: complex() argument must be a string or a number, not tuple
list(t)
[1, 2, 3, 4, 5]
set(t)
{1, 2, 3, 4, 5}
dict(t)
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    dict(t)
TypeError: object is not iterable
Cannot convert dictionary update sequence element #0 to a sequence
bool(t)
True
s={1,2,3,4,5}
int(s)
Traceback (most recent call last):
  File "<pyshell#83>", line 1, in <module>
    int(s)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'set'
float(s)
Traceback (most recent call last):
  File "<pyshell#84>", line 1, in <module>
    float(s)
TypeError: float() argument must be a string or a real number, not 'set'
complex(s)
Traceback (most recent call last):
  File "<pyshell#85>", line 1, in <module>
    complex(s)
TypeError: complex() argument must be a string or a number, not set
str(s)
'{1, 2, 3, 4, 5}'
list(s)
[1, 2, 3, 4, 5]
tuple(s)
(1, 2, 3, 4, 5)
dict(s)
Traceback (most recent call last):
  File "<pyshell#89>", line 1, in <module>
    dict(s)
TypeError: object is not iterable
Cannot convert dictionary update sequence element #0 to a sequence
bool(s)
True
d={1:1,2:2,3:3,4:4,5:5}
int(d)
Traceback (most recent call last):
  File "<pyshell#92>", line 1, in <module>
    int(d)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'dict'
float(d)
Traceback (most recent call last):
  File "<pyshell#93>", line 1, in <module>
    float(d)
TypeError: float() argument must be a string or a real number, not 'dict'
complex(d)
Traceback (most recent call last):
  File "<pyshell#94>", line 1, in <module>
    complex(d)
TypeError: complex() argument must be a string or a number, not dict
str(d)
'{1: 1, 2: 2, 3: 3, 4: 4, 5: 5}'
list(d)
[1, 2, 3, 4, 5]
tuple(d)
(1, 2, 3, 4, 5)
set(d)
{1, 2, 3, 4, 5}
bool(d)
True
s=True
int(s)
1
float(s)
1.0

complex(s)
(1+0j)
.0
complex(s)
SyntaxError: multiple statements found while compiling a single statement
complex(s)
(1+0j)
str(s)
'True'
list(s)
Traceback (most recent call last):
  File "<pyshell#107>", line 1, in <module>
    list(s)
TypeError: 'bool' object is not iterable
tuple(s)
Traceback (most recent call last):
  File "<pyshell#108>", line 1, in <module>
    tuple(s)
TypeError: 'bool' object is not iterable
set(s)
Traceback (most recent call last):
  File "<pyshell#109>", line 1, in <module>
    set(s)
TypeError: 'bool' object is not iterable
dict(s)
Traceback (most recent call last):
  File "<pyshell#110>", line 1, in <module>
    dict(s)
TypeError: 'bool' object is not iterable
a=10
b=10.2
c='python'
print(a,b,c)
10 10.2 python
print('a=',a,'b=',b,'c=',c)
a= 10 b= 10.2 c= python
print('a=',a,'b=',b,'c=',c,sep='')
a=10b=10.2c=python
print('a=',a,'b=',b,'c=',c,sep='\n')
a=
10
b=
10.2
c=
python
print('a=',a,'b=',b,'c=',c,sep='\t')
a=	10	b=	10.2	c=	python
print('a=',a,'b=',b,'c=',c,sep='\t',end='\n\n')
a=	10	b=	10.2	c=	python

print('a=',a,'b=',b,'c=',c,sep='\t',end='@@@@')
a=	10	b=	10.2	c=	python@@@@
print('a:',a,'b:',b,'c:',c,sep='\t',end='@@@@')
a:	10	b:	10.2	c:	python@@@@
print(f'a: {a}, b: {b}, c:{c}')
a: 10, b: 10.2, c:python
KeyboardInterrupt
<class 'KeyboardInterrupt'>
print(f'a: {a} b: {b} c:{c}')
a: 10 b: 10.2 c:python
print('a= %d b=%f c=%s'%(a,b,c))

a= 10 b=10.200000 c=python
print('a= %d b=%.2f c=%s'%(a,b,c))
a= 10 b=10.20 c=python
print('a = {} b= {} c= {}'.format(a,b,c))
a = 10 b= 10.2 c= python
print('a = {2} b= {0} c= {1}'.format(a,b,c))
a = python b= 10 c= 10.2
name = input()


name=input()
name
name
'name'
name=input()
mounika
name
'mounika'
name = input("Enter the name: ")
Enter the name: sreeja
name
'sreeja'
type(name)
<class 'str'>
age = input("Enter the age: ")
Enter the age: 21
age
'21'
type(age)

<class 'str'>
gpa = float(input("Enter the gpa: "))
Enter the gpa: 8.9
gpa
8.9
type(gpa)
<class 'float'>
'niharika sreeja pavitra mounika sravani'.split()
['niharika', 'sreeja', 'pavitra', 'mounika', 'sravani']
names = input("Enter the names: ").split()
Enter the names: niharika sreeja pavitra mounika sravani
names
['niharika', 'sreeja', 'pavitra', 'mounika', 'sravani']
age = input("Enter the ages: ").split()
Enter the ages: 21 22 21 22 23
age
['21', '22', '21', '22', '23']
age=list(map(float,input("Enter the ages: ").split()))
Enter the ages: 456.7 78.12 23.2 6 91 2 3 
age
[456.7, 78.12, 23.2, 6.0, 91.0, 2.0, 3.0]
<map object at 0x0000022D0A393B50>
SyntaxError: invalid syntax
>>> list(age)
[456.7, 78.12, 23.2, 6.0, 91.0, 2.0, 3.0]
>>> names= tuple(input("ENter the names: ").split())
ENter the names: sdfg rdtfguh tfygu i
>>> names
('sdfg', 'rdtfguh', 'tfygu', 'i')
>>> age=tuple(map(float,input("Enter the ages: ").split()))
Enter the ages: 9 5
>>> age
(9.0, 5.0)
>>> age=tuple(map(int,input("Enter the ages: ").split()))
Enter the ages: 1 2 4
>>> age
(1, 2, 4)
>>> age=set(map(int,input("Enter the ages: ").split()))
Enter the ages: 1 2 3 4
>>> age
{1, 2, 3, 4}
>>> age=set(map(float,input("Enter the ages: ").split()))
Enter the ages: 8 4
>>> age
{8.0, 4.0}
>>> age= set(input().split())
dfghjk tfghjk gjhk
>>> age
{'dfghjk', 'tfghjk', 'gjhk'}
>>> a= eval(input())
[1,2,3,4]
>>> a
[1, 2, 3, 4]
>>> a= eval(input())
a= eval(input())
Traceback (most recent call last):
  File "<pyshell#170>", line 1, in <module>
    a= eval(input())
  File "<string>", line 1
    a= eval(input())
            ^^^^^
SyntaxError: invalid syntax. Did you mean 'not'?
>>> a
[1, 2, 3, 4]
>>> a=eval(input("Enter the dict: "))
Enter the dict: {1:2,2:4,3:6,4:8}
>>> a
{1: 2, 2: 4, 3: 6, 4: 8}
