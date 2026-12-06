# =========================================================
# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación
# Problema 1: Evaluación de compromiso en sesiones de clientes
# =========================================================

def clasificar_compromiso(duracion, clics):
    """
    Módulo (función) que calcula la clasificación de compromiso.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(matriz_sesiones):
    """
    Función que recorre la matriz y muestra el informe final.
    """
    print("=" * 45)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 45)
    print(f"{'ID Cliente':<15} | {'Clasificación':<15}")
    print("-" * 45)
    
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        clasificacion = clasificar_compromiso(duracion, clics)
        
        print(f"{id_cliente:<15} | {clasificacion:<15}")
    
    print("=" * 45)

# --- PROGRAMA PRINCIPAL ---

# Datos iniciales: Matriz con 6 sesiones [ID, Duración, Clics]
matriz_sesiones = [
    ["CLI-001", 200, 10],  # Alto
    ["CLI-002", 45, 5],    # Bajo
    ["CLI-003", 150, 2],   # Bajo
    ["CLI-004", 120, 6],   # Medio
    ["CLI-005", 300, 4],   # Medio
    ["CLI-006", 190, 9]    # Alto
]

if __name__ == "__main__":
    generar_informe(matriz_sesiones)