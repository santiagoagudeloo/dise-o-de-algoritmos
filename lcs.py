def lcs_correcto(X, Y):
    """Calcula la matriz DP para Longest Common Subsequence"""
    m, n = len(X), len(Y)
    
    # Crear tabla de (m+1) x (n+1) inicializada en 0
    # dp[i][j] = longitud del LCS entre los primeros i chars de X y j chars de Y
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Llenar la tabla usando la recurrencia de programación dinámica
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i-1] == Y[j-1]:  # Si los caracteres coinciden
                dp[i][j] = dp[i-1][j-1] + 1  # Se toma desde la diagonal y se suma 1
            else:  # Si no coinciden, se toma el máximo entre venir de arriba o izquierda
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp

def reconstruir_lcs_con_visual(X, Y, dp):
    """
    Backtracking sobre la tabla dp para reconstruir la LCS.
    Comienza desde dp[m][n] y retrocede hasta dp[0][0]
    """
    i, j = len(X), len(Y)
    lcs_chars = []  # Aquí se guardarán los caracteres de la LCS (en orden inverso)
    paso = 1
    
    print("\nBACKTRACKING PASO A PASO")
    print(f"Inicio: i={i}, j={j}\n")
    
    while i > 0 and j > 0:
        print(f"Paso {paso}: i={i}, j={j}")
        print(f"  Comparando X[{i-1}]='{X[i-1]}' con Y[{j-1}]='{Y[j-1]}'")
        
        if X[i-1] == Y[j-1]:
            # Los caracteres coinciden -> este caracter es parte de la LCS
            print(f"  ¡COINCIDEN! → Tomo '{X[i-1]}'")
            lcs_chars.append(X[i-1])
            i -= 1  # Moverse en diagonal (hacia arriba y izquierda)
            j -= 1
            print(f"  → Me muevo diagonal: i={i}, j={j}")
        elif dp[i-1][j] >= dp[i][j-1]:
            # No coinciden y el valor de arriba es mayor o igual -> subir
            print(f"  No coinciden → Me muevo ARRIBA (i--): {dp[i-1][j]} >= {dp[i][j-1]}")
            i -= 1
        else:
            # No coinciden y el valor de izquierda es mayor -> mover izquierda
            print(f"  No coinciden → Me muevo IZQUIERDA (j--): {dp[i][j-1]} > {dp[i-1][j]}")
            j -= 1
        print()
        paso += 1
    
    print(f"Terminé: i={i}, j={j}")
    print(f"Caracteres encontrados (al revés): {lcs_chars}")
    
    # Como se agregaron desde el final hacia el inicio, hay que invertir
    resultado = ''.join(reversed(lcs_chars))
    print(f"LCS final: '{resultado}'")
    
    return resultado

def mostrar_tabla_correcta(dp, X, Y):
    """Muestra la tabla dp de forma visual con los índices y caracteres"""
    m, n = len(X), len(Y)
    
    # Encabezado con los caracteres de Y
    print("\nTabla DP (valores = longitudes LCS):")
    print("     ", end="")
    for j in range(n):
        print(f"{Y[j]:2}", end=" ")
    print()
    
    # Índices superiores
    print("   ", end="")
    for j in range(n + 1):
        print(f"{j:2}", end=" ")
    print()
    
    print("  +" + "---" * (n + 1))
    
    # Filas: índice i, caracter de X, y valores de dp
    for i in range(m + 1):
        if i == 0:
            print("0 |", end=" ")  # Fila 0 (cadena vacía)
        else:
            print(f"{X[i-1]} |", end=" ")  # Caracter de X correspondiente
        
        # Mostrar los valores de dp[i][j]
        for j in range(n + 1):
            print(f"{dp[i][j]:2}", end=" ")
        print()
    
    print("  +" + "---" * (n + 1))


# Datos de ejemplo: nombres de servidores/bases de datos
v1 = "DEPLOY-PROD-DB-01"
v2 = "DEVELOP-DEBUG-01"


print(f"\nv1 (X): {v1}")
print(f"v2 (Y): {v2}")
print("\nNOTA: LCS es la subsecuencia común más larga (caracteres en orden, NO necesariamente contiguos)")

# Calcular la matriz DP y reconstruir la LCS
dp = lcs_correcto(v1, v2)
lcs_seq = reconstruir_lcs_con_visual(v1, v2, dp)

# Mostrar resultados finales
print(f"\nRESULTADOS:")
print(f" Longitud de la LCS: {dp[len(v1)][len(v2)]}")
print(f" LCS encontrada: '{lcs_seq}'")

# Mostrar la tabla completa para referencia visual
mostrar_tabla_correcta(dp, v1, v2)