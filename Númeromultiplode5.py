#NOMBRE: PROGRAMA PARA VERIFICAR SI UN NÚMERO ES MÚLTIPLO DE 5

#ENTRADAS: 
#NUMERO: VERIFICAR SI EL NÚMERO ES MÚLTIPLO DE 5

#SALIDAS:
#MULTIPLO DE 5: INDICAR SI EL NÚMERO ES MÚLTIPLO DE 5

#PROCESO: PEDIR UN NÚMERO Y VERIFICAR SI ES MÚLTIPLO DE 5

# Verificar si la temperatura es adecuada para congelación
numero = int(input("Ingrese un número: "))

if numero % 5 == 0:
    print(f"{numero} es múltiplo de 5.")
else:
    print(f"{numero} no es múltiplo de 5.")