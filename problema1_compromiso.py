"""
Fundamentos de Programación (213022) - Fase 5: Evaluación Final POA
Macroproblema 1: Evaluación del nivel de compromiso de sesiones de clientes

Cada fila de la matriz tiene el formato:
    [ID del cliente, Duración de la sesión (segundos), Número de clics]
"""

# ---------------------------------------------------------------
# Constantes de la lógica de negocio (umbrales del enunciado)
# ---------------------------------------------------------------
DURACION_ALTA = 180   # Alto: duración > 180 s ...
CLICS_ALTOS = 8       # ... y clics > 8
DURACION_BAJA = 60    # Bajo: duración < 60 s ...
CLICS_BAJOS = 3       # ... o clics < 3


def clasificar_compromiso(duracion, clics):
    """Clasifica una sesión como 'Alto', 'Medio' o 'Bajo'.

    Parámetros:
        duracion: duración de la sesión en segundos.
        clics: número de clics realizados en la sesión.
    Retorna:
        Cadena con la clasificación de compromiso.
    """
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:      # ambas condiciones
        return "Alto"
    if duracion < DURACION_BAJA or clics < CLICS_BAJOS:       # al menos una
        return "Bajo"
    return "Medio"                                            # cualquier otro caso


def validar_matriz(matriz):
    """Verifica que cada fila tenga 3 datos y que duración y clics sean números >= 0."""
    for fila in matriz:
        if len(fila) != 3:
            raise ValueError(f"Fila con formato incorrecto: {fila}")
        _, duracion, clics = fila
        if not isinstance(duracion, (int, float)) or not isinstance(clics, (int, float)):
            raise ValueError(f"Duración y clics deben ser numéricos: {fila}")
        if duracion < 0 or clics < 0:
            raise ValueError(f"No se permiten valores negativos: {fila}")


def generar_informe(matriz):
    """Recorre la matriz y retorna una lista de pares [ID, clasificación]."""
    validar_matriz(matriz)
    informe = []
    for id_cliente, duracion, clics in matriz:
        informe.append([id_cliente, clasificar_compromiso(duracion, clics)])
    return informe


def mostrar_informe(informe):
    """Imprime el informe con el ID del cliente y su clasificación final."""
    print("=" * 40)
    print(" INFORME DE COMPROMISO POR SESIÓN")
    print("=" * 40)
    print(f"{'ID del cliente':<18}{'Compromiso':<12}")
    print("-" * 40)
    for id_cliente, clasificacion in informe:
        print(f"{id_cliente:<18}{clasificacion:<12}")
    print("-" * 40)
    for nivel in ("Alto", "Medio", "Bajo"):
        total = sum(1 for _, c in informe if c == nivel)
        print(f"Sesiones con compromiso {nivel}: {total}")


def main():
    # [ID del cliente, Duración (s), Clics]
    sesiones = [
        ["CLI-001", 240, 12],   # Alto
        ["CLI-002", 45, 10],    # Bajo (duración < 60)
        ["CLI-003", 120, 5],    # Medio
        ["CLI-004", 300, 2],    # Bajo (clics < 3)
        ["CLI-005", 180, 9],    # Medio (180 no es > 180)
        ["CLI-006", 200, 8],    # Medio (8 no es > 8)
        ["CLI-007", 60, 3],     # Medio (límites exactos de Bajo)
        ["CLI-008", 600, 25],   # Alto
    ]
    mostrar_informe(generar_informe(sesiones))


if __name__ == "__main__":
    main()
