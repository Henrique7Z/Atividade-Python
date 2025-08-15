# Programa que converte Fahrenheit para Celsius

# Solicita a temperatura em Fahrenheit
fahrenheit = float(input("Digite a temperatura em graus Fahrenheit: "))

# Converte para Celsius usando a fórmula: C = 5 * ((F - 32) / 9)
celsius = 5 * ((fahrenheit - 32) / 9)

# Mostra o resultado
print(f"A temperatura em Celsius é: {celsius:.2f}°C")
