num1 = (input("Enter first number: "))
num2 = (input("Enter second number: "))
num3 = (input("Enter third number: "))
num4 = (input("Enter foruth number: "))
num5 = (input("Enter fifth number: "))

# converting to float so that the computer can read and calculate

num1 = float(num1)
num2 = float(num2)
num3 = float(num3)
num4 = float(num4)
num5 = float(num5)

# calculating the variable and putting it in a variable before decalring the final statement

mean = (num1 + num2 + num3 + num4 + num5) / 5    # calculating the mean

# conveting answer to stiring before printing
answer = str(mean)

# printing final output

print(f"The mean is {answer}")
