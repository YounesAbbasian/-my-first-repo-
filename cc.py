def add(a,b):
    return a + b
def sub(a,b):
    return a - b
def mul(a,b):
    return a * b
def div(a,b):
    if b == 0:
        return "fail: division by zero"
    return a / b


print("simullar callucator")
print("operation: + , - , / , *")

a = float(input("a:"))
b = float(input("b:"))
op = input("operation:")

if op == "+":
    print("result:", add (a, b))
elif op == "-":
    print("result:" , sub(a, b))
elif op == "*":
    print ("result:" , mul(a, b))
elif op == "/":
    print("result:", div(a, b))
else:
    print("faill")
    

