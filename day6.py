Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
names='niharika pravitra nabiha sreeja srinidhi'
names
'niharika pravitra nabiha sreeja srinidhi'
names.aplit
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    names.aplit
AttributeError: 'str' object has no attribute 'aplit'. Did you mean: 'split'?
names.split()
['niharika', 'pravitra', 'nabiha', 'sreeja', 'srinidhi']
names.split(' ',2)
['niharika', 'pravitra', 'nabiha sreeja srinidhi']
names.rsplit(' ',2)
['niharika pravitra nabiha', 'sreeja', 'srinidhi']
names
'niharika pravitra nabiha sreeja srinidhi'
names.partition(' ')
('niharika', ' ', 'pravitra nabiha sreeja srinidhi')
'1.python.png'.partition('.')
('1', '.', 'python.png')
'1.python.png'.rpartition('.')
('1.python', '.', 'png')
names
'niharika pravitra nabiha sreeja srinidhi'
names.split()
['niharika', 'pravitra', 'nabiha', 'sreeja', 'srinidhi']
l=['niharika', 'pravitra', 'nabiha', 'sreeja', 'srinidhi']
''.join(l)
'niharikapravitranabihasreejasrinidhi'
'niharika-pravitra-nabiha-sreeja-srinidhi'
'niharika-pravitra-nabiha-sreeja-srinidhi'
','.join(l)
'niharika,pravitra,nabiha,sreeja,srinidhi'
h='      XXXXx XXXXXXXXXXX        '
h.strip()
'XXXXx XXXXXXXXXXX'
h.lstrip()
'XXXXx XXXXXXXXXXX        '
h.rstrip()
'      XXXXx XXXXXXXXXXX'
'heello'.encode()
b'heello'
b'heello'.decode()
'heello'
text="hello 🙂"
text.encode()
b'hello \xf0\x9f\x99\x82'
b'Hello \xf0\x9f\x99\x82'.decode()
'Hello 🙂'
'python'.startswith('p')
True
'python.py'.endswith('.py')
True
'sdfg'.isalpha()
True
'sowm123'.isalpha()
False
'123dsfghj'.isalnum()
True
'23456'.isalnum()
True
'dfghjk'.isalnum()
True
'dfg    345678'.isalnum()'
SyntaxError: unterminated string literal (detected at line 1)
'dfg    345678'.isalnum()
False
l=text.encode()
l.decode()
'hello 🙂'
'rghj'.islower()
True
'Tdffghj'.islower()
False
'ERTYU'.isupper()
True
'    '.isspace()
True
'     j     '.isspace()
False
'Dfhgjk Hfghkj'.istitle()
True
'myvar'.isidentifier()
True
'my@@@var'.isidentifier()
False
'45678'.isdecimal()
True
'5678'.isdigit()
True
'5657'.isnumeric()
True
l=[1,2,3,4,5]
l
[1, 2, 3, 4, 5]
l=['fdgh',1,12.3,[1,2],(1,2),True,{1:1},{1,2,3},None]
l
['fdgh', 1, 12.3, [1, 2], (1, 2), True, {1: 1}, {1, 2, 3}, None]
l=[1,1,1,1,1]
l
[1, 1, 1, 1, 1]
a=[1,2,3,4]
b=[7,8,9]
a+b
[1, 2, 3, 4, 7, 8, 9]
a*b
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    a*b
TypeError: can't multiply sequence by non-int of type 'list'
a*10
[1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4]
l=['niharika', 'pravitra', 'nabiha', 'sreeja', 'srinidhi']
l[0]
'niharika'
l[1]
'pravitra'
l[2]
'nabiha'
l[3]
'sreeja'
l[4]
'srinidhi'
l[5]
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    l[5]
IndexError: list index out of range
l[-1]
'srinidhi'
l[-2]
'sreeja'
l
['niharika', 'pravitra', 'nabiha', 'sreeja', 'srinidhi']
l[:3]
['niharika', 'pravitra', 'nabiha']
l[3:]
['sreeja', 'srinidhi']
l[::-1]
['srinidhi', 'sreeja', 'nabiha', 'pravitra', 'niharika']
l
['niharika', 'pravitra', 'nabiha', 'sreeja', 'srinidhi']
l[-4:-2]
['pravitra', 'nabiha']
l[::2]
['niharika', 'nabiha', 'srinidhi']
l[1::2]
['pravitra', 'sreeja']
'sreeja' in l
True
'charan' not in l
True
l=[]
l=list()
l=['niharika', 'pravitra', 'nabiha', 'sreeja', 'srinidhi']
id(l)
2401648938432
l[0]
'niharika'
l[0]="geethanjali"
l
['geethanjali', 'pravitra', 'nabiha', 'sreeja', 'srinidhi']
id(l)
2401648938432
l.append('sravani')
l
['geethanjali', 'pravitra', 'nabiha', 'sreeja', 'srinidhi', 'sravani']
l.insert(1,'saniya')
l
['geethanjali', 'saniya', 'pravitra', 'nabiha', 'sreeja', 'srinidhi', 'sravani']
l.extend(['charan','dhanush','sahil'])
l
['geethanjali', 'saniya', 'pravitra', 'nabiha', 'sreeja', 'srinidhi', 'sravani', 'charan', 'dhanush', 'sahil']
l.remove('sahil')
l.pop()
'dhanush'
l.pop(0)
'geethanjali'
l
['saniya', 'pravitra', 'nabiha', 'sreeja', 'srinidhi', 'sravani', 'charan']
l.pop(2)
'nabiha'
l
['saniya', 'pravitra', 'sreeja', 'srinidhi', 'sravani', 'charan']
l.pop()
'charan'
l.pop()
'sravani'
l
['saniya', 'pravitra', 'sreeja', 'srinidhi']
del l[0]
l
['pravitra', 'sreeja', 'srinidhi']
l.clear()
l
[]
l=['geethanjali', 'saniya', 'pravitra', 'nabiha', 'sreeja', 'srinidhi', 'sravani', 'charan', 'dhanush', 'sahil']
l.sorted()
Traceback (most recent call last):
  File "<pyshell#105>", line 1, in <module>
    l.sorted()
