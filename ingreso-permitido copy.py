# Paso 1: Solicitar al usuario que ingrese la edad del cliente

edad = int(input("Por favor, ingresa tu edad: "))

# Paso 2: Verificar si la edad ingresada cumple con el requisito OTRA FORMA DE HACERLO

permitido = True if edad >= 18 else False  # esto se llama ternario

# Paso 3: Mostrar al usuario si su cliente puede o no ingresar a 

if permitido:
    print("Puedes ingresar a la discoteca!")
else:
    print("Lo sentimos mucho! no se puede ingresar a la discoteca siendo menor de edad")
