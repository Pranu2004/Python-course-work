#recursion
'''
def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)
print(factorial(5))


#count of no.of digits
def count(n):
    c=0
    while n>0:
        n=n//10
        c+=1
    return c
print(count(4687436))


def power(n,base):
    if base==0:
        return 1
    return n*power(n,base-1)
print(power(8,4))

'''
