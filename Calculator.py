print("please input your first number")
number_1 = int(input())

print("please select what symbol you want plus/n1 divide/n2 minus/n3 multiply/n4")
symbol = input("Enter the number corresponding to the operation: ")

print("please input your second number")
number_2 = int(input())

if symbol == "n1":
    print(number_1 + number_2)
elif symbol =="n2":
    print(number_1 / number_2)
elif symbol == "n3":
    print(number_1 - number_2)
elif symbol == "n4":
    print(number_1 * number_2)
else:
    print("you typed in an incorrect symbol please enter in either n1, n2, n3,n4")

