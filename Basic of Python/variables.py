x = 5
print(x)
name = "Nahida"
a = True
b = 5.2
c = None

print(name)
print(a)
print(b)
print(c)

# Type Casting
print("The type of name is ", type(name))
print("The type of a is ", type(a))
print("The type of b is ", type(b))
print("The type of c is ", type(c))

## user input()
name = input("Enter a name : ")
print("Name = "+ name)

num1 = input("Enter a number 1 : ")
num2 = input("Enter a number 2 : ")
sum = num1 + num2 
print(sum) ## bydefault it take a string/charcater

# int(input()) aisa krna pdega tabhi number me covert hoga. 
sum2 = (int(num1) + int(num2))
print(sum2)

name2 = "nado"
sum3 = (int(num1) + int(name2)) #throws error
print(sum3)
