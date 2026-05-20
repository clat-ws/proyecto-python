import math
def menu():
    print("Menu: ")
    print("Opcion 1. Sacar el cos")
    print("Opcion 2. Sacar el sin")
    print("Opcion 3. Sacar el tan")
    print("Opcion 4. Sacar la potencia")
    print("Opcion 5. Raíz cuadrada")
    print("Opción 6. Trigonometría")
    print("Opción 7. Función Cuadrática")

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

def trigonometry():
    x = float(input("Escriba sus grados: "))
    print(math.radians(x))

def cuadratica():
    print("<La forma es ax^2+bx+c")
    a = float(input("Ingresa el valor de a: "))
    b = float(input("Ingresa el valor de b: "))
    c = float(input("ingresa el valor de c: "))
    discriminante=math.pow(b,2)-4*a*c
    x1 = (-b+math.sqrt(math.pow(b,2)-4*a*c))/2*a
    x2 = (-b-math.sqrt(math.pow(b,2)-4*a*c))/2*a
    if discriminante<0:
        print("Tiene raíz imaginaria")
        print(x1)
    elif discriminante==0:
        print("Solo tiene una solucion", x1)
    elif discriminante>0:
        print("Tu x1 es: ", x1, "y tu x2 es: ", x2)
while True:
    menu()
    choice = int(input("Escribe el número de la función que deseas: "))
    if choice==6:
        break
    elif choice==1:
       coseno()
    elif choice == 2:
        seno()
    elif choice == 3:
        tan()
    elif choice == 4:
        potencia()
    elif choice == 5:
        raiz_cuadrada()
    elif choice == 6:
        trigonometry()
    elif choice == 7:
        cuadratica()
