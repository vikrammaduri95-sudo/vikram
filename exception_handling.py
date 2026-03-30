a=23
b=34
c=33
d=a+b+c
try :
    d=a+b+c
except TypeError:
    print("Error:",TypeError)
    c=0
finally:
    d=a+b+c
    print(d)
