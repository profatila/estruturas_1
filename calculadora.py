import math

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("1. Adição + \n2. Subtração - \n3. Multiplicação * \n4. Divisão \n")

opcao = int(input("Selecione uma opção: "))

if opcao == 1:
    print("Soma = {}" .format(num1+num2))
elif opcao == 2:
    print("Subtração = {}" .format(num1-num2))
elif opcao == 3:
    print("Multiplicação = {}" .format(num1*num2))
elif opcao == 4:
    print("Divisão = {}" .format(num1/num2))
else:
    print("Opção inválida!")
    exit