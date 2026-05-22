
#dict
'''
products={
    'salt':{'stock':20,'dis':20,'price':60},
    'sugar':{'stock':0,'dis':12,'price':70},
    'chilli':{'stock':10,'dis':0,'price':50},
    'bread':{'stock':22,'dis':15,'price':40},
    'butter':{'stock':11,'dis':10,'price':80},
    'honey':{'stock':0,'dis':50,'price':160},
}
#for i in products:
    #print(i,products[i]['stock'],products[i]['dis'],products[i]['price'])


for i in products:
    if products[i]['stock']:
        #print(i)
        price=products[i]['price']
        print(i,price-(price*products[i]['dis']/100))
    
'''
#input/output format  int,float,str,list,tuple,dict,set,bool
'''
a=int(input())
b=float(input())
c=input()
print(f'int:{a} float:{b} str:{c}')

d=input().split()
e=tuple(input().split())
f=set(input().split())

g=list(map(int,input().split()))
h=tuple(map(int,input().split()))
i=set(map(int,input().split()))

j=list(map(float,input().split()))
k=tuple(map(float,input().split()))
l=set(map(float,input().split()))
'''























