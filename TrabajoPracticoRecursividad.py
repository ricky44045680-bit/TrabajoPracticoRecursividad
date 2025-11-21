#1)
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

limite = int(input("Ingrese un numero: "))

for i in range(1, limite + 1):
    print(f"Factorial de {i} = {factorial(i)}")

#2)
def fibonacci(pos):
    if pos == 0:
        return 0
    elif pos == 1:
        return 1
    else:
        return fibonacci(pos - 1) + fibonacci(pos - 2)

limite = int(input("Ingrese la posicion limite: "))

for i in range(limite + 1):
    print(fibonacci(i), end=" ")

#3)
def potencia(base, exponente):
    if exponente == 0:
        return 1
    else:
        return base * potencia(base, exponente - 1)

base = int(input("Base: "))
exponente = int(input("Exponente: "))

print(f"{base}^{exponente} = {potencia(base, exponente)}")

#4)
def decimal_a_binario(n):
    if n == 0:
        return "0"
    if n == 1:
        return "1"
    else:
        return decimal_a_binario(n // 2) + str(n % 2)

numero = int(input("Ingrese un numero decimal: "))
print(f"Binario: {decimal_a_binario(numero)}")

#5)
def es_palindromo(palabra):
    if len(palabra) <= 1:
        return True
    if palabra[0] != palabra[-1]:
        return False
    return es_palindromo(palabra[1:-1])

texto = input("Ingrese una palabra (sin espacios ni tildes): ")
if es_palindromo(texto):
    print("Es palindromo")
else:
    print("No es palindromo")

#6)
def suma_digitos(n):
    if n < 10:
        return n
    else:
        return (n % 10) + suma_digitos(n // 10)

numero = int(input("Ingrese un numero entero positivo: "))
print(f"Suma de digitos: {suma_digitos(numero)}")

#7)
def contar_bloques(n):
    if n == 1:
        return 1
    else:
        return n + contar_bloques(n - 1)

nivel = int(input("Bloques en el nivel mas bajo: "))
print(f"Bloques totales: {contar_bloques(nivel)}")

#8)
def contar_digito(numero, digito):
    if numero == 0:
        return 0
    ultimo = numero % 10
    resto = numero // 10
    if ultimo == digito:
        return 1 + contar_digito(resto, digito)
    else:
        return contar_digito(resto, digito)

numero = int(input("Numero entero positivo: "))
d = int(input("Digito a contar (0-9): "))

print(f"El digito {d} aparece {contar_digito(numero, d)} veces.")




