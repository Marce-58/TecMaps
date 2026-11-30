'''
https://github.com/Marce-58/TecMaps.git

'''

import os

# funcion para escoger edificio

def seleccionar_edificio(usuario):

    print("\n1. Escribir edificio")
    print("2. Mis favoritos")

    opcion = int(input("Selecciona una opcion: "))

    if opcion == 1:
        nombre = input("Ingresa el edificio: ")
        edificio = buscar_edificio(nombre)

        return edificio

    elif opcion == 2:
        favoritos = leer_favoritos(usuario)
        if len(favoritos) == 0:
            print("Aun no tienes favoritos")
            return ""
        else:
            mostrar_favoritos(usuario)
            seleccion = int(input("Selecciona un edificio: "))
            if seleccion >= 1 and seleccion <= len(favoritos):
                return favoritos[seleccion - 1]
            else:
                print("Opcion invalida")
                return ""
    else:
        print("Opcion invalida")
        return ""


# funcion que lee distintos nombres del mismo edificio

def leer_alias():

    with open("database/alias.txt", "r") as archivo:
        alias = []
        for linea in archivo:
            nombres = linea.strip().split("|")
            alias.append(nombres)

    return alias

# funcion que extrae los edificios de la base de datos

def leer_edificios():

    with open("database/edificios.txt", "r") as archivo:
        edificios = []
        for linea in archivo:
            edificios.append(linea.strip())

    return edificios

# funcion que extrae las funciones de la base de datos
def leer_conexiones():

    with open("database/conexiones.txt", "r") as archivo:
        conexiones = []
        for linea in archivo:
            conexion = linea.strip().split("|")
            conexiones.append(conexion)

    return conexiones

#========================= HISTORIAL RUTAS =========================

def guardar_ruta(usuario, inicio, destino, paradas):
    with open(f"usuarios/{usuario}/historial.txt", "a") as archivo:
        archivo.write(inicio)
        for parada in paradas:
            archivo.write("|" + parada)
        archivo.write(f"|{destino}\n")

def leer_historial(usuario):

    with open(f"usuarios/{usuario}/historial.txt", "r") as archivo:
        historial = []
        for linea in archivo:
            ruta = linea.strip().split("|")
            historial.append(ruta)

    return historial

def mostrar_historial(usuario):

    historial = leer_historial(usuario)
    if len(historial) == 0:
        print("No tienes rutas en tu historial")
    else:
        print("HISTORIAL")
        for i in range(len(historial)):
            print(f"{i+1}- {' -> '.join(historial[i])}")

def repetir_ruta(usuario, conexiones, edificios):

    historial = leer_historial(usuario)
    if len(historial) == 0:
        print("No tienes rutas en tu historial")
    else:
        mostrar_historial(usuario)
        opcion = int(input("Que ruta deseas repetir? "))
        if opcion >= 1 and opcion <= len(historial):
            inicio = historial[opcion - 1][0]
            destino = historial[opcion - 1][-1]
            paradas = historial[opcion - 1][1:-1]
            print(f"Ruta seleccionada: {inicio} -> {destino}")
            ruta = buscar_ruta_con_paradas(inicio, destino, paradas, conexiones, edificios)
            mostrar_ruta(ruta)

#========================= HISTORIAL RUTAS =========================

#========================= FAVORITOS =========================

# funcion que lee los favoritos del usuario

def leer_favoritos(usuario):

    with open(f"usuarios/{usuario}/favoritos.txt", "r") as archivo:
        favoritos = []
        for linea in archivo:
            favoritos.append(linea.strip())

    return favoritos

# funcion que muestra los favoritos

def mostrar_favoritos(usuario):

    favoritos = leer_favoritos(usuario)
    if len(favoritos) == 0:
        print("Aun no tienes favoritos")
    else:
        print("Tus edificios favoritos: ")
        for i in range(len(favoritos)):
            print(f"{i+1}- {favoritos[i]}")

# funcion que agrega un favorito

