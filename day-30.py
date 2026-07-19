#Regular expressions
'''
import re
pattern=r'[A-Z]'
text='Python version 3.13.13'
res=re.match(pattern,text)
print('Match found' if res else 'not matched')


import re
pattern=r'[A-Z]'
text='Python version 3.13.13'
res=re.search(pattern,text)
print(res.group() if res else 'not matched')


import re
pattern=r'[0-9]{2}'
text='Python version 3.13.13'
res=re.findall(pattern,text)
print(res)


import re
pattern=r'[0-9]{2}'
text='Python version 3.13.13'
res=re.finditer(pattern,text)
for i in res:
    print(i.group(),i.start())
    

import re
pattern=r'[0-9]{10}'
text='1234567890'
res=re.fullmatch(pattern,text)
print(res.group() if res else 'not matched')


import re
pattern=r'[0-9]{10}'
text='phone no:1234567890'
res=re.sub(pattern,'************',text)

print(res)


import re
pattern=r'[aeiouAEIOU]'
text='python programming language'
res=re.sub(pattern,'*',text)
print(res)


import re
pattern=r'[,-:]'
text='python,pro-gram:mi,nglan-gu-age'
res=re.split(pattern,text)
print(res)


import re
pattern=r'[0-9]{2}'
text=''
res=re.findall(pattern,text)
print(res)
'''

#form validations








































