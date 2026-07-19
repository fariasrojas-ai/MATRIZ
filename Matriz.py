# Definición de la matriz: [Nombre, Lun, Mar, Mié, Jue, Vie]
recursos = [
    ["Ana", 8, 8, 8, 8, 8],      # Total: 40
    ["Carlos", 9, 9, 8, 9, 9],   # Total: 44
    ["Beatriz", 7, 7, 7, 7, 7],  # Total: 35
    ["David", 10, 10, 10, 10, 10] # Total: 50
]

def procesar_jornadas(datos, umbral=40):
    """
    Calcula el total de horas y clasifica la jornada de cada recurso.
    """
    print(f"{'Nombre':<12} | {'Total Horas':<12} | {'Clasificación'}")
    print("-" * 45)
    
    for fila in datos:
        nombre = fila[0]
        # Sumamos los elementos desde el índice 1 hasta el final
        total_horas = sum(fila[1:])
        
        # Lógica de clasificación
        if total_horas > umbral:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario Estándar"
            
        # Imprimir resultados formateados
        print(f"{nombre:<12} | {total_horas:<12} | {clasificacion}")

# Ejecución del programa
procesar_jornadas(recursos)