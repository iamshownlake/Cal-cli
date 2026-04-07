# Getting the values of first number and second number 
n1 = int(input("enter first number:"))
n2 = int(input("enter second number:"))
n3 = (input("enter the operand (add/sub/div/mul): "))

# Writing the operations
add = n1 + n2 
sub = n1 - n2 
mul = n1 * n2
div = n1 / n2 

#using an if statement for calculations 
if n3 == "add":
    print(add)
elif n3 == "sub":
    print(sub)
elif n3 == "div":
    print(div)
elif n3 == "mul":
    print(mul) 

else:
    print ("invaild operation")
