
def suma(x, y):
    s = x + y
    print("Hola Chavos")
    
print("chichwa")

def resta(x, y):
    s = x - y
    print(x, "-", y, "=", s)

def divi(x, y):
    s = x / y
    print(x, "/", y, "=", s)

def multi(x, y):
    s = x * y
    print(x, "*", y, "=", s)
    
def residuo(x, y):
    s = x % y
    s = 2000
    
def potato():
    print("Hola")
    


print("Calculadora de funciones básicas")

cont = 7

while(cont != 8):
    if(cont == 7):
        #Esta seccion no ocupa una funcion ya que para llevarlo acabo debidamente se requiere declarar variables como global
        #Lo cual no se vio en clase y por lo tanto no esta permitido
        print("Porfavor introdusca el valor A")
        a = int(input())
        print("Porfavor introdusca el valor B")
        b = int(input())
    elif(cont == 1):
        suma(a, b)
    elif(cont == 2):
        resta(a, b)
    elif(cont == 3):
        divi(a, b)
    elif(cont == 4):
        multi(a, b)
    elif(cont == 5):
        residuo(a, b)
    elif(cont == 6):
        #Esta seccion no ocupa una funcion ya que para llevarlo acabo debidamente se requiere declarar variables como global
        #Lo cual no se vio en clase y por lo tanto no esta permitido
        d = a
        a = b
        b = d
        print("Los valores han sido intercambiados")
    
    else:
        print("Valor inaceptable, favor de volver a intentar")
              
    print("Elija una de las siguientes opciones")
    print("Opciones: ")
    print("---------------------")
    print("1. Sumar valores")
    print("2. Restar valores")
    print("3. Dividir valores")
    print("4. Multiplicar valores")
    print("5. Obtener el residuo")
    print("6. Intercambiar valores")
    print("7. Actualizar valores")
    print("8. Terminar")
    print("Solo introdusca el numero porfavor")
    cont = int(input())
    
    
print("Programa finalizado")

    