# Ejercicio 3 — Sistema de Turnos

# Pedir nombre del operador
operador = input("Ingresa nombre de Operador: ").title()
while not operador.isalpha():
    print("Ingresa un nombre valido(solo letras)")
    operador = input("Ingresa nombre de Operador: ").title()

salir = False

# Cupos iniciales
cont_lunes = 4
cont_martes = 3

# Variables para guardar pacientes
lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""

while not salir:   # mientras salir sea False, el menu se repite
    print("\n--- Menu de opciones ---")
    print("1. Reservar Turno")
    print("2. Cancelar Turno")
    print("3. Ver agenda del dia")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    menu = input("Ingresa una opcion: ")

    if not menu.isdigit():
        print("Error: ingrese un numero valido.")
        continue

    menu = int(menu)

    # Reservar turno
    if menu == 1:
        print("Reservar turno")
        print("\n1. Lunes", cont_lunes, "turnos disponibles")
        print("2. Martes", cont_martes, "turnos disponibles")
        dia = input("Elija una opcion: ")

        if not dia.isdigit():
            print("Error: ingrese un numero valido.")
        else:
            dia = int(dia)
            paciente = input("Ingrese nombre del paciente: ").title()
            if not paciente.isalpha():
                print("Error: nombre invalido")
            else:
                if dia == 1 and cont_lunes > 0:
                    if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                        print("Ese paciente ya tiene turno el lunes.")
                    else:
                        if lunes1 == "": lunes1 = paciente
                        elif lunes2 == "": lunes2 = paciente
                        elif lunes3 == "": lunes3 = paciente
                        elif lunes4 == "": lunes4 = paciente
                        cont_lunes -= 1
                        print("Turno reservado el dia lunes para el paciente", paciente)
                elif dia == 2 and cont_martes > 0:
                    if paciente == martes1 or paciente == martes2 or paciente == martes3:
                        print("Ese paciente ya tiene turno el martes.")
                    else:
                        if martes1 == "": martes1 = paciente
                        elif martes2 == "": martes2 = paciente
                        elif martes3 == "": martes3 = paciente
                        cont_martes -= 1
                        print("Turno reservado el dia martes para el paciente", paciente)
                else:
                    print("No quedan turnos disponibles para ese dia.")

        print("Quedan", cont_lunes, "turnos para el lunes y", cont_martes, "turnos para el martes.")

    # Cancelar turno
    elif menu == 2:
        print("Cancelar turno")
        dia = input("Elija dia (1=Lunes, 2=Martes): ")
        if not dia.isdigit():
            print("Error: ingrese un numero valido.")
        else:
            dia = int(dia)
            paciente = input("Ingrese nombre del paciente a cancelar: ").title()
            if not paciente.isalpha():
                print("Error: nombre invalido.")
            else:
                if dia == 1:
                    if paciente == lunes1: lunes1, cont_lunes = "", cont_lunes+1
                    elif paciente == lunes2: lunes2, cont_lunes = "", cont_lunes+1
                    elif paciente == lunes3: lunes3, cont_lunes = "", cont_lunes+1
                    elif paciente == lunes4: lunes4, cont_lunes = "", cont_lunes+1
                    else: print("Ese paciente no tiene turno el lunes.")
                elif dia == 2:
                    if paciente == martes1: martes1, cont_martes = "", cont_martes+1
                    elif paciente == martes2: martes2, cont_martes = "", cont_martes+1
                    elif paciente == martes3: martes3, cont_martes = "", cont_martes+1
                    else: print("Ese paciente no tiene turno el martes.")

    # Ver agenda del dia
    elif menu == 3:
        print("Agenda del dia")
        dia = input("Elija dia (1=Lunes, 2=Martes): ")
        if dia == "1":
            print("Lunes:")
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
        elif dia == "2":
            print("Martes:")
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    # Ver resumen general
    elif menu == 4:
        print("Resumen general")
        print("Lunes:", lunes1 if lunes1 != "" else "(libre)",
            lunes2 if lunes2 != "" else "(libre)",
            lunes3 if lunes3 != "" else "(libre)",
            lunes4 if lunes4 != "" else "(libre)")
        print("Martes:", martes1 if martes1 != "" else "(libre)",
            martes2 if martes2 != "" else "(libre)",
            martes3 if martes3 != "" else "(libre)")
        print("Cupos libres -> Lunes:", cont_lunes, "Martes:", cont_martes)

        ocupados_lunes = 4 - cont_lunes
        ocupados_martes = 3 - cont_martes
        if ocupados_lunes > ocupados_martes:
            mayor_ocupados = ocupados_lunes
            print("El dia con mas turnos ocupados es Lunes con ", mayor_ocupados," turnos.")
        elif ocupados_martes > ocupados_lunes:
            mayor_ocupados = ocupados_martes
            print("El dia con mas turnos ocupados es Martes con ", mayor_ocupados," turnos")
        else:
            print("Hay empate en la cantidad de turnos ocupados.")

    # Cerrar sistema
    elif menu == 5:
        print("Cerrando sistema...")
        salir = True
    else:
        print("Error: opcion fuera de rango.")