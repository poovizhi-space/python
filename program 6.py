n=input("Enter a world: ")
reverse=n[::-1]
if n==reverse:
    print(n, "is a palindrome")
else:
    print(n, "is not a palindrome")