#list comprehension 
'''
l=[1,2,2,3,4,5,5,6,12,23,346537,254,14325]
res=list(filter(lambda i:i%2==0,l))
print(res)

l=[1,2,2,3,4,5,5,6,12,23,346537,254,14325]
res=list(map(lambda i:i%2==0,l))
print(res)


l='python programming language'
res=list(filter(lambda i: i in 'aeiouAEIOU',l))
print(res)

l=['operators','control','oops','files','exceptional']
res=list(filter(lambda i:i[0]  in 'aeiouAEIOU',l))
print(res)

l=['operators','control','oops','files','exceptional']
res=list(filter(lambda i:i[0] not in 'aeiouAEIOU',l))
print(res)
'''
data={
    'dell' :{'stock':10,'price':89000},
    'lenova' :{'stock':15,'price':55000},
    'mac' :{'stock':8,'price':120000},
    'hp' :{'stock':12,'price':45000},
    'thinkpad' :{'stock':0,'price':37000},
    }
#res=list(filter(lambda i: data[i] ['stock']==15,data))
#res=list(filter(lambda i: data[i] ['price']>5000,data))
#res=sorted(data)
#res=sorted(data)
#print(res)
'''
res={i:data[i]['price'] for i in data}
l2h=dict(sorted(res.items(),key=lambda i:i[1]))
h2l=dict(sorted(res.items(),key=lambda i:i[1],reverse=True))
print('low 2 high:',l2h)
print('high 2 low:',h2l)

'''

from functools import reduce
l=[1,2,2,3,4,5,5,6,12,23,346537,254,14325]
m=['operators','control','oops','files','exceptional']
ms=reduce(lambda sum,i:sum+','+i, m)
s=reduce(lambda sum,i:sum+i,l)
p=reduce(lambda pro,i:pro*i,l)
print(s,p,ms)































