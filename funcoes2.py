def quantidade_palavra():
    numeros= []
    quantidade=int(input("Digite a quatidade de numeros:"))
     
    for i in range(quantidade):
        numero= int(input("Digite um numero"))
        numeros.append(numero)

    maior=numeros[0]

    for numero in numeros:
        if numero > maior:
            maior=numero

    return maior 

print("O maior numero é:",quantidade_palavra())
