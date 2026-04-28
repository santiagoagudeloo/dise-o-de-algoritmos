# DATOS DEL PROBLEMA
proyectos = [
    {"nombre": "HealthTech", "costo": 3, "roi": 7},
    {"nombre": "GreenTech", "costo": 2, "roi": 4},
    {"nombre": "AI Startup", "costo": 5, "roi": 9},
    {"nombre": "Fintech", "costo": 4, "roi": 6}
]
presupuesto = 10

# PASO 1: Crear tabla DP (tamaño 5x11, llena de ceros)
dp = []
for i in range(5):  # 5 filas (0 a 4 proyectos)
    fila = []
    for c in range(11):  # 11 columnas (0 a 10 millones)
        fila.append(0)
    dp.append(fila)

# PASO 2: Llenar la tabla
for i in range(1, 5):  # Para cada proyecto (1 a 4)
    costo = proyectos[i-1]["costo"]
    roi = proyectos[i-1]["roi"]
    
    for c in range(presupuesto + 1):  # Para cada presupuesto posible
        if c >= costo:  # Si alcanza el presupuesto
            # Decido si tomar o no el proyecto
            no_tomar = dp[i-1][c]
            tomar = dp[i-1][c - costo] + roi
            dp[i][c] = max(no_tomar, tomar)
        else:  # Si no alcanza el presupuesto
            dp[i][c] = dp[i-1][c]

# PASO 3: Mostrar la tabla (mejorado)
print("TABLA DE PROGRAMACIÓN DINÁMICA")
print(f"{'Proyectos':<12}", end="")
for c in range(presupuesto + 1):
    print(f"| ${c:2}M ", end="")
print("|")
print("-" * (12 + (presupuesto + 1) * 6))

# Fila 0: Ningún proyecto
print(f"{'Ninguno':<12}", end="")
for c in range(presupuesto + 1):
    print(f"| {dp[0][c]:3} ", end="")
print("|")

# Filas 1-4: Los proyectos
for i in range(1, 5):
    print(f"{proyectos[i-1]['nombre']:<12}", end="")
    for c in range(presupuesto + 1):
        print(f"| {dp[i][c]:3} ", end="")
    print("|")



# PASO 4: Backtracking (encontrar qué proyectos elegir)
print("\nBACKTRACKING - ANÁLISIS DE DECISIONES")

seleccionados = []
c = presupuesto  # Empiezo con el presupuesto total

for i in range(4, 0, -1):  # Voy de atrás hacia adelante
    proyecto = proyectos[i-1]
    costo = proyecto["costo"]
    roi = proyecto["roi"]
    
    # Si el proyecto fue tomado (según la tabla)
    if c >= costo and dp[i][c] == dp[i-1][c - costo] + roi:
        print(f"PROYECTO SELECCIONADO: {proyecto['nombre']:12} (Costo: ${costo}M, ROI: ${roi}M)")
        seleccionados.append(proyecto["nombre"])
        c = c - costo  # Reduzco el presupuesto
    else:
        print(f"Proyecto descartado   : {proyecto['nombre']:12} (Costo: ${costo}M, ROI: ${roi}M)")

# PASO 5: Resultados finales
print("\nRESULTADOS FINALES")

seleccionados.reverse()  # Invertir para orden cronológico

print(f"\nProyectos elegidos: {', '.join(seleccionados)}")
print(f"ROI total: ${dp[4][presupuesto]}M")

# Calcular costo total
costo_total = 0
for nombre in seleccionados:
    for p in proyectos:
        if p["nombre"] == nombre:
            costo_total += p["costo"]
print(f"Costo total: ${costo_total}M")
print(f"Presupuesto restante: ${presupuesto - costo_total}M")