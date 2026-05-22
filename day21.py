#generators
'''
def reels():
    r=['1..100','101..200','201..300','301..400','401..500','501..600','601..700']
    for i in r:
        yield i
scroll =reels()

print(next(scroll))
print(next(scroll))
print(next(scroll))
print(next(scroll))

def reels():
    yield '1-10 files'
    yield '11-20 files'
    yield '21-30 files'
    yield '31-40 files'
    yield '41-50 files'
    yield '51-60 files'

scroll = reels()

print(next(scroll))
print(next(scroll))
print(next(scroll))
print(next(scroll))


def factors(n):
    res=[]
    for i in range(1,n+1):
        if n%i==0:
            res.append(i)
        return res
def generators(res):
    for i in res:
        yield i

r=factors(38)
g=generators(r)
for i in range(len(r)):
    print(next(g))
            

#reverse list using genarators
def generators(res):
    for i in range(len(res)-1,-1,-1):
        yield res[i]

l=eval(input())
g=generators(l)
for i in range(len(l)):
    print(next(g),end=' ')
                   
    

def even(l):
    return list(filter(lambda i:i%2==0,l))
def gen(l):
    for i in l:
        yield i

l=[1,2,3,4,5,6,7,8,9,3,44,5,7,8,999,0,8776,44,3]
e=even(l)
g=gen(e)
for i in range(len(e)):
    print(next(g))

'''






















        
                














            
