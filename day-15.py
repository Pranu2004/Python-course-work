'''
#1
def greet(name):
    print(f'hello {name},  welcome to the python')
greet('amulya')
greet('priyanka')
greet('sahil')

#2
def display(name,email,phonenumber):
    print(f'name: {name}')
    print(f'Email: {email}')     
    print(f'phonenumber: {phonenumber}')
display('aparna','appu@gmail.com','7528964589')
display('sahi@gmail.com','sahil','254792489')
display('6784689745','amulya','am@gmail.com')

#3
def display(name,email,phonenumber):
    print(f'name: {name}')
    print(f'Email: {email}')     
    print(f'phonenumber: {phonenumber}')
display(name='aparna',email='appu@gmail.com',phonenumber='7528964589')
display(email='sahi@gmail.com',name='sahil',phonenumber='254792489')
display(phonenumber='6784689745',name='amulya',email='am@gmail.com')

#4
def display(name,email,phonenumber=None,cgpa=None):
    print(f'name: {name}')
    print(f'Email: {email}')     
    print(f'phonenumber: {phonenumber}')
    print(f'CGPA: {cgpa}')
display('aparna','appu@gmail.com','7528964589',8.8)
display('sahil','sahi@gmail.com','254792489')
display('amulya','am@gmail.com')

#5
def display(*names):
    print(names)
    
display('charan')
display('varun','danush')
display('sahil','niharika','pavitra','arishanth')
display('sreeja','anjali','priyanka')

#6
def display(**names):
    print(names)
    
display(n1='charan')
display(n2='varun',n3='danush')
display(n4='sahil',n5='niharika',n6='pavitra',n7='arishanth')
display(n8='sreeja',n9='anjali',n10='priyanka')

#7 prime using functions
n=int(input())
c=0
for i in range(2,n//2+1):
    if n%i==0:
        c+=1
print('prime number' if c==2 else 'not a prime num')

#8 
def isPrime(n):
    for i in range(2,n//2+1):
        if n%i==0:
            return False
    return True
n=int(input())
print('prime number' if isPrime(n) else 'not a prime num')

'''
#9














































































































