number=int(input("enter the number"))
power=int(input("enter the power"))
result=1
for i in range(power):
    while True:
        result=result*number
        break
    print(result)