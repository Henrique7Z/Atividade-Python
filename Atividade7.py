# Programa que mostra número inteiro preenchido com zeros

# Entrada do usuário
numero = int(input("Digite um número inteiro: "))

# Definindo tamanho do número (ex: 5 dígitos)
tamanho = 5

# Formatação com zeros à esquerda
numero_formatado = f"{numero:0{tamanho}d}"

# Mostra o resultado
print("Número formatado:", numero_formatado)
