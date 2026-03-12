contador = 0

for num in range(2, 101):
    es_primo = True

    for i in range(2, num):
        if num % i == 0:
            es_primo = False

    if es_primo:
        print(num)
        contador = contador + 1

print("Cantidad de números primos:", contador)