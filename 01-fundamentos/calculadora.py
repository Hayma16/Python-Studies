# Calculadora simples
# Conceitos: entrada de dados, variáveis, operadores e condicionais.

print("=== Calculadora ===")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("\nEscolha a operação desejada:")
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

operacao = input("Opção: ")

if operacao == "1":
    resultado = num1 + num2
    print("O resultado da soma é:", resultado)
elif operacao == "2":
    resultado = num1 - num2
    print("O resultado da subtração é:", resultado)
elif operacao == "3":
    resultado = num1 * num2
    print("O resultado da multiplicação é:", resultado)
elif operacao == "4":
    if num2 == 0:
        print("Não é possível dividir por zero.")
    else:
        resultado = num1 / num2
        print("O resultado da divisão é:", resultado)
else:
    print("Operação inválida.")
