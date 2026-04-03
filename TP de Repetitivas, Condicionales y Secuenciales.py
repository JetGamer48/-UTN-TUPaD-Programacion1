#Ejercicio 1
nombre_cliente=input("Ingrese el nombre del cliente: ").strip()
while nombre_cliente == "" or not nombre_cliente.isalpha():
  print("Error: Solo letras!")
  nombre_cliente=input("Ingrese el nombre del cliente: ").strip()

productos_a_comprar=input("Cantidad de productos a comprar: ").strip()

while not productos_a_comprar.isdigit() or int(productos_a_comprar)==0:
  print("Error: Solo números enteros positivos!")
  productos_a_comprar=(input("Cantidad de productos a comprar: ")).strip()

productos_a_comprar=int(productos_a_comprar)

total_sin_descuento=0
total_con_descuento=0

for i in range (1,int(productos_a_comprar)+1):
    precio=input(f"Ingrese el precio del producto n°{i}: ").strip()
    while not precio.isdigit():
        print("Solo números enteros!")
        precio=input(f"Ingrese el precio del producto n°{i}: ").strip()

    precio=int(precio)

    total_sin_descuento+=precio

    descuento=input(f"El producto n°{i} tiene descuento S/N: ").strip().upper()

    while descuento not in ("S", "N"):
       print("Solo opciones correctas!")
       descuento=input(f"El producto n°{i} tiene descuento S/N: ").strip().upper()
  
    if descuento=="S":
       precio_final=precio*0.9
    else:
       precio_final=precio 
    total_con_descuento+=precio_final
    ahorro=total_sin_descuento-total_con_descuento
    promedio=total_con_descuento/productos_a_comprar
    promedio=float(promedio)
    print("")
    print(f"Producto {i} - Precio: {precio} Descuento (S/N): {descuento}")
    print("")
