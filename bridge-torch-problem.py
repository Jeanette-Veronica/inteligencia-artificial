def puente_torcha(times):
    # 1) Ordenar
    times = sorted(times)
    rapidos = times[:2]  # los 2 más rápidos
    lentos = times[2:]   # los 2 más lentos
    
    movimientos = []
    total = 0
    
    # Paso 1: cruzan los rápidos
    tiempo = rapidos[1]
    movimientos.append((rapidos, "->", tiempo))
    total += tiempo
    
    # Paso 2: regresa el más rápido
    tiempo = rapidos[0]
    movimientos.append(([rapidos[0]], "<-", tiempo))
    total += tiempo
    
    # Paso 3: cruzan los lentos
    tiempo = lentos[1]
    movimientos.append((lentos, "->", tiempo))
    total += tiempo
    
    # Paso 4: regresa el segundo rápido
    tiempo = rapidos[1]
    movimientos.append(([rapidos[1]], "<-", tiempo))
    total += tiempo
    
    # Paso 5: cruzan los rápidos otra vez
    tiempo = rapidos[1]
    movimientos.append((rapidos, "->", tiempo))
    total += tiempo
    
    return movimientos, total


if __name__ == "__main__":
    # Pedimos al usuario los tiempos
    entrada = input("Ingresa los tiempos separados por espacio (ejemplo: 1 2 5 10): ")
    tiempos = list(map(int, entrada.split()))
    
    if len(tiempos) != 4:
        print("Debes ingresar exactamente 4 números.")
    else:
        movs, tiempo_total = puente_torcha(tiempos)
        print("\nSecuencia de movimientos:")
        for mov in movs:
            personas, direccion, t = mov
            print(f"{personas} {direccion} (Tiempo: {t})")
        print("\nTiempo total:", tiempo_total)
        
