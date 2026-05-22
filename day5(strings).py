Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#strings
s='python'
type(s)
<class 'str'>
s="python"
type(s)
<class 'str'>
s=''
s
''
a='python'
id(a)
1798214172320
a=a+' lang'

a
'python lang'
id(a)
1798216255984
fname='abc'
lname='xyz'
fname+lname
'abcxyz'
fname*10
'abcabcabcabcabcabcabcabcabcabc'
'*'*30
'******************************'
'-*-'*30
'-*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*--*-'
names='niha pavitra sreeja geetha sravani sri mouni'
names[0]
'n'
names[2]
'h'
names[7]
'v'
names[9]
't'
names[-1]
'i'
names[-6]
' '
names[-9]
's'
names
'niha pavitra sreeja geetha sravani sri mouni'
names[0:8:1]
'niha pav'
names[:8]
'niha pav'
names[9:16]
'tra sre'
names[17:22]
'ja ge'
names[17:23]
'ja gee'
names[-7:]
'i mouni'
names[-16:-8]
'ravani s'
names[::-1]
'inuom irs inavars ahteeg ajeers artivap ahin'
names[-1:-8:-1]
names[::2]
SyntaxError: multiple statements found while compiling a single statement
names[::2]
'nh air reageh rvn r on'
l='niharika pavitra sreeja geethanjali sravani srinidhi mounika'.split()
l
['niharika', 'pavitra', 'sreeja', 'geethanjali', 'sravani', 'srinidhi', 'mounika']
l=l[::-1]
l
['mounika', 'srinidhi', 'sravani', 'geethanjali', 'sreeja', 'pavitra', 'niharika']
' '.join(l)
'mounika srinidhi sravani geethanjali sreeja pavitra niharika'
'niharika pavitra sreeja geethanjali sravani srinidhi mounika'
'sreeja' in names
SyntaxError: multiple statements found while compiling a single statement
'niharika pavitra sreeja geethanjali sravani srinidhi mounika'
'niharika pavitra sreeja geethanjali sravani srinidhi mounika'
'sreeja' in names
True
'niharika' in names
False
'prince' not in names
True
'charan' in names
False
'varun' not in names

True
len(names)
44
sorted(names)
[' ', ' ', ' ', ' ', ' ', ' ', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'e', 'e', 'e', 'e', 'g', 'h', 'h', 'i', 'i', 'i', 'i', 'i', 'j', 'm', 'n', 'n', 'n', 'o', 'p', 'r', 'r', 'r', 'r', 's', 's', 's', 't', 't', 'u', 'v', 'v']
ord('a')
97
ord('0')
48
ord('A')
65
chr(99)
'c'
char(255)
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    char(255)
NameError: name 'char' is not defined. Did you mean: 'chr'?
chr(255)
'ÿ'
chr(200)
'È'
chr(150)
'\x96'
chr(100)
'd'
chr(50)
'2'
names
'niha pavitra sreeja geetha sravani sri mouni'
max(names)
'v'
min(names)
' '
names='Niharika Pavitra Sreeja'
names
'Niharika Pavitra Sreeja'
names.upper()
'NIHARIKA PAVITRA SREEJA'
names.lower()
'niharika pavitra sreeja'
l='niharika pavitra sreeja'
l.capitalize()
'Niharika pavitra sreeja'
l.title()
'Niharika Pavitra Sreeja'
names.swapcase()
'nIHARIKA pAVITRA sREEJA'
"STRAẞEMÁLAGAÅngströmCafé".casefold()
'strassemálagaångströmcafé'
names
'Niharika Pavitra Sreeja'
names.center(50,'-')
'-------------Niharika Pavitra Sreeja--------------'
names.center(30,'*')
'***Niharika Pavitra Sreeja****'
names.center(40,'.')
'........Niharika Pavitra Sreeja.........'
names.ljust(30,'-')
'Niharika Pavitra Sreeja-------'
names.rjust(30,'-')
'-------Niharika Pavitra Sreeja'
'5'.zfill(5)

'00005'
'23'.zfill(5)
'00023'
'2345'.zfill(5)
'02345'
'3245678'.zfill(2)
'3245678'
names
'Niharika Pavitra Sreeja'
names.find('N')
0
names.find('i')
1
names.find('v')
11
names.find('z')
-1
names.rfind('i')
12
names.rfind('a')
22
names.index('a')
3
names.rindex('a')
22
names.index('z')
Traceback (most recent call last):
  File "<pyshell#95>", line 1, in <module>
    names.index('z')
ValueError: substring not found
names.count('a')
5
names.count(' ')
2
names.count('i')
3
names.count('b')
0
>>> names
'Niharika Pavitra Sreeja'
>>> names.replace('a','1')
'Nih1rik1 P1vitr1 Sreej1'
>>> names.replace('i','0')
'N0har0ka Pav0tra Sreeja'
>>> names.replace('Pavitra','sravani')
'Niharika sravani Sreeja'
>>> names.replace('Sreeja','')
'Niharika Pavitra '
>>> names.remove('a')
Traceback (most recent call last):
  File "<pyshell#105>", line 1, in <module>
    names.remove('a')
AttributeError: 'str' object has no attribute 'remove'
>>> names
'Niharika Pavitra Sreeja'
>>> names
'Niharika Pavitra Sreeja'
>>> names.replace('aeiou','12345')
'Niharika Pavitra Sreeja'
>>> maketrans('aeiou','12345')
Traceback (most recent call last):
  File "<pyshell#109>", line 1, in <module>
    maketrans('aeiou','12345')
NameError: name 'maketrans' is not defined
>>> names.maketrans('aeiou','12345')
{97: 49, 101: 50, 105: 51, 111: 52, 117: 53}
>>> names.translate(names.maketrans('aeiou','12345'))
'N3h1r3k1 P1v3tr1 Sr22j1'
