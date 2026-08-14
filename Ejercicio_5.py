# Ejercicio 5 - "Escape Room: La Arena del Gladiador"

gladiador = input("Ingrese su nombre de Gladiador:   ")

while not gladiador.isalpha():
    gladiador = input("Error, solo se permiten letras. Ingrese un nombre valido:   ")

print("Bienvenido al juego Gladiador", gladiador)

vida_del_Gladiador = 100
vida_del_Enemigo = 100
pociones_de_vida = 3
rotura_base_Ataque_Pesado = 15
rotura_base_del_enemigo = 12
turno_gladiador = True

while vida_del_Gladiador > 0 and vida_del_Enemigo > 0:

    print()
    print("** INICIO DEL TURNO **")
    print(f"{gladiador} tiene {vida_del_Gladiador} vidas")
    print(f"El Enemigo tiene {vida_del_Enemigo} vidas")
    print(f"Pociones restantes: {pociones_de_vida}")
    print()

    # Turno del Gladiador
    if turno_gladiador:

        print("1. Ataque Pesado")
        print("2. Rafaga Veloz")
        print("3. Cura")

        opcion = input("Ingrese una opcion valida:   ")

        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Ingrese una opcion valida, numero del 1 al 3")
            opcion = input("Ingrese una opcion valida:   ")

        opcion = int(opcion)

        if opcion == 1:
            # Ataque Pesado
            if vida_del_Enemigo < 20:
                dano = rotura_base_Ataque_Pesado * 1.5
                vida_del_Enemigo = vida_del_Enemigo - dano
                print(f"Golpe Critico!! tu ataque quito {dano} puntos por daño!")
            else:
                dano = rotura_base_Ataque_Pesado
                vida_del_Enemigo = vida_del_Enemigo - dano
                print(f"¡Atacaste al enemigo por {dano} puntos de daño!")

        elif opcion == 2:
            # Rafaga Veloz
            print("**Inicias una rafaga de golpes!!")

            for i in range(3):
                vida_del_Enemigo = vida_del_Enemigo - 5
                print(" 5 puntos de daño por golpe ")

                if vida_del_Enemigo <= 0:
                    break

        elif opcion == 3:
            # Curar
            if pociones_de_vida > 0:
                vida_del_Gladiador = vida_del_Gladiador + 30
                pociones_de_vida = pociones_de_vida - 1
                print(f"** Usaste una pocion! Recuperaste vida.")
            else:
                print("** No quedan pociones!")
                print("** Pierdes el turno.")

        # Accion Enemigo luego de ataque
    
        if vida_del_Enemigo > 0:
            vida_del_Gladiador = vida_del_Gladiador - rotura_base_del_enemigo
            print(f"** El enemigo te ataco por {rotura_base_del_enemigo} puntos de daño!**")

        turno_gladiador = False

    # Turno del Enemigo
    
    else:
        turno_gladiador = True


# Fin del juego
print()
print("*** FIN DEL DE LA PARTIDA ***")

if vida_del_Gladiador > 0:
    print(f" VICTORIA! {gladiador} has ganado la batalla.")
else:
    print(f" DERROTA! {gladiador} has caido en combate.")   