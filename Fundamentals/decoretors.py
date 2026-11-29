### Decorators ###

def changecase(func):
    def myinner():
        return func().upper()
    return myinner

def addgreeting(func):
    def myinner():
        return "Hello " + func() + " Have a good day!"
    return myinner

@changecase
@addgreeting
def myfunction():
    return "Tobias"

print(myfunction())


# ==============================================================


import time

def speedtest(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print(f"function printing time is: {end - start}")
    return wrapper

@speedtest
def bigloop():
    for number in range(1, 1000000000):
        pass

bigloop()

