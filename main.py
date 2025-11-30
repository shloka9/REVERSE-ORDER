#input a number
num = input("enter your number:")

num2 = ('')
#loop for printing in reverse
for i in num:
    num2 = i + num2

print("\nThe original num =",num)
print("The reversed num =",num2)