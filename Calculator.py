num1 = int(input("Enter number: "))
num2 = int(input("Enter number: "))
add = num1+num2
diff = num1-num2
mul = num1*num2
div = num1/num2
ch = int(input("Enter 1:add, 2:sub, 3:div, 4:mul "))
if ch == 1:
    print("Sum is: ", add)
elif ch == 2:
    print("Diffrence is: ", diff)
elif ch == 4:
    print("Product is: ", mul)
elif ch == 3:
    print("Quotient is:", div)
else:
    print("Invaid")