def agregar_favorito(usuario):
    nombre = input("Que edificio deseas agregar? ")
    edificio = buscar_edificio(nombre)
    if edificio == "":
        print("el edificio no existe")
    else:
        favoritos = leer_favoritos(usuario)
        if edificio in favoritos:
            print("Este edificio ya esta en favoritos")
        else:
            with open(f"usuarios/{usuario}/favoritos.txt", "a") as archivo:
                archivo.write(edificio + "\n")
            print("El edificio fue agregado")

# funcion que elimina algun favorito

def eliminar_favorito(usuario):

    favoritos = leer_favoritos(usuario)
    if len(favoritos) == 0:
        print("Aun no tienes favoritos")
    else:
        mostrar_favoritos(usuario)
        opcion = int(input("Que edificio deseas eliminar? "))
        if opcion >= 1 and opcion <= len(favoritos):
            favoritos.pop(opcion - 1)
            with open(f"usuarios/{usuario}/favoritos.txt", "w") as archivo:
                for edificio in favoritos:
                    archivo.write(edificio + "\n")
            print("Favorito eliminado")
        else:
            print("Opcion invalida")

def menu_favoritos(usuario):

    flag = True
    while flag:
        print("                                               ")
        print("███████████████████████████████████████████████")
        print("                                               ")
        print("\nFAVORITOS\n")
        print("1. Ver favoritos")
        print("2. Agregar favorito")
        print("3. Eliminar favorito")
        print("4. Regresar")

        opcion = input("Selecciona una opcion: ")
        match opcion:

            case "1":
                mostrar_favoritos(usuario)
            case "2":
                agregar_favorito(usuario)
            case "3":
                eliminar_favorito(usuario)
            case "4":
                flag = False
            case _:
                print("Opcion invalida")

#========================= FAVORITOS =========================

# funcion que imprime los edificios

def mostrar_edificios(edificios):
    i = 1
    print("Edificios disponibles:")
    
    # ciclo que imprime edificio por edificio
    while i <= len(edificios):
        print(i, "-", edificios[i-1])
        i += 1


def buscar_edificio(nombre):
    
    alias = leer_alias()
    nombre = nombre.lower().strip()
    for i in range(len(alias)):
        for j in range(len(alias[i])):
            if nombre == alias[i][j].lower():
                return alias[i][0]

    return ""

def seleccionar_paradas(usuario, inicio, destino):

    paradas = []
    cantidad = int(input("Cuantas paradas deseas agregar? "))
    while cantidad < 0:
        print("La cantidad no puede ser negativa")
        cantidad = int(input("Cuantas paradas deseas agregar? "))

    for i in range(cantidad):
        print("\nSelecciona la parada", i+1)
        parada = seleccionar_edificio(usuario)
        if parada == "":
            print("No se pudo seleccionar el edificio")
        elif parada == inicio or parada == destino:
            print("La parada no puede ser tu punto de partida o destino")
        elif parada in paradas:
            print("Ya agregaste el edificio como parada")
        else:
            paradas.append(parada)

    return paradas

def buscar_ruta_con_paradas(inicio, destino, paradas, conexiones, edificios):

    recorrido = []
    recorrido.append(inicio)
    for parada in paradas:
        recorrido.append(parada)
    recorrido.append(destino)

    ruta_completa = []
    for i in range(len(recorrido) - 1):
        ruta = buscar_ruta(recorrido[i], recorrido[i+1], conexiones, edificios)
        ruta_completa.extend(ruta)

    return ruta_completa

