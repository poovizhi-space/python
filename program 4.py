n=int(input("enter the number of term:"))
a=0
b=1
print("Fibonacci Sequence =")
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b