print("")
print(f"Cliente: {nombre_cliente}")
print(f"Cantidad de productos: {productos_a_comprar}")
print("")
print(f"Total sin descuento: ${total_sin_descuento}")
print(f"Total con descuento: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

#Ejercicio 2
intentos=0
for i in range(1,4):
    intentos+=1
    usuario = input("Ingrese el nombre del usuario: ")
    clave= input("Ingrese la clave del usuario: ")
    if usuario == "alumno" and clave == "python123":
        print("--------------------------------")
        print(f"Intentos: {intentos}/3 - Usuario: {usuario}")
        print(f"Clave: {clave}")
        print("Acceso concedido, bienvenido!")
        print("--------------------------------")
        while True:
            print("1. Ver estado de instcripción")
            print("2. Cambiar clave")
            print("3. Mostrar mensaje motivacional")
            print("4. Salir")
            opcion = input("Ingrese una opcion (1-4): ")
            while not opcion.isdigit():
                print("---ERROR: ingrese un numero valido--")
                opcion = input("Ingrese una opcion (1-4): ")
            while int(opcion) < 1 or int(opcion) > 4:
                  print("---ERROR: opción fuera de rango--")
                  opcion = input("Ingrese una opcion (1-4): ")
            if opcion == "1":
                print("----------------------------------")
                print("Usted se encuentra INSCRIPTO")
                print("----------------------------------")
            elif opcion == "2":
                    print("----------------------------------")
                    print("La nueva clave debe de contener como minimo 6 caracteres")
                    nueva_clave = input("Ingrese la nueva clave: ")
                    clave_de_nuevo = input("Confirmacion de la nueva clave: ")
                    while nueva_clave != clave_de_nuevo:
                        print("---Las claves no coinciden, intente nuevamente!---")
                        nueva_clave = input("Ingrese la nueva clave: ")
                        clave_de_nuevo = input("Confirmacion de la nueva clave: ")
                    while len(nueva_clave) < 6:
                        print("---La clave debe contener al menos 6 caracteres, intente nuevamente!---")
                        nueva_clave = input("Ingrese la nueva clave: ")
                        clave_de_nuevo = input("Confirmacion de la nueva clave: ")
                    clave = nueva_clave
                    print("----------------------------------")
                    print(f"La clave fue cambiada exitosamente, su nueva clave es: {nueva_clave}")
                    print("----------------------------------")
            elif opcion == "3":
                    print("----------------------------------")
                    print("¡Recuerda que el esfuerzo y la dedicacion son la clave del exito!")  
                    print("----------------------------------")
            elif opcion == "4":
                print("----------------------------------")
                print("Saliendo del sistema...")
                print("----------------------------------")
                break
    else:
        print("--------------------------------")
        print(f"Intentos: {intentos}/3 - Usuario: {usuario}")
        print(f"Clave: {clave}")
        print("Error: credenciales incorrectas, intente nuevamente")
        print("--------------------------------")
        if intentos == 3:
            print("Has alcanzado el numero maximo de intentos, por favor intente mas tarde")
            print("--------------------------------")

#Ejercicio 3
#prueba de codigo: 
cantidad_turnos_lunes=0
cantidad_turnos_martes=0

lunes1=""
lunes2=""
lunes3=""
lunes4=""

martes1=""
martes2=""
martes3=""

nombre_operador = input("Ingrese el nombre del operador: ")
while not nombre_operador.isalpha():
    print("El nombre del operador debe contener solo letras. Por favor, intente de nuevo.")
    nombre_operador = input("Ingrese el nombre del operador: ")

while True:
    print("-------------------------------")
    print(f"Bienvenido, {nombre_operador}!")
    print("")
    print("1. Reservar turno")
    print("2. Cancelar turno (por nombre)")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    print("-------------------------------")

    opcion = input("Seleccione una opción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        print("Opción inválida. Por favor, seleccione una opción del 1 al 5.")
        opcion = input("Seleccione una opción: ")

    if opcion == "1":
        print("-------------------------------")
        print("---Has seleccionado reservar turno---")
        print("")
        dia=input("Ingrese el día para reservar el turno (1=lunes, 2=martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("")
            print("---¡Opcion invalida, por favor ingrese 1 para lunes o 2 para martes!---")
            print("")
            dia=input("Ingrese el día para reservar el turno (1=lunes, 2=martes): ")
        if dia=="1":
            print("")
            print("Has sellecionado el dia Lunes para reservar el turno")
            nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea reservar un turno: ")
            
            while not nombre_paciente.isalpha():
                print("")
                print("---¡El nombre del paciente debe contener solo letras. Por favor, intente de nuevo!---")
                print("")
                nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea reservar un turno: ")
            
            while (lunes1==nombre_paciente) or lunes2==nombre_paciente or lunes3==nombre_paciente or lunes4==nombre_paciente:
                print("")
                print("---El paciente ya tiene turno reservado para el dia Lunes---")
                print("")
                nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea reservar un turno: ")
            
            while lunes1!="" and lunes2!="" and lunes3!="" and lunes4!="":
                print("")
                print("---No hay mas turnos disponibles para el dia Lunes---")
                print("")
                break
            
            if lunes1=="" and lunes2=="" and lunes3=="" and lunes4=="":
                lunes1=nombre_paciente
                cantidad_turnos_lunes+=1
                print(f"Turno reservado para {nombre_paciente} el dia Lunes en el turno 1")
            elif lunes1!="" and lunes2=="" and lunes3=="" and lunes4=="":
                lunes2=nombre_paciente
                cantidad_turnos_lunes+=1
                print(f"Turno reservado para {nombre_paciente} el dia Lunes en el turno 2")
            elif lunes1!="" and lunes2!="" and lunes3=="" and lunes4=="":
                lunes3=nombre_paciente
                cantidad_turnos_lunes+=1
                print(f"Turno reservado para {nombre_paciente} el dia Lunes en el turno 3")
            elif lunes1!="" and lunes2!="" and lunes3!="" and lunes4=="":
                lunes4=nombre_paciente
                cantidad_turnos_lunes+=1
                print(f"Turno reservado para {nombre_paciente} el dia Lunes en el turno 4")
    
        elif dia=="2":
            print("--------------------------------")
            print("Has sellecionado el dia Martes para reservar el turno")
            print("")
            nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea reservar un turno: ")
            while not nombre_paciente.isalpha():
                print("")
                print("---¡El nombre del paciente debe contener solo letras. Por favor, intente de nuevo!---")
                print("")
                nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea reservar un turno: ")
            while (martes1==nombre_paciente) or martes2==nombre_paciente or martes3==nombre_paciente:
                print("")
                print("---El paciente ya tiene turno reservado para el dia Martes---")
                print("")
                nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea reservar un turno: ")
            while martes1!="" and martes2!="" and martes3!="":
                print("")
                print("---No hay mas turnos disponibles para el dia Martes---")
                print("")
                break
            if martes1=="" and martes2=="" and martes3=="":
                martes1=nombre_paciente
                cantidad_turnos_martes+=1
                print(f"Turno reservado para {nombre_paciente} el dia Martes en el turno 1")
            elif martes1!="" and martes2=="" and martes3=="":
                martes2=nombre_paciente
                cantidad_turnos_martes+=1
                print(f"Turno reservado para {nombre_paciente} el dia Martes en el turno 2")
            elif martes1!="" and martes2!="" and martes3=="":
                martes3=nombre_paciente
                cantidad_turnos_martes+=1
                print(f"Turno reservado para {nombre_paciente} el dia Martes en el turno 3")    

    elif opcion=="2":
        print("-------------------------------")
        print("---Has seleccionado cancelar turno por nombre---")
        print("")
        dia=input("Ingrese el día para cancelar el turno (1=lunes, 2=martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("")
            print("---¡Opcion invalida, por favor ingrese 1 para lunes o 2 para martes!---")
            print("")
            dia=input("Ingrese el día para cancelar el turno (1=lunes, 2=martes): ")
        if dia=="1":
            print("")
            print("Has sellecionado el dia Lunes para cancelar el turno")
            nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea cancelar el turno: ")
            
            while not nombre_paciente.isalpha():
                print("")
                print("---¡El nombre del paciente debe contener solo letras. Por favor, intente de nuevo!---")
                print("")
                nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea cancelar el turno: ")
            while lunes1!=nombre_paciente and lunes2!=nombre_paciente and lunes3!=nombre_paciente and lunes4!=nombre_paciente:
                print("")
                print("---¡El paciente no tiene turno reservado para el dia Lunes! Por favor, ingrese un nombre válido---")
                print("")
                nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea cancelar el turno: ")

            if nombre_paciente==lunes1:
                lunes1=""
                cantidad_turnos_lunes-=1
                print(f"Turno cancelado para {nombre_paciente} el dia Lunes en el turno 1")
            elif nombre_paciente==lunes2:
                lunes2=""
                cantidad_turnos_lunes-=1
                print(f"Turno cancelado para {nombre_paciente} el dia Lunes en el turno 2")
            elif nombre_paciente==lunes3:
                lunes3=""
                cantidad_turnos_lunes-=1
                print(f"Turno cancelado para {nombre_paciente} el dia Lunes en el turno 3")
            elif nombre_paciente==lunes4:
                lunes4=""
                cantidad_turnos_lunes-=1
                print(f"Turno cancelado para {nombre_paciente} el dia Lunes en el turno 4")
        elif dia=="2":
            print("")
            print("Has sellecionado el dia Martes para cancelar el turno")
            nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea cancelar el turno: ")
            while not nombre_paciente.isalpha():
                print("")
                print("---¡El nombre del paciente debe contener solo letras. Por favor, intente de nuevo!---")
                print("")
                nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea cancelar el turno: ")
            while martes1!=nombre_paciente and martes2!=nombre_paciente and martes3!=nombre_paciente:
                print("")
                print("---¡El paciente no tiene turno reservado para el dia Martes! Por favor, ingrese un nombre válido---")
                print("")
                nombre_paciente=input("Por favor ingrese el nombre del paciente al cual desea cancelar el turno: ")
            
            if nombre_paciente==martes1:
                martes1=""
                cantidad_turnos_martes-=1
                print(f"Turno cancelado para {nombre_paciente} el dia Martes en el turno 1")
            elif nombre_paciente==martes2:
                martes2=""
                cantidad_turnos_martes-=1
                print(f"Turno cancelado para {nombre_paciente} el dia Martes en el turno 2")
            elif nombre_paciente==martes3:
                martes3=""
                cantidad_turnos_martes-=1
                print(f"Turno cancelado para {nombre_paciente} el dia Martes en el turno 3")
        
    elif opcion=="3":
        print("-------------------------------")
        print("---Has seleccionado ver agenda del día---")
        print("")
        dia=input("Ingrese el dia para ver la agenda (1=lunes, 2=martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("")
            print("---¡Opcion invalida, por favor ingrese 1 para lunes o 2 para martes!---")
            print("")
            dia=input("Ingrese el dia para ver la agenda (1=lunes, 2=martes): ")
        if dia=="1":
            if lunes1=="":
                lunes1="(Disponible)"
            elif lunes2=="":
                lunes2="(Disponible)"
            elif lunes3=="":
                lunes3="(Disponible)"
            elif lunes4=="":
                lunes4="(Disponible)"
                
            print("")
            print("Agenda del día Lunes:")
            print(f"Turno 1: {lunes1}")
            print(f"Turno 2: {lunes2}")
            print(f"Turno 3: {lunes3}")
            print(f"Turno 4: {lunes4}")
        elif dia=="2":
            if martes1=="":
                martes1="(Disponible)"
            elif martes2=="":
                martes2="(Disponible)"
            elif martes3=="":
                martes3="(Disponible)"

            print("")
            print("Agenda del día Martes:")
            print(f"Turno 1: {martes1}")
            print(f"Turno 2: {martes2}")
            print(f"Turno 3: {martes3}")

    elif opcion=="4":
        print("-------------------------------")
        print("---Has seleccionado ver resumen general---")
        print("")
        if lunes1=="":
            lunes1="(Libre)"
        elif lunes2=="":
            lunes2="(Libre)"
        elif lunes3=="":
            lunes3="(Libre)"
        elif lunes4=="":
            lunes4="(Libre)"        
        print("")
        print("día Lunes:")
        print(f"Turno 1: {lunes1}")
        print(f"Turno 2: {lunes2}")
        print(f"Turno 3: {lunes3}")
        print(f"Turno 4: {lunes4}")

        if martes1=="":
            martes1="(Libre)"
        elif martes2=="":
            martes2="(Libre)"
        elif martes3=="":
            martes3="(Libre)"

        print("")
        print("día Martes:")
        print(f"Turno 1: {martes1}")
        print(f"Turno 2: {martes2}")
        print(f"Turno 3: {martes3}")

        if cantidad_turnos_lunes>cantidad_turnos_martes:
            dia_mas_turnos="Lunes"
        elif cantidad_turnos_lunes<cantidad_turnos_martes:
            dia_mas_turnos="Martes"
        else:
            dia_mas_turnos="Ambos días tienen la misma cantidad de turnos reservados"
        print("")
        print(f"El día con más turnos es el día: {dia_mas_turnos}")

    elif opcion=="5":
        print("-------------------------------")
        print(f"---¡Gracias por usar el sistema, {nombre_operador}! ¡Hasta luego!---")
        print("-------------------------------")
        break

#Ejercicio 4
print("")
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
cont=0

nombre=input("Ingrese su nombre: ")
while not nombre.isalpha():
    nombre = input("Ingrese su nombre: ")

while True:
    print("-----------------------------------")
    print(f"• Energía: {energia}")
    print(f"• Tiempo: {tiempo}")
    print(f"• Cerraduras abiertas: {cerraduras_abiertas}")
    print("")
    print("1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")
    print("------------------------------------")
    opcion = input("Ingrese una opción (1-3): ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        opcion = input("Ingrese una opción válida (1-3): ")
    opcion = int(opcion)

    if opcion == 1:
        cont+=1
        if cont==3:
            alarma=True
            print("---¡Seleccionaste 3 veces seguidas forzar cerradura, se activó la alarma!---")
        elif cerraduras_abiertas < 3:
                if energia >=40:
                    energia -= 20
                    tiempo -= 2
                    cerraduras_abiertas += 1
                    print("Se abrió una cerradura.")
                elif energia>=20 and energia<40:
                    print("---¡Hay riesgo de alarma!---")
                    numero=input("Ingrese un número (1-3), pero CUIDADO podes activar una alarma: ")
                    while not numero.isdigit() and int(numero)<1 and int(numero)>3:
                        numero=input("Ingrese un número válido (1-3): ")
                    numero=int(numero)
                    if numero==1:
                        print("¡Felicitaciones no se activo la alarma!")
                        print("Se abrió una cerradura.")
                    elif numero==2:
                        print("¡Felicitaciones no se activo la alarma!")
                        print("Se abrió una cerradura.")
                    elif numero==3:
                        print("¡Lo siento, se activó la alarma!")
                        alarma = True
    elif opcion == 2:
        if cont==0:
            cont=0
        elif cont>0:
            cont-=1
        energia -= 10
        tiempo -= 3
        for i in range(1, 5):
            print("---Hackeando panel...")
            print(f"Progreso: {i}/4")
            codigo_parcial += "A"
            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("---------------------------")
                print("Se abrió una cerradura.")
            if energia < 10:
                print
                print("¡Lo siento, no tienes suficiente energía para hackear el panel!")
                break

    elif opcion == 3:
        if alarma==True:
            energia -= 10
        else:
            energia += 15
            tiempo -= 1
            print("---------------------------")
            print("Se recuperó energía.")
    if cerraduras_abiertas == 3:
        print("---------------------------")
        print(f"¡Felicidades, {nombre}! Abriste todas las cerraduras e INGRESTA A LA BOVEDa")
        break
    elif energia <= 0 or tiempo <= 0:
        print("---------------------------")
        print(f"¡Lo siento, {nombre}! Te quedaste sin energía o tiempo.")
        break
    elif alarma==True and tiempo<=3:
        print("---------------------------")
        print(f"¡Lo siento, {nombre}! La alarma se activó. (Bloqueo del sistema) ¡PERDISTE! )")
        break

#Ejercicio 5
print("---------------------------------")
print("Bienvenido al ESCAPE ROOM 'La Arena del Gladiador'!")
print("---------------------------------")
nombre_gladiador = input("¿Cuál es tu nombre, valiente gladiador? ")
while not nombre_gladiador.isalpha():
    print("---Error: Solo se permiten letras---")
    nombre_gladiador = input("¿Cuál es tu nombre, valiente gladiador? ")

Vida_del_Gladiador=100
Vida_del_Enemigo=100
Pociones_de_Vida=3  
Daño_base_Ataque_Pesado=15  
Daño_base_del_enemigo=12  
Turno_Gladiador=True

while Turno_Gladiador==True and Vida_del_Gladiador > 0 and Vida_del_Enemigo > 0:
    print(f"\n{nombre_gladiador} - Vida: {Vida_del_Gladiador} | Enemigo - Vida: {Vida_del_Enemigo}")
    print("1. Ataque Pesado")
    print("2. Rafaga Veloz")
    print("3. Curar")
    
    opcion = input("Elige tu acción (1-3): ")
    while not opcion.isdigit() or int(opcion)<1 or int(opcion)>3:
        print("---Error: Opción no válida. Por favor, elige una acción entre 1 y 3.---")
        opcion = input("Elige tu acción (1-3): ")

    if opcion == "1":
        if Vida_del_Enemigo<20:
            daño=Daño_base_Ataque_Pesado*1.5
            Vida_del_Enemigo -= daño
            print("---------------------------------")
            print(f"¡Atacaste al enemigo por {daño} puntos de daño!")
        else:
            daño=Daño_base_Ataque_Pesado
            Vida_del_Enemigo-=daño
            print("---------------------------------")
            print(f"¡Has realizado un ataque pesado! Daño infligido: {daño}")
        
    elif opcion == "2":
        print("---------------------------------")
        for i in range(1, 4):
            daño=5
            Vida_del_Enemigo-=daño
            print(f"> Golpe conectado por 5 de daño")
            
    elif opcion == "3":
        if Pociones_de_Vida > 0:
            cura=30
            Vida_del_Gladiador+=cura
            Pociones_de_Vida-=1
            print("---------------------------------")
            print(f"¡Has usado una poción de vida! Te has curado por {cura} puntos. Pociones restantes: {Pociones_de_Vida}")
        else:
            print("¡No quedan pociones!")
            break
    Turno_Gladiador=False

    if Vida_del_Enemigo > 0 and Vida_del_Gladiador > 0:
        daño_enemigo=Daño_base_del_enemigo
        Vida_del_Gladiador-=daño_enemigo
        print(f">>¡El enemigo te atacó por {daño_enemigo} puntos de daño!")
        print("---------------------------------")
        Turno_Gladiador=True
if Vida_del_Gladiador <= 0:
    print(f"<<<¡Lo siento, {nombre_gladiador}! Has sido derrotado por el enemigo. ¡PERDISTE!>>>")

elif Vida_del_Enemigo <= 0:
    print(f"<<<¡Felicidades, {nombre_gladiador}! Has derrotado al enemigo. ¡GANASTE!>>>")
