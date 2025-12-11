def my_decorator(func):
    def wrapper ():
        print("Befor the function is called")
        func()
        print("After the function is called")
    return wrapper

@my_decorator
def Say_hello():
    print("hello!")

Say_hello()
