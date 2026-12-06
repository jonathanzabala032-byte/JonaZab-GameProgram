print("")
print("Bienvenido a Piedra-Papel-Tijera")
print("")
print("1. Jugar contra la Pc")
print("2. Modo online")
print("")

seleccion = input("Ingrese el modo de juego que desea jugar: ")



while seleccion != "1" and seleccion != "2":
    print("!!!!DATO INVALIDO!!!!")
    print("")
    seleccion = input("Seleccione 1 o 2: ")

    
if seleccion == "1":
    import random

    opciones = ("piedra", "papel", "tijera")
    puntos_jugador = 0
    puntos_pc = 0

    print("-------------------------------------------------")
    print("¡El primero en llegar a 3 puntos gana la partida!")
    print("-------------------------------------------------")
    
    while puntos_jugador < 3 and puntos_pc < 3:
        print("Selecciona tu jugada")
        print("1. Piedra")
        print("2. Papel")
        print("3. Tijera")
        print("-------------------------------------------------")

        usuario_selec = input("¿Cuál deseas seleccionar? ")
        print("-------------------------------------------------")

        while usuario_selec != "1" and usuario_selec !="2" and usuario_selec != "3":
            usuario_selec = input("Opción inválida. Escribe 1, 2 o 3: ")

        if usuario_selec == "1":
         eleccion_usuario = "piedra"
        elif usuario_selec == "2":
         eleccion_usuario = "papel"
        else:
         eleccion_usuario = "tijera"
         
        pc = random.choice(opciones)

        print("-------------------------------------------------")
        print("Tú elegiste:", eleccion_usuario)
        print("La PC eligió:", pc)
        print("-------------------------------------------------")

        if eleccion_usuario == pc:
            print("-------------------------------------------------")
            print("¡Empate! Nadie suma puntos.")
            print("-------------------------------------------------")
        elif (
            (eleccion_usuario == "piedra" and pc == "tijera")
            or (eleccion_usuario == "papel" and pc == "piedra")
            or (eleccion_usuario == "tijera" and pc == "papel")
             ):
            puntos_jugador += 1
            print("-------------------------------------------------")
            print("¡Ganaste la ronda! Sumas 1 punto.")
            print("-------------------------------------------------")
        else:
            puntos_pc += 1
            print("-------------------------------------------------")
            print("La PC ganó la ronda y suma 1 punto.")
            print("-------------------------------------------------")
            
        print("-------------------------------------------------")
        print("Marcador Jugador",puntos_jugador) 
        print ("Marcador PC",puntos_pc)
        print("-------------------------------------------------")
    if puntos_jugador == 3:
        print("¡El jugador es el campeón!")
    else:
        print("¡La PC es la campeona!")

        
     
if seleccion == "2":
    print("-------------------------------------------------")
    print("1. Crear una sala")
    print("2. Unirse a una sala")
    print("-------------------------------------------------")

    seleccion2 = input("¿Qué deseas hacer? ")

    while seleccion2 != "1" and seleccion2 != "2":
        print("-------------------------------------------------")
        print("¡Dato inválido!")
        print("-------------------------------------------------")
        print("1. Crear una sala")
        print("2. Unirse a una sala")
        print("-------------------------------------------------")
        seleccion2 = input("Selecciona 1 o 2: ")
        
    #Modulo que python utiliza para crear la sala y conectarse a ella
    import socket
    if seleccion2 == "1":
        
            #Crea punto de conexión y espera a que otro jugador se conecte
            with socket.create_server(("", 5000)) as sala:
                print("-------------------------------------------------")
                print(" Ip de la sala: 192.168.68.51")
                print("Sala creada. Esperando al otro jugador...")
                print("-------------------------------------------------")
                
                #Acepta la conexión del otro jugador
                conexion, direccion = sala.accept()
                print("Se conectó el jugador con IP:", direccion[0])  
                  
    else:
            print("-------------------------------------------------")
            ip = input("Escribe la IP del jugador que creó la sala: ")
            #conecta al jugador que eligio
            # unirse a una sala con el jugador que creo la sala
            conexion = socket.create_connection((ip, 5000))
            print("¡Te conectaste a la sala!")
            print("-------------------------------------------------")

     #Usa la conexión ya establecida durante la partida
     #indica qué instrucciones pertenecen a ese bloque  
    with conexion:
            mis_puntos = 0
            puntos_rival = 0
            #Define que jugada corresponde a cada numero del menu
            opciones = {"1": "piedra", "2": "papel", "3": "tijera"}

            while mis_puntos < 3 and puntos_rival < 3:
                print("-------------------------------------------------")
                print("1. Piedra")
                print("2. Papel")
                print("3. Tijera")
                print("-------------------------------------------------")
                mi_jugada = input("Elige tu jugada: ")
                print("-------------------------------------------------")

                while mi_jugada not in opciones:
                    mi_jugada = input("Dato inválido. Selecciona 1 o 2 o 3: ")
                    print

                #Envia mi jugada a la otra persona y espera la jugada del rival
                conexion.sendall(mi_jugada.encode())
                print("Esperando la jugada del rival...")
                print("-------------------------------------------------")
                #Recibe la jugada del rival
                jugada_rival = conexion.recv(1).decode()             

                #Busca la jugada de cada jugador en el diccionario de opciones
                yo = opciones[mi_jugada]
                rival = opciones[jugada_rival]
                
                print("-------------------------------------------------")
                print("Tú elegiste:", yo)
                print("Tu rival eligió:", rival)
                print("-------------------------------------------------")

                if yo == rival:
                    print("-------------------------------------------------")
                    print("¡Empate! Nadie suma puntos.")
                    print("-------------------------------------------------")
                elif (
                    (yo == "piedra" and rival == "tijera")
                    or (yo == "papel" and rival == "piedra")
                    or (yo == "tijera" and rival == "papel")
                ):
                    mis_puntos += 1
                    print("-------------------------------------------------")
                    print("¡Ganaste la ronda!")
                    print("-------------------------------------------------")
                else:
                    puntos_rival += 1
                    print("-------------------------------------------------")
                    print("Tu rival ganó la ronda.")
                    print("-------------------------------------------------")  
                print(f"Marcador: Tú {mis_puntos} - Rival {puntos_rival}")
                print("-------------------------------------------------")

            if mis_puntos == 3:
                print("¡Eres el campeón!")
                print("-------------------------------------------------")  
            elif puntos_rival == 3:
                print("¡Tu rival es el campeón!")
                print("-------------------------------------------------")

            
            