AttributeError: 'list' object has no attribute 'sorted'. Did you mean: 'sort'?
sorted(l)
['charan', 'dhanush', 'geethanjali', 'nabiha', 'pravitra', 'sahil', 'saniya', 'sravani', 'sreeja', 'srinidhi']
max(l)
'srinidhi'
min(l)
'charan'
len(l)
10
l
['geethanjali', 'saniya', 'pravitra', 'nabiha', 'sreeja', 'srinidhi', 'sravani', 'charan', 'dhanush', 'sahil']
l.index('saniya')
1
l.index('z')
Traceback (most recent call last):
  File "<pyshell#112>", line 1, in <module>
    l.index('z')
ValueError: list.index(x): x not in list
>>> l.count('saniya')
1
>>> l
['geethanjali', 'saniya', 'pravitra', 'nabiha', 'sreeja', 'srinidhi', 'sravani', 'charan', 'dhanush', 'sahil']
>>> l.sort()
>>> l
['charan', 'dhanush', 'geethanjali', 'nabiha', 'pravitra', 'sahil', 'saniya', 'sravani', 'sreeja', 'srinidhi']
>>> l.reverse()
>>> l
['srinidhi', 'sreeja', 'sravani', 'saniya', 'sahil', 'pravitra', 'nabiha', 'geethanjali', 'dhanush', 'charan']
>>> 1=[1,2,3]
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
>>> l=[1,2,3]
>>> m=l
>>> m.append(12)
>>> m
[1, 2, 3, 12]
>>> l
[1, 2, 3, 12]
>>> n=l.copy()
>>> n.append(10)
>>> n
[1, 2, 3, 12, 10]
>>> l
[1, 2, 3, 12]
