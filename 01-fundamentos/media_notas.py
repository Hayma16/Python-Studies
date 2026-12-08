# Cálculo da média de um estudante
# Conceitos: entrada de dados, conversão de tipos, operadores e condicionais.

nome = input("Digite o nome do estudante: ")
print("Para continuar, informe as notas do aluno.")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print(f"\nMédia de {nome}: {media:.2f}")

if media > 7:
    print(nome, "está aprovado.")
elif media == 7:
    print(nome, "ficou exatamente na média.")
else:
    print(nome, "ficou de recuperação.")
