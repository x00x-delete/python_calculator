num1 = int(input("enter digit 01 : "))
num2 =int(input ("enter digit 02 : "))
operator =input("enter operator(+, -, *, /) : ")
if operator == "+":
    print (num1 +num2)
elif operator == "-":
    print (num1-num2)
elif operator == "*":
    print (num1*num2)
elif operator == "/":
 if num2 != 0:
    print (num1/num2)
 else :
    print ("error")
else:
   print("invalid operator")