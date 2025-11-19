num = int(input("enter the number: "))

k = 1

if num < 0:
    print("factorial of 0 does not exsist")
if num == 0:
    print("factorial is equal", 1)
if num > 0:
        for i in range(1,num+1):
            k = k * i
print("factorial of this number is equal to", k)