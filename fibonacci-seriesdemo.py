n = int(input("Enter the number of iterations: "))

a = 0
b = 1
count=0
c=1
print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c
