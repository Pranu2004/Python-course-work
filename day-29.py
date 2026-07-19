'''
1.
try:
    n=10
    if n>0:
        print('+ve')
    else:
        print('-ve')
except NameError:
    print('Define the n')
      
else:
    print('no error occured')
finally:
    print('end the program')


2.
try:
    n=10
    print(n)
    print(13+12)
    print(int(input('enter the int:')))
    d={1:1,2:3,4:7}
    print(d[2])
    l=[34,456,134,3456]
    print(l[0])
    print(1/9)
        
except NameError:
    print('Define the n')
except TypeError:
    print('give same datatypes')
except ValueError:
    print('give the proper datatype')
except KeyError:
    print('key is not present')
except IndexError:
    print('index is not there')
except ZeroDivisionError:
    print('you can not divided with zero')
    
else:
    print('no error occured')
finally:
    print('end the program')


3.
try:
    n=10
    print(n)
    print(13+12)
    print(int(input('enter the int:')))
    d={1:1,2:3,4:7}
    print(d[2])
    l=[34,456,134,3456]
    print(l[0])
    print(1/9)

except (NameError,TypeError,ValueError,KeyError,IndexError,ZeroDivisionError):
    print('error occured:',e)
else:
    print('no errors occured')
finally:
    print('end of the program')


#4.
try:
    n=10
    print(n)
    print(13+12)
    print(int(input('enter the int:')))
    d={1:1,2:3,4:7}
    print(d[2])
    l=[34,456,134,3456]
    print(l[0])
    print(1/9)
except Exception as e:
    print('error occured:',e)
else:
    print('no errors occured')
finally:
    print('end of the program')


#5.
try:
    n=-10
    if n<0:
        raise Exception('amount need to be>0')

except Exception as e:
    print('error occured:',e)
else:
    print('no errors occured')
finally:
    print('end of the program')
    
'''




























    
