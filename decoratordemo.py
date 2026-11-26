def decorator(func):
    def wrapper():
        func()
        print("fun ended")
    return wrapper
def hello():
    print("these r the lines func executed")
hello_var=decorator(hello)
hello_var()