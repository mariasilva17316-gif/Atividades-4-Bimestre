def calculo_area_circulo(r):
    return r * r * 3,14
def calculo_area_triangulo (B, H):
    return B * H / 2

def calculo_area_retangulo (B, H):
    return B * H 

print("calculo das areas de figuras geometricas")
print("1. = circulo")
print("2. = triangulo")
print("3. = retangulo")
area =int(input("qual figura deseja calcular a area?"))

if area == 1:
    r = int(input("diga o valor do raio"))
    print(calculo_area_circulo(r))

elif area == 2:
    B = int(input("digite o valor da base"))
    H = int(input("digite a altura"))
    print(calculo_area_triangulo(B, H))

elif area == 3:
    B = int(input("digite a base: "))
    H = int(input("digite a altura: "))
    print(calculo_area_retangulo(B,H))

else:
    print("entrada invalida")