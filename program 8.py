num=int(input("Enter a number: "))
order=len(str(num))
sum_val=sum(int(digit)**order for digit in str(num))
if sum_val==num:
    print(num,"is a Armstrong number")
else:
    print(num,"is not a Armstrong number")