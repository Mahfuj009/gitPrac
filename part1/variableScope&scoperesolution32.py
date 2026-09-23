#varible scope = where a variable is visible
#scope resolution = (LEGB) local > enclosed > global > builtin

def func1():
    a=1
    print(a)
    def func():
        b=2
        print(b)
    func()

func1()

def func2():
    a=1
    def func():
        a=2
        print(a)
    func()
func2()

def func2():
    a=5
    def func():
        print(a)
    func()
func2()

#Global

def func3():
    print(x)
x=9
func3()
#buit in
from math import e

def func4():
    print(e)
e = 3

func4()

