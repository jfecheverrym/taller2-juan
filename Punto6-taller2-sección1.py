Hola = 1
Como_estas = 2

i= 0
f= 0

def factorial (fact):
    if fact == 0:
        fact = 1
    else:
        f = 1
        for i in range(1, fact + 1):
            f = i*f
    return f



