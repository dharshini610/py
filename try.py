"""try block: to find exception 
    compile error - missing of colon, ; :
    runtime error
    
try:
    a=10/0
except Exception as e:
    print(e)

1.try- else
try:
    a=10/0
except Exception as e:
    print(e)
else:
    print("A value" ,a)

try:
    a=10/0
except Exception as e:
    print(e)
else:
    print("A value" ,a)
finally:
    print("thank u")


"""
print(dir(locals()['__builtins__']))
print(len(dir(locals()['__builtins__'])))



