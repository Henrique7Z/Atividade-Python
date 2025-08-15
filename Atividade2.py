# Programa que calcula o salário mensal

# Solicita os dados ao usuário
valor_hora = float(input("Digite quanto você ganha por hora: "))
horas_trabalhadas = float(input("Digite o número de horas trabalhadas no mês: "))

# Calcula o salário
salario = valor_hora * horas_trabalhadas

# Mostra o resultado
print(f"O seu salário no mês é: R$ {salario:.2f}")
