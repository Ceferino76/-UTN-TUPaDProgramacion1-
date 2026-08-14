#Ejercicio 2 — “Acceso al Campus y Menú Seguro”

usuario_valido = "alumno"
clave_valida = "python123"
cont = 0
acceso = False

# Intentos de Acceso
while cont < 3 and not acceso:
    usuario = input("Ingrese el nombre de Usuario: ")
    clave = input("Ingrese su contraseña: ")

    if usuario == usuario_valido and clave == clave_valida:
        print("Acceso concedido.")
        acceso = True
    else:
        print("Error: credenciales inválidas.")
        cont += 1

if not acceso:
    print("Su cuenta ha sido bloqueada, comuníquese con el administrador.")
else:
    # Menu
    opcion = ""
    while opcion != "4":
        print("\n--- Menú de opciones ---")
        print("1) Ver estado de inscripción")
        print("2) Cambiar clave")
        print("3) Mostrar mensaje motivacional")
        print("4) Salir")

        opcion = input("Elija una opción (1-4): ")

        # Validacion
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
            continue

        opcion = int(opcion)
        if opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango.")
            continue

        # Acciones del menu
        if opcion == 1:
            print("Estado de inscripción: Inscripto")
        elif opcion == 2:
            nueva_clave = input("Ingrese nueva clave (mínimo 6 caracteres): ")
            confirmacion = input("Confirme la nueva clave: ")
            if len(nueva_clave) < 6:
                print("Error: la clave debe tener al menos 6 caracteres.")
            elif nueva_clave != confirmacion:
                print("Error: las claves no coinciden.")
            else:
                clave_valida = nueva_clave
                print("Clave cambiada con éxito.")
        elif opcion == 3:
            print("Esa sensación de que te falta algo es tu potencial gritándote que todavía tienes mucho para dar")
        elif opcion == 4:
            print("Saliendo del sistema...")