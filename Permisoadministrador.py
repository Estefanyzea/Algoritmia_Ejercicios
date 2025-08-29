#NOMBRE: PROGRAMA PARA VERIFICAR SI UN USUARIO TIENE PERMISOS DE ADMINISTRADOR

#ENTRADAS: 
#CÓDIGO: VERIFICAR SI EL CÓDIGO INGRESADO CORRESPONDE AL DE ADMINISTRADOR

#SALIDAS:
#PERMISOS DE ADMINISTRADOR: INDICAR SI EL USUARIO TIENE PERMISOS DE ADMINISTRADOR

#PROCESO: PEDIR EL CÓDIGO DE USUARIO Y VERIFICAR SI TIENE PERMISOS DE ADMINISTRADOR


# Solicitar al usuario que ingrese su código de acceso
codigo = input("Ingrese su código de usuario: ")

# Definir el código de administrador (puedes cambiarlo según tus necesidades)
codigo_admin = "admin123"

# Verificar si el código ingresado corresponde al de administrador
if codigo == codigo_admin:
    print("Acceso concedido. Usted tiene permisos de administrador.")
else:
    print("Acceso denegado. No tiene permisos de administrador.")