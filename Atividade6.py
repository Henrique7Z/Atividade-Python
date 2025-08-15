# Programa que transforma número decimal em valor monetário

# Entrada de dados
numero = float(input("Digite um número decimal: "))

# Formatação para R$ com separador de milhar e duas casas decimais
# O separador de milhar será ponto e o decimal será vírgula
valor_formatado = f"R$ {numero:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

# Mostra o resultado
print("Valor em dinheiro:", valor_formatado)