def buscar_ruta(inicio, destino, conexiones, edificios):
    
    # convierte el numero de edificio de str a int
    pos_inicio = edificios.index(inicio)
    pos_destino = edificios.index(destino)
    
    # establecemos un booleano para saber hacia donde recorrer la lista
    if pos_destino > pos_inicio:
        direccion  = True
    else:
        direccion = False
        
    ruta = []
    actual = inicio
    
    
    while actual != destino:
        
        # for que recorre toda la lista hasta encontrar el edificio actual
        for i in range(len(conexiones)):
            
            # if cuando el edificio es el index 0
            if conexiones[i][0] == actual:
                
                # establecer siguiente si la lista se recorre hacia arriba
                # definir siguiente instruccion si la lista se recorre hacia arriba
                if direccion:
                    
                    siguiente = conexiones[i][1]
                    instruccion = conexiones[i][2]
                
                # establecer siguiente si la lista se recorre hacia abajo
                # definir siguiente instruccion si la lista se recorre hacia abajo
                elif not direccion:
                    
                    if i > 0:
                        siguiente = conexiones[i-1][0]
                        instruccion = conexiones[i-1][3]
            
            # if cuando el edificio es el index 2
            elif conexiones [i][1] == actual:
                
                # establecer siguiente si la lista se recorre hacia arriba
                # definir siguiente instruccion si la lista se recorre hacia arriba
                if direccion:
                    
                    if i < len(conexiones) - 1:
                        siguiente = conexiones[i+1][1]
                        instruccion = conexiones[i+1][2]
                
                # establecer siguiente si la lista se recorre hacia abajo
                # definir siguiente instruccion si la lista se recorre hacia abajo
                elif not direccion:
                    
                    siguiente = conexiones[i][0]
                    instruccion = conexiones[i][3]
                    
        actual = siguiente
        ruta.append(instruccion)

    return ruta

def mostrar_ruta(ruta):

    i = 0
    print(ruta[i])
    i += 1

    while i < len(ruta):
        siguiente = input("presiona enter para mostrar el siguiente paso")

        if siguiente == "":
            print(f"\n{ruta[i]}")
            i += 1

# funcion que permite el log-in y sign-in

def iniciar_sesion():

    usuario = input("Ingresa tu matricula: ").upper().strip()
    carpeta = "usuarios/" + usuario
    if os.path.exists(carpeta):
        print("Bienvenido de nuevo")
    else:
        os.mkdir(carpeta)
        archivo = open(carpeta + "/favoritos.txt", "w")
        archivo.close()
        archivo = open(carpeta + "/historial.txt", "w")
        archivo.close()
        print("Has sido registrado correctamente")

    return usuario

def main():
    
    #========================= BASE DE DATOS =========================
    
    usuario = iniciar_sesion()
    edificios = leer_edificios()
    conexiones = leer_conexiones()
    
    #========================= BASE DE DATOS =========================
    
    #========================= MENU ========================= 
    print("███████████████████████████████████████████████")
    print("█─▄─▄─█▄─▄▄─█─▄▄▄─███▄─▀█▀─▄██▀▄─██▄─▄▄─█─▄▄▄▄█")
    print("███─████─▄█▀█─███▀████─█▄█─███─▀─███─▄▄▄█▄▄▄▄─█")
    print("▀▀▄▄▄▀▀▄▄▄▄▄▀▄▄▄▄▄▀▀▀▄▄▄▀▄▄▄▀▄▄▀▄▄▀▄▄▄▀▀▀▄▄▄▄▄▀")
    print("                                               ")
    i = 0
    while True:
        if i > 0:
            print("                                               ")
            print("███████████████████████████████████████████████")
            print("                                               ")
        i += 1
        print("1. Buscar una ruta")
        print("2. Ver edificios")
        print("3. Historial de rutas")
        print("4. Mis favoritos")
        print("5. Salir")
        
        opcion = input("Selecciona una opción: ")
        
        match opcion:
                
            case "1":

                print("\nSelecciona el edificio en el que te encuentras")
                inicio = seleccionar_edificio(usuario)
                if inicio != "":
                    print("\nSelecciona tu destino")
                    destino = seleccionar_edificio(usuario)
                    if destino != "":
                        if inicio == destino:
                            print("Ya estas en este edificio")
                        else:
                            paradas = seleccionar_paradas(usuario, inicio, destino)
                            ruta = buscar_ruta_con_paradas(inicio, destino, paradas, conexiones, edificios)
                            mostrar_ruta(ruta)
                            guardar_ruta(usuario, inicio, destino, paradas)

            case "2":
                
                mostrar_edificios(edificios)

            case "3":

                repetir_ruta(usuario, conexiones, edificios)
            
            case "4":
                
                menu_favoritos(usuario)
            
            case "5":
                
                print("Programa terminado")
                break
            
            case _:
                
                print("Opcion no valida")
#========================= MENU ========================= 

main()