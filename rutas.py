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