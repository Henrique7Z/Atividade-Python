# Programa que exibe dados de uma pessoa com diferentes formatos

# Entrada de dados
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
nacionalidade = input("Digite sua nacionalidade: ")
hobby = input("Digite seu hobby: ")

# Saídas
# Nome com vírgula
print("Nome:", nome)

# Idade com f-string
print(f"Idade: {idade}")

# Nacionalidade com format
print("Nacionalidade: {}".format(nacionalidade))

# Concatenando tudo (Aqui costuma dar erro se idade não for string)
# print("Meu nome é " + nome + ", tenho " + idade + " anos, sou " + nacionalidade + " e gosto de " + hobby)

# Solução para o erro de concatenação:
print("Meu nome é " + nome + ", tenho " + str(idade) + " anos, sou " + nacionalidade + " e gosto de " + hobby)
