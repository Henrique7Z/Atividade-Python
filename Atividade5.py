# Programa que converte tipos de dados e mostra o resultado

# Entrada de dados
num_inteiro = int(input("Digite um número inteiro: "))
num_decimal = float(input("Digite um número decimal: "))
num_texto = input("Digite um número em forma de texto: ")

# Conversões
inteiro_para_decimal = float(num_inteiro)     # int → float
decimal_para_texto = str(num_decimal)         # float → str
texto_para_inteiro = int(num_texto)           # str → int

# Saídas com classificação
print("\n=== Resultados ===")
print(f"Int → Float: {inteiro_para_decimal} | Tipo: {type(inteiro_para_decimal)}")
print(f"Float → Str: {decimal_para_texto} | Tipo: {type(decimal_para_texto)}")
print(f"Str → Int: {texto_para_inteiro} | Tipo: {type(texto_para_inteiro)}")
