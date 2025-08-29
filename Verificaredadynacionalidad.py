#NOMBRE: PROGRAMA PARA VERIFICAR SI UNA PERSONA PUEDE VOTAR EN COLOMBIA

#ENTRADAS: 
#EDAD: VERIFICAR SI LA PERSONA PUEDE VOTAR O NO
#NACIONALIDAD: VERIFICAR SI LA PERSONA ES COLOMBIANA

#SALIDAS:
#PUEDE VOTAR: INDICAR SI LA PERSONA PUEDE VOTAR O NO

#PROCESO: PEDIR LA EDAD Y NACIONALIDAD DE LA PERSONA Y VERIFICAR SI CUMPLE CON LOS REQUISITOS PARA VOTAR

#NACIONALIDAD: VERIFICAR SI LA PERSONA ES COLOMBIANA

# Verificar si una persona puede votar en Colombia


edad = int(input("Ingrese su edad: "))
nacionalidad = input("Ingrese su nacionalidad: ")

if edad >= 18 and nacionalidad.lower() == "colombiana":
    print("Puede votar.")
else:
    print("No puede votar.")