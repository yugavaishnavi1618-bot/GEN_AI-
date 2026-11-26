def check_age(age):
    if age<0:
        raise ValueError("age cannot be negative")
    print("Valid age")
check_age(-5)    