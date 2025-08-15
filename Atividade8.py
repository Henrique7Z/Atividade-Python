# Programa que lê data de nascimento e exibe no formato DD/MM/AAAA

# Entrada de dados
dia = input("Digite o dia do nascimento: ")
mes = input("Digite o mês do nascimento: ")
ano = input("Digite o ano do nascimento: ")

# Concatenando com o símbolo de barra "/"
data_formatada = dia + "/" + mes + "/" + ano

# Mostra o resultado
print("Data de nascimento:", data_formatada)
