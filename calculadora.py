import math
def menu():
    print("Menu: ")
    print("Opcion 1. Sacar el cos")
    print("Opcion 2. Sacar el sin")
    print("Opcion 3. Sacar el tan")
    print("Opcion 4. Sacar la potencia")
    print("Opcion 5. Raíz cuadrada")


def coseno():
    x = float(input("Escriba su ángulo: "))
    print (math.cos(x))

def seno():
    x = float(input("Escriba su ángulo: "))
    print(math.sin(x))

def tan():
    x = float(input("Escriba su ángulo: "))
    print(math.tan(x))
    
def potencia():
    n1 = float(input("Escriba su numero: "))
    n2 = float(input("Escriba su potencia: "))
    print(math.pow(n1, n2))

def raiz_cuadrada():
    n1 = float(input("Escriba su numero: "))
    math.sqrt(n1)

while True:
    menu()
    choice = int(input("Escribe el número de la función que deseas: "))
    if choice==6:
        break
    elif choice==1:
       coseno()
    elif choice == 2:
        seno()
    elif choice == 3
