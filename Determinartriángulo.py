#NOMBRE: PROGRAMA PARA DETERMINAR EL TIPO DE TRIÁNGULO SEGÚN SUS LADOS

#ENTRADAS: 
#LADO1, LADO2, LADO3: VERIFICAR SI LOS LADOS FORMAN UN TRIÁNGULO VÁLIDO

#SALIDAS:
#TIPO DE TRIÁNGULO: INDICAR SI EL TRIÁNGULO ES EQUILATERO. ISÓSCELES O ESCALENO

#PROCESO: PEDIR LOS LADOS DEL TRIÁNGULO Y VERIFICAR SI FORMAN UN TRIÁNGULO VÁLIDO Y DETERMINAR EL TRIÁNGULO

# Determinar el tipo de triángulo según sus lados

# Solicitar al usuario los lados del triángulo
lado1 = float(input("Ingrese la longitud del primer lado: "))
lado2 = float(input("Ingrese la longitud del segundo lado: "))
lado3 = float(input("Ingrese la longitud del tercer lado: "))

# Verificar si los lados forman un triángulo válido
if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:
    if lado1 == lado2 == lado3:
        print("El triángulo es equilátero.")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("El triángulo es isósceles.")
    else:
        print("El triángulo es escaleno.")
else:
    print("Los lados ingresados no forman un triángulo válido.")
