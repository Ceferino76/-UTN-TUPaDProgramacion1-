# Ejercicio 4

# La Boveda
agente = input("Ingresa el nombre de tu agente:   ").title()
while not agente.isalpha():
    print("Ingrese un nombre Valido")
    agente = input("Vuelve a ingresar el nombre de tu agente:   ").title()
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0   # controla la regla anti-spam

salir = False

print("Bienvenido agente. Tu mision es abrir las 3 bovedas.")

while not salir:
    # Mostrar estado
    print("\n--- Estado ---")
    print(f"Energia: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {alarma}")

    # Condiciones de fin
    if cerraduras_abiertas == 3:
        print("Bien hecho!: Abriste la boveda!")
        break
    if energia <= 0 or tiempo <= 0:
        print("Has sido derrotado.")
        break
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Activaste la Alarma, has sido descubierto.")
        break

    # Menu de acciones
    print("\n--- Menu ---")
    print("1. Forzar cerradura (-20 energia, -2 tiempo)")
    print("2. Hackear panel (-10 energia, -3 tiempo)")
    print("3. Descansar (+15 energia max 100, -1 tiempo; si alarma on: -10 energia extra)")
    print("4. Salir del juego")

    opcion = input("Elige una opcion: ")

    if not opcion.isdigit():
        print("Error: ingrese un numero valido.")
        continue

    opcion = int(opcion)

    # Forzar cerradura
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        if racha_forzar == 3:
            alarma = True
            print("La cerradura se trabo! Se activo la alarma.")
        elif energia < 40:
            num = input("Riesgo de alarma! Ingresa un numero 1-3: ")
            if num.isdigit() and int(num) == 3:
                alarma = True
                print("La alarma se activo!")
            else:
                if cerraduras_abiertas < 3:
                    cerraduras_abiertas += 1
                    print("Abriste una cerradura.")
        else:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("Abriste una cerradura.")

    # Hackear panel
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0  # corta la racha de forzar

        print("Hackeando...")
        for i in range(4):
            codigo_parcial += "#"
            print("Paso", i+1, "--> codigo:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            codigo_parcial = ""   # reinicia el progreso
            print("El codigo completo abrio una cerradura!")

    # Descansar
    elif opcion == 3:
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma:
            energia -= 10
            print("Mal Descanso, alarma activada.")
        print("Energia recuperada.")

        racha_forzar = 0  # corta la racha

    # Salir
    elif opcion == 4:
        print("Saliendo del juego...")
        salir = True
    else:
        print("Error: opcion fuera de rango.")