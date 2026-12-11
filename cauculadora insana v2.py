num1=float(input("digite um numero:"))
operador=input("escolha uma operação(+,-,*,/):")
num2=float(input("escolha outro numero:"))

if operador == "+":
    print (num1+num2)
elif operador == "-":
    print (num1-num2)
elif operador == "*":
    print (num1*num2)
elif operador == "/":
    print (num1/num2)
else:
    print ("escolha um operador valido")