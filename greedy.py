def dispensar_greedy(monto, billetes):

    billetes.sort(reverse=True)  # Orden descendente: prioriza billetes más grandes
    resultado = []  # Almacena todos los billetes individuales
    traza = []      # Registro didáctico de cada paso
    
    print(f"Monto a dispensar: ${monto:,} COP")
    print(f"Billetes disponibles: {billetes}")
    
    monto_original = monto  # Guardar para mostrar al final
    
    # Estrategia greedy: tomar el billete más grande posible repetidamente
    for billete in billetes:
        cantidad_usada = 0
        # Mientras quepa al menos un billete de esta denominación
        while monto >= billete:  
            monto -= billete          # Reducir el monto pendiente
            resultado.append(billete) # Registrar el billete usado
            cantidad_usada += 1
            traza.append(f"Usar ${billete:,} → Restante: ${monto:,}")
    
    # Mostrar traza paso a paso para depuración/educación
    print("\nTRAZA PASO A PASO")
    for paso in traza:
        print(paso)
    
    print("\nRESUMEN")
    if monto == 0:
        print(f"Dispensación exitosa de ${monto_original:,}")
        # Contar frecuencia de cada billete
        from collections import Counter
        conteo = Counter(resultado)
        for billete, cant in sorted(conteo.items(), reverse=True):
            print(f"  ${billete:,} x {cant} = ${billete * cant:,}")
        print(f"Total billetes usados: {len(resultado)}")
    else:
        # Esto ocurre cuando el greedy no puede dar el cambio exacto
        # (ejemplo: monto=30,000 con billetes [20,000, 15,000])
        print(f"No se puede dispensar el monto exacto. Faltante: ${monto}")
    
    return resultado


print("CAJERO AUTOMÁTICO")

# CASO 1: Billetes estándar colombianos
print("\nCASO 1: Billetes estándar")
billetes_originales = [50000, 20000, 10000, 5000, 1000]
# Con billetes estándar, greedy funciona bien porque son divisibles entre sí
dispensar_greedy(87500, billetes_originales.copy())


# CASO 2: Con billete no estándar de 7,000
print("\nCASO 2: Con billete de $7,000")
billetes_con_7000 = [50000, 20000, 10000, 7000, 5000, 1000]
# Demostración: greedy eligirá 50,000 + 20,000 + 7,000 + 5,000 + 5,000?
# En lugar de una combinación más eficiente
dispensar_greedy(87500, billetes_con_7000.copy())