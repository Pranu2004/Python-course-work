Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
d={1:1,2:4,3:94:16,5:25,6:36}
SyntaxError: invalid syntax
d={1:1,2:4,3:9,4:16,5:25,6:36}
d.keys()
dict_keys([1, 2, 3, 4, 5, 6])
d.values()
dict_values([1, 4, 9, 16, 25, 36])
d.items()
dict_items([(1, 1), (2, 4), (3, 9), (4, 16), (5, 25), (6, 36)])
len(d)
6
soted(d)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    soted(d)
NameError: name 'soted' is not defined. Did you mean: 'sorted'?
sorted(d)
[1, 2, 3, 4, 5, 6]
max(d)
6
min(d)
1
d.get(7)
d
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36}
d.default(7,0)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    d.default(7,0)
AttributeError: 'dict' object has no attribute 'default'. Did you mean: 'setdefault'?
d.setdefault(7,0)
0
d
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 0}
d.setdefault(8,64)
64
d
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 0, 8: 64}
d.setdefault(6,0)
36
d
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 0, 8: 64}
sorted(d)
[1, 2, 3, 4, 5, 6, 7, 8]
min(d)
1
max(d)
8
#sets
s=set()
s=(9,1,2,4,10,12,4567,123,9,23,12,1,1,1,1,1,1,2,2,2,2)
s
(9, 1, 2, 4, 10, 12, 4567, 123, 9, 23, 12, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2)
s=set()
s
set()
s=set()
s=set()
s=(9,1,2,4,10,12,4567,123,9,23,12,1,1,1,1,1,1,2,2,2,2)
s
(9, 1, 2, 4, 10, 12, 4567, 123, 9, 23, 12, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2)
s=(9,1,2,4,10,12,4567,123,9,23,12,1,1,1,1,1,1,2,2,2,2)
s=set()
s
set()
sorted(s)
[]
s.add(1.1)
s
{1.1}
s.add(1)
s
{1.1, 1}
s.add('string')
s
{1.1, 'string', 1}
s.add(1,2,3)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    s.add(1,2,3)
TypeError: set.add() takes exactly one argument (3 given)
s.add((1,2,3))
s
{1.1, (1, 2, 3), 'string', 1}
s.add(False)
s
{False, 1.1, 1, 'string', (1, 2, 3)}
s.add((1:1,2:1))
SyntaxError: invalid syntax
s.add({1:1,2:1})
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    s.add({1:1,2:1})
TypeError: cannot use 'dict' as a set element (unhashable type: 'dict')
s.add ({1:1,2:1})
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    s.add ({1:1,2:1})
TypeError: cannot use 'dict' as a set element (unhashable type: 'dict')
s.add((2+3j))
s
{False, 1.1, 1, 'string', (1, 2, 3), (2+3j)}
1 in s
True
2 in s
False
1.1 in s
True
1.2 not in s
True
a={1,2,3,4,5,6}
a
{1, 2, 3, 4, 5, 6}
b={2,3,7,8,9,10}
b
{2, 3, 7, 8, 9, 10}
a | b
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
a & b
{2, 3}
a - b
{1, 4, 5, 6}
b-a
{8, 9, 10, 7}
a^b
{1, 4, 5, 6, 7, 8, 9, 10}
a
{1, 2, 3, 4, 5, 6}
[1,2]<a
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    [1,2]<a
TypeError: '<' not supported between instances of 'list' and 'set'
{1,2}<a
True
{1,2,10,11,12}<a
False
{1,2,3,4,5,6,7,8,9}>a
True
{1,2}>a
False
x={1,2}
y={3,4}
x.isdisjoint(y)
True
a.isdisjoint(y)
False
a.intersection(b)
{2, 3}
a.difference(b)
{1, 4, 5, 6}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
sorted(a)
[1, 2, 3, 4, 5, 6]
max(a)
6
min(a)
1
len(a)
6
sum(a)
21
s.add(7)
s.add(80)
a
{1, 2, 3, 4, 5, 6}
s.add(7)
s.add(80)
a.add(80)
a.add(7)
a
{80, 1, 2, 3, 4, 5, 6, 7}
a.update({67,89,10})
>>> a
{1, 2, 3, 4, 5, 6, 7, 67, 10, 80, 89}
>>> a.pop()
1
>>> a.pop()
2
>>> a.clear()
>>> a
set()
>>> a.add(True)
>>> a
{True}
>>> a={1,2,3,4,5,6,7,67,10,80,89}
>>> a.remove(89)
>>> a
{1, 2, 3, 4, 5, 6, 7, 67, 10, 80}
>>> a.discard(89)
>>> a
{1, 2, 3, 4, 5, 6, 7, 67, 10, 80}
>>> #if number is not available it does not through error #discard
>>> a
{1, 2, 3, 4, 5, 6, 7, 67, 10, 80}
>>> b
{2, 3, 7, 8, 9, 10}
>>> a.union(b)
{1, 2, 3, 4, 5, 6, 7, 67, 8, 10, 9, 80}
>>> a
{1, 2, 3, 4, 5, 6, 7, 67, 10, 80}
>>> b
{2, 3, 7, 8, 9, 10}
>>> a.intersection_update(b)
>>> a
{10, 2, 3, 7}
>>> b
{2, 3, 7, 8, 9, 10}
>>> b
{2, 3, 7, 8, 9, 10}
>>> c=b
>>> c.add(100)
>>> c
{2, 3, 100, 7, 8, 9, 10}
>>> b
{2, 3, 100, 7, 8, 9, 10}
>>> d=b.copy()
>>> d
{2, 3, 100, 7, 8, 9, 10}
