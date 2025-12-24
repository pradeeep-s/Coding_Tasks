#Problem Statement: Write a Python program that does the following:
#1.  Takes two numbers as input from the user.
#2.  Performs the basic mathematical operations on these two numbers:
#	Addition
#	Subtraction
#	Multiplication
#	Division
#  Displays the results of each operation on the screen.
a=int(input("Enter the First Number : "))
b=int(input("Enter the Second Number : "))
add=a+b
sub=a-b
mul=a*b
div=a/b
mod=a%b
print("Addition of Given Two Values =",add)
print("Subtraction of Given Two Values =",sub)
print("Multiplication of Given Two Values =",mul)
print("Division of Given Two Values =",div)
print("Modulo of Given Two Values =",mod)