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
    print(f"O resultado da soma é: {resultado:.2f}")
elif operacao == "2":
    resultado = num1 - num2
    print(f"O resultado da subtração é: {resultado:.2f}")
elif operacao == "3":
    resultado = num1 * num2
    print(f"O resultado da multiplicação é: {resultado:.2f}")
elif operacao == "4":
    if num2 == 0:
        print("Não é possível dividir por zero.")
    else:
        resultado = num1 / num2
        print(f"O resultado da divisão é: {resultado:.2f}")
else:
    print("Operação inválida.")
